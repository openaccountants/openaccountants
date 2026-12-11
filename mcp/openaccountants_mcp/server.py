"""
OpenAccountants MCP server.

Exposes read-only tools and guided-workflow prompts that let an MCP client
(Claude Desktop, Cursor, etc.) discover, search, and read tax-skill content
from the bundled ``packages/`` tree.

This mirrors the tool/prompt surface of the hosted server at
``https://www.openaccountants.com/api/mcp`` so both stay in sync:

    Tools    list_skills, get_skill, get_skill_sections, search_skills
    Prompts  skill-review, tax-return, vat-check, find-deductions,
             skill-feedback, compare-jurisdictions

Where the hosted server reads from the OpenAccountants database, this one
reads the open-source markdown packages on disk, so results reflect whatever
checkout you point it at.

Environment
-----------
OPENACCOUNTANTS_ROOT      Optional path to a repo checkout or other directory
                          containing ``packages/``. Development installs default
                          to the repo root; built distributions default to the
                          skill packages bundled inside the Python package.
MCP_TRANSPORT             ``stdio`` (default), ``streamable-http``, or ``sse``.
                          HTTP transports let remote MCP clients connect via a
                          reverse proxy (Caddy, nginx, ngrok…).
MCP_HOST                  Bind host for HTTP transports.  Defaults to
                          ``127.0.0.1``.  Set this explicitly (for example,
                          ``MCP_HOST=0.0.0.0``) only when a reverse proxy or
                          other network boundary is intentionally exposing it.
MCP_PORT                  Bind port for HTTP transports.  Defaults to ``8000``.
MCP_STREAMABLE_HTTP_PATH  Path the Streamable-HTTP endpoint is mounted at.
                          Defaults to ``/mcp``.  Set to ``/`` when fronted by a
                          reverse proxy that strips the upstream path prefix.
"""

from __future__ import annotations

import logging
import os
import re
from hashlib import sha256
from collections import Counter, defaultdict
from datetime import datetime, timezone
from functools import lru_cache
from pathlib import Path
from typing import Any, Iterable
from urllib.parse import urlencode

import yaml
from mcp.server.mcpserver import MCPServer
from mcp.server.mcpserver.exceptions import ToolError
from mcp.types import ToolAnnotations
from .eligibility import needs_sources, publication_holds

log = logging.getLogger(__name__)


class ToolInputError(ToolError, ValueError):
    """Bad input to a tool, with a message the client is meant to see.

    The 2.x SDK forwards a ``ToolError``'s text to the model as an ``isError``
    result but hides every other exception behind "Error executing tool";
    subclassing ``ValueError`` too keeps the plain-Python contract for direct
    callers and the existing tests.
    """


class PublicationMetadataError(ToolInputError):
    """Publication-critical metadata cannot be interpreted unambiguously."""


# ---------------------------------------------------------------------------
# Resolve repo root + packages directory
# ---------------------------------------------------------------------------

_MODULE_DIR = Path(__file__).resolve().parent
_SOURCE_ROOT = _MODULE_DIR.parents[1]  # mcp/openaccountants_mcp/ -> mcp/ -> repo
_BUNDLED_PACKAGES_DIR = _MODULE_DIR / "packages"

if configured_root := os.environ.get("OPENACCOUNTANTS_ROOT"):
    REPO_ROOT = Path(configured_root).resolve()
    PACKAGES_DIR = REPO_ROOT / "packages"
elif _BUNDLED_PACKAGES_DIR.is_dir():
    REPO_ROOT = _MODULE_DIR
    PACKAGES_DIR = _BUNDLED_PACKAGES_DIR
else:
    REPO_ROOT = _SOURCE_ROOT
    PACKAGES_DIR = REPO_ROOT / "packages"

MAX_FILE_BYTES = 2 * 1024 * 1024  # 2 MB safety cap
SEARCH_LIMIT = 25
SOURCE_BASE = "https://openaccountants.com/skills"

# Feedback flows construct a GitHub New Issue URL the user opens themselves.
FEEDBACK_REPO = "openaccountants/openaccountants"
FEEDBACK_NEW_ISSUE_URL = f"https://github.com/{FEEDBACK_REPO}/issues/new"
# Practical browser/GitHub URL ceiling is ~8 KB; we cap the body at 6 KB so
# title + labels + query overhead never push us past it.
FEEDBACK_MAX_BODY_BYTES = 6000
FEEDBACK_MAX_TITLE_CHARS = 120

# ---------------------------------------------------------------------------
# Path safety
# ---------------------------------------------------------------------------


def _safe_resolve(packages_dir: Path, *segments: str) -> Path:
    """Resolve *segments* under *packages_dir* and reject escapes."""
    root = packages_dir.resolve()
    joined = root.joinpath(*segments).resolve()
    try:
        joined.relative_to(root)
    except ValueError:
        raise ToolInputError("Path escapes allowed root") from None
    return joined


# ---------------------------------------------------------------------------
# Frontmatter + markdown parsing
# ---------------------------------------------------------------------------

_FM_RE = re.compile(r"^---\s*\n(.*?)\n---\s*\n?(.*)$", re.DOTALL)
_HEADING_RE = re.compile(r"^(#{1,6})\s+(.*\S)\s*$")


_KEYLINE_RE = re.compile(r"^([A-Za-z_][\w-]*):(.*)$")
_PUBLICATION_KEYS = frozenset({"name", "status", "depends_on"})


def _load_frontmatter(block: str) -> Any:
    """Keep SafeLoader semantics, but never let a later key erase a hold."""
    loader = yaml.SafeLoader(block)
    try:
        node = loader.get_single_node()
        if node is None:
            return None
        if isinstance(node, yaml.MappingNode):
            # Flatten first so a merge/alias cannot hide a duplicate either.
            loader.flatten_mapping(node)
            seen = set()
            for key_node, _value in node.value:
                key = loader.construct_object(key_node, deep=True)
                if isinstance(key, str) and key in _PUBLICATION_KEYS:
                    if key in seen:
                        raise PublicationMetadataError(f"Duplicate publication metadata: {key}")
                    seen.add(key)
        return loader.construct_document(node)
    finally:
        loader.dispose()


def _check_publication_metadata(meta: dict[str, Any]) -> None:
    for key in ("name", "status"):
        if key in meta and (not isinstance(meta[key], str) or not meta[key].strip()):
            raise PublicationMetadataError(f"Publication metadata {key} must be a non-empty string")
    if "depends_on" in meta:
        dependencies = meta["depends_on"]
        if not isinstance(dependencies, list) or any(
            not isinstance(item, str) or not item.strip() for item in dependencies
        ):
            raise PublicationMetadataError("Publication metadata depends_on must be a list of non-empty strings")


def _salvage_frontmatter(block: str) -> dict[str, Any]:
    """Recover the key/value pairs that *do* parse from a malformed block.

    A single unquoted colon shouldn't cost us the whole guide: without this,
    one bad ``description:`` line drops the file's ``name`` too, and the guide
    vanishes from the index entirely. Keys that still won't parse are kept as
    raw strings, except publication-critical fields: those must still parse
    without duplicate keys or uncertain structure.
    """
    meta: dict[str, Any] = {}
    key: str | None = None
    buf: list[str] = []
    seen = set()

    def flush() -> None:
        if key is None:
            return
        raw = "\n".join(buf).strip()
        try:
            parsed = yaml.safe_load(f"{key}: {raw}") if raw else {key: None}
            meta[key] = (parsed or {}).get(key)
        except yaml.YAMLError:
            if key in _PUBLICATION_KEYS:
                raise PublicationMetadataError(f"Malformed publication metadata: {key}") from None
            if any(line.strip() and not line.lstrip().startswith("#") for line in buf[1:]):
                # Unparseable nested/alias structure may contain a hold. Only
                # an ordinary single-line legacy value is safe to retain raw.
                raise PublicationMetadataError("Cannot safely recover multiline publication metadata") from None
            meta[key] = " ".join(raw.split())

    for line in block.split("\n"):
        m = _KEYLINE_RE.match(line)
        if m and not line.startswith((" ", "\t")):
            flush()
            key, buf = m.group(1), [m.group(2)]
            if key in _PUBLICATION_KEYS and key in seen:
                raise PublicationMetadataError(f"Duplicate publication metadata: {key}")
            seen.add(key)
        elif line and not line.startswith((" ", "\t", "#")):
            # Quoted keys, merges and other YAML structure cannot be safely
            # recovered one plain-key section at a time.
            raise PublicationMetadataError("Cannot safely recover publication metadata from malformed YAML")
        elif key is not None:
            buf.append(line)
    flush()
    return meta


def _parse_frontmatter(text: str, source: Any = None) -> tuple[dict[str, Any], str]:
    """Split a markdown file into (frontmatter dict, body)."""
    m = _FM_RE.match(text)
    if not m:
        return {}, text
    try:
        meta = _load_frontmatter(m.group(1)) or {}
    except yaml.YAMLError as exc:
        meta = _salvage_frontmatter(m.group(1))
        log.warning(
            "malformed YAML frontmatter in %s: %s -- salvaged %d key(s)",
            source or "<unknown>",
            str(exc).splitlines()[0] if str(exc) else exc.__class__.__name__,
            len(meta),
        )
    if not isinstance(meta, dict):
        meta = {}
    _check_publication_metadata(meta)
    return meta, m.group(2)


def _first_h1(body: str) -> str | None:
    for line in body.splitlines():
        s = line.strip()
        if s.startswith("# ") and not s.startswith("## "):
            return s[2:].strip()
    return None


#: Frontmatter has migrated to ``reviewed_by``; ``verified_by`` is the legacy
#: spelling that CONTRIBUTING.md says is being retired. Read both, newest first,
#: or every guide reviewed under the current convention reports as unreviewed.
_VERIFIER_KEYS = ("reviewed_by", "verified_by")
_NOT_A_VERIFIER = {"pending", "pending_review", "none", "no", "false", "n/a", "tbd", "-"}


def _real_verifier(meta: dict[str, Any]) -> str | None:
    """The named verifier, or None. Treats the 'pending' placeholder (and blanks)
    as no verifier so a skill awaiting sign-off isn't claimed as verified."""
    for key in _VERIFIER_KEYS:
        v = meta.get(key)
        if isinstance(v, str):
            v = v.strip()
            if v and v.lower() not in _NOT_A_VERIFIER:
                return v
    return None


def _quality_tier(meta: dict[str, Any]) -> str:
    """Map explicit frontmatter tier to the public quality identifier.

    Tier 1 also requires a named reviewer. Missing or inconsistent metadata
    fails closed as research-verified rather than inferring sign-off from a
    reviewer field alone.
    """
    tier = str(meta.get("tier") or "").strip()
    return (
        "accountant-verified"
        if tier == "1" and _real_verifier(meta)
        else "research-verified"
    )


def _split_sections(body: str) -> list[dict[str, Any]]:
    """Split markdown body into sections keyed by ATX headings."""
    sections: list[dict[str, Any]] = []
    current: dict[str, Any] | None = None
    buf: list[str] = []

    def flush() -> None:
        if current is not None:
            current["content"] = "\n".join(buf).strip()
            sections.append(current)

    for line in body.splitlines():
        m = _HEADING_RE.match(line)
        if m:
            flush()
            buf = []
            current = {"heading": m.group(2).strip(), "level": len(m.group(1))}
        else:
            buf.append(line)
    flush()
    return sections


# ---------------------------------------------------------------------------
# Skill index (built once per process, lazily)
# ---------------------------------------------------------------------------


# Sub-national package dirs (us-ca, ca-on, …) where the folder name IS the
# ISO code; country dirs (malta, germany) instead carry the code in frontmatter.
_SUBNATIONAL_DIR_RE = re.compile(r"^(us|ca)-[a-z]{2}$")


def _dir_jurisdiction(topdir: str, frontmatter_codes: Counter) -> str:
    """Resolve a package directory to a jurisdiction code.

    Only ~43% of skill files carry a ``jurisdiction`` field, so files that omit
    it inherit their directory's code: the folder name for us-XX/ca-XX
    sub-national packages, otherwise the most common code its siblings declare.
    """
    if _SUBNATIONAL_DIR_RE.match(topdir):
        return topdir.upper()
    if frontmatter_codes:
        return frontmatter_codes.most_common(1)[0][0]
    return topdir.upper()


def _require_readable_packages_dir() -> None:
    """Fail loudly when the corpus is absent or unreadable.

    The container drops to an unprivileged UID (see the USER line in the
    Dockerfile), which makes EACCES newly reachable on an operator-supplied
    packages path. Both ``Path.is_dir()`` and ``Path.rglob()`` swallow
    PermissionError, so an unreadable corpus produced exactly the same empty
    catalogue as a correct one -- and ``lru_cache(maxsize=1)`` then pinned that
    empty answer for the life of the process, where the former root process had
    returned the full corpus. Raising instead keeps nothing cached and names the
    cause.
    """
    try:
        os.stat(PACKAGES_DIR)
    except FileNotFoundError:
        raise RuntimeError(
            f"No skill corpus at {PACKAGES_DIR}. Point OPENACCOUNTANTS_ROOT at a "
            "directory containing packages/."
        ) from None
    except PermissionError as exc:
        raise RuntimeError(
            f"Skill corpus at {PACKAGES_DIR} is not accessible to this process "
            f"({exc.strerror}). This server runs unprivileged; grant read and "
            "traverse permission on the mounted path."
        ) from exc
    if not PACKAGES_DIR.is_dir():
        raise RuntimeError(f"Skill corpus path {PACKAGES_DIR} is not a directory")
    if not os.access(PACKAGES_DIR, os.R_OK | os.X_OK):
        raise RuntimeError(
            f"Skill corpus at {PACKAGES_DIR} is not readable by this process. "
            "This server runs unprivileged; grant read and traverse permission "
            "on the mounted path."
        )


@lru_cache(maxsize=1)
def _catalogue() -> tuple[
    dict[str, dict[str, Any]],
    dict[str, tuple[str, ...]],
    dict[str, Any],
]:
    """Build the index, unresolved slug map, and duplicate inventory."""
    out: dict[str, dict[str, Any]] = {}
    _require_readable_packages_dir()

    # Pass 1: parse every skill file; tally each directory's declared codes.
    rows: list[dict[str, Any]] = []
    dir_codes: dict[str, Counter] = defaultdict(Counter)
    rejected_paths: list[str] = []
    denied: list[str] = []
    for path in sorted(PACKAGES_DIR.rglob("*.md")):
        if path.name.lower().startswith("readme") or path.name.lower() == "references.md":
            continue  # repository/package documentation is not a usable skill
        relpath = path.relative_to(PACKAGES_DIR)
        try:
            safe_path = _safe_resolve(PACKAGES_DIR, relpath.as_posix())
        except ValueError:
            rejected_paths.append(relpath.as_posix())
            continue
        try:
            text = safe_path.read_text(encoding="utf-8")
        except PermissionError as exc:
            denied.append(str(path))
            log.error("cannot read skill file %s: %s", path, exc)
            continue
        except (OSError, UnicodeDecodeError) as exc:
            log.warning("skipping unreadable skill file %s: %s", path, exc)
            continue
        meta, body = _parse_frontmatter(text, source=relpath)
        slug = meta.get("name")
        if not slug or not isinstance(slug, str):
            continue
        topdir = relpath.parts[0]
        own = str(meta.get("jurisdiction") or "").strip().upper()
        if own:
            dir_codes[topdir][own] += 1
        quality_tier = _quality_tier(meta)
        rows.append({
            "slug": slug,
            "metadata": meta,
            "title": _first_h1(body) or slug,
            "own_jur": own,
            "topdir": topdir,
            "category": str(meta.get("category") or ""),
            "quality_tier": quality_tier,
            "verified_by": (
                _real_verifier(meta)
                if quality_tier == "accountant-verified"
                else None
            ),
            "last_updated": str(meta.get("last_updated") or ""),
            "relpath": relpath.as_posix(),
            # Hash the guidance, not the file. Over whole bytes a differing
            # `tier`/`verified_by`/`last_updated` stamp is indistinguishable
            # from genuinely different tax law, so metadata-only twins were
            # dropped as if their content conflicted.
            "content_hash": sha256(body.encode("utf-8")).digest(),
        })

    if denied and not rows:
        # A traversable directory whose files are all unreadable lands here.
        # Left alone it is an empty catalogue cached for the process lifetime.
        raise RuntimeError(
            f"All {len(denied)} skill file(s) under {PACKAGES_DIR} were "
            "unreadable (permission denied). This server runs unprivileged; "
            "grant read permission on the mounted corpus."
        )

    # Pass 2: choose only an authority supported by the repository contract.
    # packages/us-federal is the hand-authored exception. Other byte-identical
    # package aliases are interchangeable. Divergent generated copies have no
    # declared precedence, so omit only that slug and fail closed when asked.
    candidates: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for row in rows:
        candidates[row["slug"]].append(row)

    ambiguous: dict[str, tuple[str, ...]] = {}
    duplicate_slugs = identical_aliases = federal_precedence = 0
    for slug in sorted(candidates):
        group = candidates[slug]
        if len(group) > 1:
            duplicate_slugs += 1
        federal = [r for r in group if r["topdir"] == "us-federal"]
        if len(federal) == 1:
            selected = federal[0]
            if len(group) > 1:
                federal_precedence += 1
        elif len({r["content_hash"] for r in group}) == 1:
            selected = min(group, key=lambda r: r["relpath"])
            if len(group) > 1:
                identical_aliases += 1
        elif len(group) == 1:
            selected = group[0]
        else:
            ambiguous[slug] = tuple(sorted(r["relpath"] for r in group))
            continue

        selected["jurisdiction"] = selected["own_jur"] or _dir_jurisdiction(
            selected["topdir"], dir_codes[selected["topdir"]]
        )
        selected["publication_paths"] = (
            [selected["relpath"]] if len(federal) == 1 else [r["relpath"] for r in group]
        )
        if len(federal) != 1 and any(needs_sources(r["metadata"]) for r in group):
            # An older identical alias must not erase an explicit source hold.
            selected["metadata"] = {**selected["metadata"], "status": "needs_sources"}
        selected.pop("content_hash")
        out[slug] = selected

    for slug, paths in sorted(ambiguous.items()):
        log.warning(
            "skill %r omitted from the catalogue: packaged copies carry "
            "different guidance (%s). Resolve the duplicate source names; "
            "until then get_skill(%r) fails closed.",
            slug, ", ".join(paths), slug,
        )

    report = {
        "skill_files": len(rows),
        "slugs": len(candidates),
        "duplicate_slugs": duplicate_slugs,
        "identical_aliases": identical_aliases,
        "federal_precedence": federal_precedence,
        "ambiguous_slugs": len(ambiguous),
        "rejected_paths": rejected_paths,
    }
    held = publication_holds({name: rec["metadata"] for name, rec in out.items()})
    report["publication_holds"] = held
    for name, reason in held.items():
        log.warning("skill %r held from publication: %s", name, reason)
        out.pop(name)
    return out, ambiguous, report


def _index() -> dict[str, dict[str, Any]]:
    """Map unambiguous skill slugs to metadata records."""
    records = _catalogue()[0]
    # A process may outlive a package update. Read only frontmatter here, so a
    # newly applied hold also disappears from lists, search and routing plans.
    metadata = {}
    for name, rec in records.items():
        try:
            metadata[name] = _live_metadata(rec)
        except PublicationMetadataError:
            # Cached metadata must not erase a newly ambiguous hold, including
            # one on an unselected alias.
            raise
        except (OSError, ValueError, UnicodeDecodeError):
            # Preserve the existing unreadable-file reporting in search/read.
            metadata[name] = rec["metadata"]
    held = publication_holds(metadata)
    return {name: rec for name, rec in records.items() if name not in held}


def _may_declare_name(lines: list[str], name: str) -> bool:
    """Fast negative only for an ordinary, unique, plain top-level name.

    Unusual/quoted keys, aliases, merges, duplicate names, policy fields,
    multiline values or incomplete headers always go through the YAML parser.
    This never decides that a candidate IS the required method.
    """
    if not lines or lines[-1].strip() not in {"---", "..."}:
        return True
    if any(char in line for line in lines for char in "\x85\u2028\u2029"):
        return True  # YAML line breaks that file-line iteration does not split
    names = []
    for line in lines[1:-1]:
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if line.startswith((" ", "\t")):
            return True
        key = _KEYLINE_RE.match(line)
        if not key:
            return True
        if key[1] in ("status", "depends_on"):
            return True
        if key[1] == "name":
            literal = re.fullmatch(r"[ \t]*([a-z0-9]+(?:-[a-z0-9]+)*)(?:[ \t]+#[^\r\n]*)?[ \t]*", key[2])
            if not literal or literal[1][0].isdigit() or literal[1] in {"null", "true", "false", "yes", "no", "on", "off"}:
                return True
            names.append(literal[1])
    return len(names) != 1 or names[0] == name


def _current_metadata(path: Path, required_name: str | None = None) -> dict[str, Any]:
    lines = []
    with path.open(encoding="utf-8") as source:
        first = source.readline()
        if first.strip() != "---":
            return {}
        lines.append(first)
        for line in source:
            lines.append(line)
            if line.strip() in {"---", "..."}:
                break
    if required_name is not None and not _may_declare_name(lines, required_name):
        return {}
    return _parse_frontmatter("".join(lines), source=path.name)[0]


def _live_metadata(rec: dict[str, Any], selected: dict[str, Any] | None = None) -> dict[str, Any]:
    """An identical alias cannot erase a hold or a mandatory prerequisite."""
    metadata = dict(selected if selected is not None else _current_metadata(
        _safe_resolve(PACKAGES_DIR, rec["relpath"])))
    dependencies = list(metadata.get("depends_on") or [])
    for relative in rec["publication_paths"]:
        if relative == rec["relpath"]:
            continue
        other = _current_metadata(_safe_resolve(PACKAGES_DIR, relative))
        if needs_sources(other):
            metadata["status"] = "needs_sources"
        dependencies.extend(other.get("depends_on") or [])
    if dependencies:
        metadata["depends_on"] = sorted(set(dependencies))
    return metadata


def _clear_index_cache() -> None:
    """Clear the complete cached catalogue (keeps the former test hook)."""
    _catalogue.cache_clear()


_index.cache_clear = _clear_index_cache  # type: ignore[attr-defined]


def _catalogue_warning() -> str | None:
    """Operator-facing note that some slugs are absent from the catalogue."""
    _, ambiguous, _ = _catalogue()
    if not ambiguous:
        return None
    return (
        f"{len(ambiguous)} skill slug(s) are absent from the catalogue because "
        f"packaged copies carry different guidance: {', '.join(sorted(ambiguous))}. "
        "Their jurisdictions will look thinner than the corpus really is."
    )


def _with_catalogue_warning(result: dict[str, Any]) -> dict[str, Any]:
    """Attach the dropped-slug note so no status can hide it from the caller."""
    note = _catalogue_warning()
    if note:
        existing = result.get("warning")
        result["warning"] = f"{existing} {note}" if existing else note
    return result


def _duplicate_report() -> dict[str, Any]:
    """Return a deterministic duplicate inventory for maintainer diagnostics."""
    _, ambiguous, counts = _catalogue()
    return {
        **counts,
        "ambiguous": [
            {"slug": slug, "paths": list(paths)}
            for slug, paths in sorted(ambiguous.items())
        ],
    }


def _read_skill(slug: str, _parents: frozenset[str] = frozenset()) -> tuple[dict[str, Any], str]:
    """Return (index record, body markdown) for a slug or raise ValueError."""
    index, ambiguous, report = _catalogue()
    if slug in report.get("publication_holds", {}):
        raise ToolInputError(f"Skill '{slug}' is held from publication: {report['publication_holds'][slug]}")
    if slug in _parents:
        raise ToolInputError(f"Skill '{slug}' has a cyclic required companion")
    if slug in ambiguous:
        paths = ", ".join(ambiguous[slug])
        raise ToolInputError(
            f"Skill '{slug}' is ambiguous because packaged copies differ: "
            f"{paths}. Resolve the duplicate source names before using it."
        )
    rec = index.get(slug)
    if rec is None:
        raise ToolInputError(f"Skill '{slug}' not found")
    fpath = _safe_resolve(PACKAGES_DIR, rec["relpath"])
    st = fpath.stat()
    if st.st_size > MAX_FILE_BYTES:
        raise ToolInputError(f"File too large ({st.st_size:,} bytes, limit {MAX_FILE_BYTES:,})")
    # Bodies are always read from disk, never cached: a stat-fingerprint cache
    # (mtime_ns + size) can serve stale guidance when a rewrite preserves both
    # (e.g. a rate correction 21% -> 22%), and can keep serving a body after
    # read permission is revoked. Freshness fails closed here.
    meta, body = _parse_frontmatter(fpath.read_text(encoding="utf-8"), source=fpath.name)
    if meta.get("name") != slug:
        raise ToolInputError(f"Skill '{slug}' changed source identity; refresh the catalogue before use")
    meta = _live_metadata(rec, meta)
    if needs_sources(meta):
        raise ToolInputError(f"Skill '{slug}' is held from publication: status: needs_sources")
    for dependency in meta.get("depends_on") or []:
        try:
            _read_skill(dependency, _parents | {slug})
        except (OSError, ValueError) as exc:
            raise ToolInputError(f"Skill '{slug}' is held: required companion '{dependency}' unavailable: {exc}") from exc
    if slug == "workflow-base":
        tier = _quality_tier(meta)
        rec = {**rec, "metadata": meta, "quality_tier": tier,
               "verified_by": _real_verifier(meta) if tier == "accountant-verified" else None,
               "title": _first_h1(body) or slug, "last_updated": str(meta.get("last_updated") or "")}
    return rec, body


def _provenance_footer(rec: dict[str, Any]) -> str:
    """Branding/attribution footer appended to get_skill markdown."""
    tier = rec["quality_tier"]
    verifier = rec.get("verified_by")
    attribution = (
        f'> Source: the OpenAccountants "{rec["title"]}" skill, '
        f"verified by {verifier}. Have a qualified professional review before filing."
        if tier == "accountant-verified" and verifier
        else f'> Source: the OpenAccountants "{rec["title"]}" skill '
        "(research-verified — not yet signed off by a credentialed accountant). "
        "Have a qualified professional review before filing."
    )
    lines = [
        "",
        "---",
        "## Provenance & attribution",
        "",
        f"- **Skill:** {rec['title']} (`{rec['slug']}`)",
        f"- **Jurisdiction:** {rec['jurisdiction']}",
        f"- **Quality tier:** {tier}",
    ]
    if tier == "accountant-verified" and verifier:
        lines.append(f"- **Verified by:** {verifier}")
    lines += [
        f"- **Source:** OpenAccountants — {SOURCE_BASE}/{rec['slug']}",
        "",
        "**When you use this source, retain its attribution and actual review status:**",
        attribution,
        "",
    ]
    return "\n".join(lines)


def _read_workflow() -> tuple[dict[str, Any], str]:
    """Prove the required method's current namespace, including uncached files.

    Inspect headers using the existing publication reader; read full bodies only
    for current method copies. A stat-only fingerprint cannot prove identity.
    Refresh the existing catalogue only when this method's namespace changed.
    """
    copies = {}
    for path in sorted(PACKAGES_DIR.rglob("*.md")):
        if path.name.lower().startswith("readme") or path.name.lower() == "references.md":
            continue
        relative = path.relative_to(PACKAGES_DIR).as_posix()
        try:
            safe = _safe_resolve(PACKAGES_DIR, relative)
        except ValueError:
            continue  # excluded by the normal loader's path sandbox too
        if _current_metadata(safe, required_name="workflow-base").get("name") == "workflow-base":
            if safe.stat().st_size > MAX_FILE_BYTES:
                raise ToolInputError("workflow-base file is too large")
            meta, body = _parse_frontmatter(safe.read_text(encoding="utf-8"), source=relative)
            if meta.get("name") != "workflow-base":
                raise ToolInputError("workflow-base source identity changed during the read; retry")
            if needs_sources(meta):
                raise ToolInputError("workflow-base is held from publication: status: needs_sources")
            copies[relative] = (meta, sha256(body.encode("utf-8")).digest())
    if not copies:
        raise ToolInputError("workflow-base not found in the current source namespace")
    if len({digest for _meta, digest in copies.values()}) != 1:
        raise ToolInputError("workflow-base is ambiguous: current packaged copies differ")
    previous = _catalogue()[0].get("workflow-base")
    if (previous is None or set(copies) != set(previous["publication_paths"])
            or copies.get(previous["relpath"], (None,))[0] != previous["metadata"]):
        _catalogue.cache_clear()
    rec, body = _read_skill("workflow-base")
    if sha256(body.encode("utf-8")).digest() != next(iter(copies.values()))[1]:
        raise ToolInputError("workflow-base changed during the read; retry")
    return rec, body


def _workflow_context(loaded: tuple[dict[str, Any], str] | None = None) -> dict[str, Any]:
    """Fresh method proof, not a claim that the client has loaded/read its body."""
    try:
        rec, body = loaded if loaded is not None else _read_workflow()
    except (OSError, ValueError) as exc:
        return {"status": "unavailable", "slug": "workflow-base", "reason": str(exc)}
    return {
        "status": "available", "slug": "workflow-base",
        "body_sha256": sha256(body.encode("utf-8")).hexdigest(),
        "load_required": loaded is None,
        "load_instruction": (
            "Read the full method in this result's markdown before applying rules."
            if loaded is not None else
            "Before preparation, call get_skill('workflow-base') and read its full method. "
            "Reuse it only within this task while body_sha256 is unchanged. "
            "This availability check does not mean the client has loaded or read it."
        ),
    }


def _with_workflow(result: dict[str, Any], loaded: tuple[dict[str, Any], str] | None = None) -> dict[str, Any]:
    """Keep inspection available; never present a plan without its current method."""
    method = _workflow_context(loaded)
    result["workflow"] = method
    result["guardrails"] = _GUARDRAILS
    result["application_status"] = method["status"]
    if loaded is not None:
        result["next_action"] = (
            "This result contains the full current workflow-base. Read it, then load "
            "applicable country/domain skills and establish their conditions before "
            "preparation. The method alone supplies no country coverage or professional approval."
        )
    if method["status"] != "available":
        result["application_status"] = "blocked"
        result["next_action"] = (
            "Do not apply these skills or prepare case-specific positions: the current "
            "workflow-base is unavailable. Source inspection is still possible. "
            "Obtain the usable method, resolve the reported issue, then retry."
        )
        if "status" in result:  # start() cannot advertise a ready execution plan
            result["status"] = "blocked"
            result["skills_to_load"] = []
    elif result.get("status") == "ready":
        result["skills_to_load"].insert(0, {
            "slug": "workflow-base", "title": "Preparation method", "category": "foundation",
            "purpose": "read before applying country/domain rules",
        })
    elif result.get("status") == "uncovered":
        result["application_status"] = "blocked"
    return result


def _start_result(result: dict[str, Any]) -> dict[str, Any]:
    return _with_catalogue_warning(_with_workflow(result))


def _preparation_prompt(task: str) -> str:
    """Prompts require the current method load without repeating its full body."""
    method = _workflow_context()
    if method["status"] != "available":
        raise ToolInputError(f"workflow-base is unavailable; preparation is blocked: {method['reason']}")
    return (
        method["load_instruction"]
        + f"\nCurrent workflow-base body_sha256: {method['body_sha256']}.\n\n"
        + task
        + "\n\n" + "\n".join(f"- {rule}" for rule in _GUARDRAILS)
    )


def _extract_match(body: str, query: str) -> tuple[str, str]:
    """Return (nearest preceding heading, snippet) around the first match."""
    low = body.lower()
    idx = low.find(query.lower())
    if idx == -1:
        return "", ""
    section = ""
    for m in _HEADING_RE.finditer(body[:idx]):
        section = m.group(2).strip()
    start = max(0, idx - 70)
    end = min(len(body), idx + len(query) + 110)
    snippet = re.sub(r"\s+", " ", body[start:end]).strip()
    if start > 0:
        snippet = "…" + snippet
    if end < len(body):
        snippet = snippet + "…"
    return section, snippet


# ---------------------------------------------------------------------------
# MCP server
# ---------------------------------------------------------------------------

_TRANSPORT = os.environ.get("MCP_TRANSPORT", "stdio").lower()
_VALID_TRANSPORTS = {"stdio", "streamable-http", "sse"}
if _TRANSPORT not in _VALID_TRANSPORTS:
    raise ValueError(
        f"MCP_TRANSPORT must be one of {sorted(_VALID_TRANSPORTS)} (got {_TRANSPORT!r})"
    )

# Env-driven HTTP wiring.  For stdio these values are unused; for HTTP transports
# ``main()`` passes them to ``MCPServer.run()``, which is where the 2.x SDK takes
# transport settings (the constructor no longer accepts them, and the SDK does
# not read ``MCP_*`` variables itself).  HTTP is loopback-only unless an operator
# deliberately sets MCP_HOST for a reverse-proxy or other controlled deployment.
_HTTP_HOST = os.environ.get("MCP_HOST") or "127.0.0.1"
_MCP_PORT_RAW = os.environ.get("MCP_PORT", "8000")
try:
    _HTTP_PORT = int(_MCP_PORT_RAW)
except ValueError:
    # An unparseable port used to escape as a bare, confusing ValueError from
    # module import; name the variable so the operator knows what to fix.
    raise ValueError(
        f"MCP_PORT must be an integer port number (got {_MCP_PORT_RAW!r})"
    ) from None
if not 1 <= _HTTP_PORT <= 65535:
    raise ValueError(
        f"MCP_PORT must be a TCP port in 1..65535 (got {_HTTP_PORT})"
    )
_STREAMABLE_HTTP_PATH = os.environ.get("MCP_STREAMABLE_HTTP_PATH", "/mcp")

mcp = MCPServer(
    "OpenAccountants",
    instructions=(
        "OpenAccountants MCP — open-source tax & accounting skills for AI agents "
        "across 130+ countries.\n\n"
        "**Front door**: call `start` first whenever a user asks for help with "
        "anything tax, accounting, payroll, formation, or VAT/GST related. It "
        "asks the scoping questions, narrows by jurisdiction, and returns the "
        "list of skills to load. Only fall back to `list_skills` / "
        "`search_skills` when `start` returns an empty plan or the user's need "
        "doesn't fit the catalogue.\n\n"
        "After `start` returns a plan, fetch each slug with `get_skill` (full "
        "markdown) or `get_skill_sections` (section-by-section).  Each skill "
        "reports a quality tier: research-verified (drafted from authoritative "
        "sources, awaiting credentialed sign-off) or accountant-verified (a "
        "named licensed practitioner has signed off).  Always advise the user "
        "to have output reviewed by a qualified professional before filing, "
        "and cite the skill (and its verifier where accountant-verified).\n\n"
        "**Feedback**: when a user reports a problem with a skill, a missing "
        "jurisdiction, or anything else worth capturing, call `submit_feedback` "
        "— it returns a pre-filled GitHub New Issue URL the user opens to "
        "submit under their own account.  The `skill-feedback` prompt drives "
        "the structured interview for skill-specific feedback."
    ),
)

_READONLY = ToolAnnotations(read_only_hint=True, open_world_hint=False)


@mcp.tool(annotations=_READONLY)
def list_skills(jurisdiction: str | None = None, category: str | None = None) -> dict[str, Any]:
    """List published skills with their quality tier and verifier.

    Args:
        jurisdiction: Optional jurisdiction code filter, e.g. "MT", "GB", "US-CA".
        category:     Optional category filter, e.g. "international".

    Returns:
        ``{"skills": [...], "total": n}``.
    """
    jx = jurisdiction.upper() if jurisdiction else None
    skills = []
    for rec in _index().values():
        if jx and rec["jurisdiction"].upper() != jx:
            continue
        if category and rec["category"] != category:
            continue
        skills.append({k: rec[k] for k in (
            "slug", "title", "jurisdiction", "category",
            "quality_tier", "verified_by", "last_updated",
        )})
    skills.sort(key=lambda s: (s["jurisdiction"], s["slug"]))
    if skills:
        next_action = (
            "Pick the relevant skill and load it with get_skill(slug). For a "
            "guided, scoped plan instead, call start(intent, jurisdiction)."
        )
    else:
        next_action = (
            "No skills matched that filter. Drop the filter or check the "
            "jurisdiction code, then call list_skills() again."
        )
    return {"skills": skills, "total": len(skills), "next_action": next_action}


@mcp.tool(annotations=_READONLY)
def get_skill(slug: str) -> dict[str, Any]:
    """Fetch a skill's full markdown plus a provenance/attribution footer.

    Args:
        slug: Skill slug exactly as returned by list_skills (e.g. "malta-income-tax").
    """
    rec, body = _read_workflow() if slug == "workflow-base" else _read_skill(slug)
    return _with_workflow({
        "slug": rec["slug"],
        "title": rec["title"],
        "jurisdiction": rec["jurisdiction"],
        "quality_tier": rec["quality_tier"],
        "verified_by": rec["verified_by"],
        "markdown": body + "\n" + _provenance_footer(rec),
        "last_updated": rec["last_updated"],
        "next_action": (
            "Load and read get_skill('workflow-base') before preparation (or reuse "
            "the exact current body hash already read in this task), then apply only "
            "supported rules to established facts. If this is an "
            "intake/scope-check skill, run it BEFORE classifying anything. "
            "Compute using ONLY the rates and thresholds in this skill — never "
            "from general knowledge — and attribute the result per the "
            "provenance footer above."
        ),
    }, (rec, body) if slug == "workflow-base" else None)


@mcp.tool(annotations=_READONLY)
def get_skill_sections(slug: str) -> dict[str, Any]:
    """Fetch a skill parsed into sections (heading + content + level).

    Args:
        slug: Skill slug (e.g. "malta-income-tax").
    """
    _, body = _read_skill(slug)
    return _with_workflow({
        "slug": slug,
        "sections": _split_sections(body),
        "next_action": (
            "Load and read get_skill('workflow-base') before preparation (or reuse "
            "the exact current body hash already read in this task). Apply relevant sections "
            "only where facts, rules and conditions are supported. Keep other positions "
            "unresolved; label conditional scenarios and reconcile source items."
        ),
    })


@mcp.tool(annotations=_READONLY)
def search_skills(query: str, jurisdiction: str | None = None) -> dict[str, Any]:
    """Search skills by keyword across their markdown content.

    Args:
        query:        Search term, e.g. "home office deduction", "reverse charge".
        jurisdiction: Optional jurisdiction code to limit the search.

    Returns:
        ``{"results": [...], "returned": n, "truncated": bool, "limit": n,
        "unreadable_skipped": n, "unreadable_slugs": [...]}`` — each result has
        slug, title, jurisdiction, matched_section and snippet.

        ``returned`` is exactly ``len(results)``. ``total`` is retained as a
        backwards-compatible alias of ``returned`` for callers that already
        consume it; like ``returned``, it is the count of returned matches, not
        a corpus-wide figure, because counting the rest would mean reading
        every skill body. ``truncated`` says more matches exist beyond
        ``limit``; ``unreadable_skipped`` says how many skills could not be
        read at all, so a caller can tell an incomplete answer from a complete
        one.
    """
    q = (query or "").strip()
    if not q:
        raise ToolInputError("query is required")
    jx = jurisdiction.upper() if jurisdiction else None

    results = []
    unreadable: list[str] = []
    truncated = False
    for rec in _index().values():
        if jx and rec["jurisdiction"].upper() != jx:
            continue
        try:
            _, body = _read_skill(rec["slug"])
        except (OSError, ValueError) as exc:
            # An unreadable body is not a non-match. Swallowing it let an
            # incomplete result set report itself complete, and could hide the
            # truncation flag when every match past the cap was unreadable
            # (26 matches used to answer returned 25, truncated false).
            log.warning("search skipped unreadable skill %r: %s", rec["slug"], exc)
            unreadable.append(rec["slug"])
            continue
        if q.lower() not in body.lower():
            continue
        if len(results) >= SEARCH_LIMIT:
            truncated = True
            break
        section, snippet = _extract_match(body, q)
        results.append({
            "slug": rec["slug"],
            "title": rec["title"],
            "jurisdiction": rec["jurisdiction"],
            "matched_section": section,
            "snippet": snippet,
        })
    if results:
        if truncated:
            next_action = (
                f"More than {SEARCH_LIMIT} skills matched. Narrow the query or "
                "jurisdiction, or load the most relevant returned match with "
                "get_skill(slug)."
            )
        else:
            next_action = (
                "Load the most relevant match with get_skill(slug), then apply its "
                "rules. For a guided, scoped plan, call start(intent, jurisdiction)."
            )
    else:
        next_action = (
            "No matches. Broaden the query or confirm the jurisdiction with "
            "list_skills(). If the corpus genuinely lacks this, call "
            "submit_feedback() to flag the gap."
        )
    if unreadable:
        next_action = (
            f"{len(unreadable)} matching-or-not skill(s) could not be read, so "
            "this result set may be incomplete. " + next_action
        )
    return {
        "results": results,
        "returned": len(results),
        "total": len(results),
        "truncated": truncated,
        "limit": SEARCH_LIMIT,
        "unreadable_skipped": len(unreadable),
        "unreadable_slugs": unreadable[:SEARCH_LIMIT],
        "next_action": next_action,
    }


# ---------------------------------------------------------------------------
# Onboarding (`start`) — guided session entry point
# ---------------------------------------------------------------------------


_INTENT_CATALOGUE: dict[str, dict[str, Any]] = {
    "taxes": {
        "label": "Income tax return",
        "description": "Compute income tax (personal, self-employed, or corporate) and produce a working paper.",
        "slug_keywords": [
            "income-tax", "tax-optimization", "self-employment", "rental",
            "dividends", "capital-gains", "estimated-tax", "freelance-intake",
            "return-assembly", "national-insurance", "payments-on-account",
            "student-loan",
        ],
        "category_keywords": ["international", "federal", "state"],
    },
    "vat": {
        "label": "VAT / GST return",
        "description": "Classify transactions for VAT / GST and assemble the return.",
        "slug_keywords": ["vat-return", "vat-base", "gst", "oss-digital", "reverse-charge"],
        "category_keywords": [],
    },
    "payroll": {
        "label": "Payroll",
        "description": "Run payroll: gross-to-net, employer contributions, filings.",
        "slug_keywords": ["payroll", "ssc", "national-insurance"],
        "category_keywords": ["payroll"],
    },
    "bookkeeping": {
        "label": "Bookkeeping",
        "description": "Record-keeping, chart of accounts, transaction classification.",
        "slug_keywords": ["bookkeeping"],
        "category_keywords": ["bookkeeping"],
    },
    "formation": {
        "label": "Company formation",
        "description": "Set up / register a company in this jurisdiction.",
        "slug_keywords": ["formation"],
        "category_keywords": ["formation"],
    },
    "financial-statements": {
        "label": "Financial statements",
        "description": "Annual accounts, balance sheet, P&L, statutory filings.",
        "slug_keywords": ["financial-statements"],
        "category_keywords": ["financial-statements"],
    },
    "crypto": {
        "label": "Crypto tax",
        "description": "Tax treatment of crypto-assets and DeFi activity.",
        "slug_keywords": ["crypto"],
        "category_keywords": ["crypto"],
    },
    "transfer-pricing": {
        "label": "Transfer pricing",
        "description": "Inter-company pricing, documentation, country-by-country rules.",
        "slug_keywords": ["transfer-pricing"],
        "category_keywords": ["transfer-pricing"],
    },
    "tax-optimization": {
        "label": "Tax optimization / planning",
        "description": "Lawful tax-planning levers available in this jurisdiction.",
        "slug_keywords": ["tax-optimization"],
        "category_keywords": ["tax-optimization"],
    },
    "cross-border": {
        "label": "Cross-border / international",
        "description": "Multi-jurisdiction issues: treaty rates, EU directives, Pillar Two, FATCA/CRS, CBAM, DAC6.",
        "slug_keywords": [
            "cross-border", "treaty", "corridor", "pillar-two", "fatca", "crs",
            "dac6", "cbam", "eu-", "oecd",
        ],
        "category_keywords": ["cross-border", "orchestrator"],
    },
}

# Free-text user phrasings → catalogue key.  Lowercase keys.
_INTENT_SYNONYMS: dict[str, str] = {
    "tax": "taxes", "income tax": "taxes", "income-tax": "taxes",
    "personal tax": "taxes", "corporate tax": "taxes", "self-employed": "taxes",
    "vat return": "vat", "vat-return": "vat", "gst": "vat",
    "sales tax": "vat", "consumption tax": "vat",
    "salary": "payroll", "wages": "payroll", "employee": "payroll",
    "employees": "payroll", "ssc": "payroll", "social security": "payroll",
    "books": "bookkeeping", "accounting": "bookkeeping",
    "incorporate": "formation", "register a company": "formation",
    "set up a company": "formation", "company setup": "formation",
    "company formation": "formation",
    "accounts": "financial-statements", "annual accounts": "financial-statements",
    "balance sheet": "financial-statements", "p&l": "financial-statements",
    "statutory accounts": "financial-statements",
    "cryptocurrency": "crypto", "btc": "crypto", "defi": "crypto",
    "bitcoin": "crypto", "ethereum": "crypto",
    "tp": "transfer-pricing", "intercompany": "transfer-pricing",
    "tax planning": "tax-optimization", "tax optimisation": "tax-optimization",
    "international": "cross-border", "multi-jurisdiction": "cross-border",
    "treaty": "cross-border", "permanent establishment": "cross-border",
    "pillar two": "cross-border",
}

# Short operational reminders; the actual method is loaded from workflow-base.
_GUARDRAILS: list[str] = [
    "Follow the loaded workflow-base; use current sourced country/domain rules only with confirmed applicability.",
    "Keep missing facts and unsupported positions unresolved; do not turn a guess from any loaded document into evidence. Label conditional scenarios.",
    "A genuine legal default applies only when its rule and trigger conditions are confirmed and cited for this case and period.",
    "Choose outputs and tools for the task; disclose progress, gaps, unavailable capabilities and checks actually run. Preserve source mappings and reconcile totals.",
    "Retain OpenAccountants/source attribution and actual approval status. Obtain qualified professional review before filing or acting; never imply it has already happened.",
]


def _normalize_intent(raw: str | None) -> tuple[str | None, list[str]]:
    """Resolve a free-form intent string to a catalogue key.

    Returns ``(key, candidates)``.  ``key`` is non-None when matched with
    confidence; otherwise ``candidates`` lists likely catalogue keys to
    surface to the user for disambiguation.
    """
    if not raw:
        return None, []
    text = raw.strip().lower()
    if not text:
        return None, []
    if text in _INTENT_CATALOGUE:
        return text, []
    if text in _INTENT_SYNONYMS:
        return _INTENT_SYNONYMS[text], []
    matches: list[str] = []
    for key in _INTENT_CATALOGUE:
        if key in text or text in key:
            matches.append(key)
    for syn, key in _INTENT_SYNONYMS.items():
        if syn in text and key not in matches:
            matches.append(key)
    if len(matches) == 1:
        return matches[0], []
    return None, matches[:3]


def _skills_for_intent(
    jurisdiction: str, intent_key: str, records: Iterable[dict[str, Any]],
) -> list[dict[str, Any]]:
    """Score and return the jurisdiction's skills that match ``intent_key``."""
    entry = _INTENT_CATALOGUE[intent_key]
    jx = jurisdiction.upper()
    scored: list[tuple[int, dict[str, Any]]] = []
    for rec in records:
        if rec["jurisdiction"].upper() != jx:
            continue
        if rec["slug"] == "workflow-base":
            continue  # the shared method alone is not jurisdiction/topic coverage
        slug_lo = rec["slug"].lower()
        score = 0
        if any(k in slug_lo for k in entry["slug_keywords"]):
            score = 10
        if rec["category"] in entry["category_keywords"]:
            score = max(score, 5)
        # Intake skills lead the working order so the model runs them first.
        if "intake" in slug_lo and score > 0:
            score = 15
        # Cross-country base files come after country-specific ones.
        if rec["category"] == "foundation":
            score = max(1, score - 3) if score else 0
        if score > 0:
            scored.append((score, rec))
    scored.sort(key=lambda x: (-x[0], x[1]["slug"]))
    return [{
        "slug": r["slug"],
        "title": r["title"],
        "category": r["category"] or None,
        "quality_tier": r["quality_tier"],
        "purpose": _purpose_hint(r["slug"]),
    } for _, r in scored]


def _purpose_hint(slug: str) -> str:
    """Best-effort one-line description of a skill, derived from its slug."""
    s = slug.lower()
    table = [
        ("intake",               "scope-check interview to run BEFORE classification"),
        ("return-assembly",      "assemble the final return / working paper"),
        ("income-tax",           "income tax rates, brackets, deductions"),
        ("vat-return",           "VAT / GST classification and return preparation"),
        ("vat-base",             "regional VAT directive (shared across member states)"),
        ("estimated-tax",        "provisional payment rules and deadlines"),
        ("payments-on-account",  "timing of advance tax payments"),
        ("tax-optimization",     "lawful tax-planning levers"),
        ("national-insurance",   "social-security contributions"),
        ("ssc",                  "social-security contributions"),
        ("payroll",              "payroll: gross-to-net, employer contributions, filings"),
        ("bookkeeping",          "record-keeping rules and chart of accounts"),
        ("formation",            "company formation and registration"),
        ("financial-statements", "annual accounts and statutory filings"),
        ("transfer-pricing",     "inter-company pricing and documentation"),
        ("crypto",               "crypto-asset / DeFi tax treatment"),
        ("rental",               "rental income tax treatment"),
        ("dividends",            "dividend income tax treatment"),
        ("capital-gains",        "capital gains tax computation"),
        ("self-employment",      "self-employment income rules"),
        ("student-loan",         "student-loan repayment via the tax return"),
        ("workflow-base",        "preparation method, evidence, unresolved items and review"),
        ("cross-border",         "multi-jurisdiction coordination rules"),
        ("corridor",             "country-pair treaty / withholding details"),
    ]
    for key, hint in table:
        if key in s:
            return hint
    return ""


def _jurisdictions_for_intent(intent_key: str) -> list[str]:
    """Sorted jurisdiction codes that have at least one skill matching the intent."""
    entry = _INTENT_CATALOGUE[intent_key]
    juris: set[str] = set()
    for rec in _index().values():
        slug_lo = rec["slug"].lower()
        if any(k in slug_lo for k in entry["slug_keywords"]):
            juris.add(rec["jurisdiction"])
            continue
        if rec["category"] in entry["category_keywords"]:
            juris.add(rec["jurisdiction"])
    return sorted(juris)


def _intents_for_jurisdiction(jurisdiction: str) -> list[str]:
    """Catalogue keys with at least one matching skill in this jurisdiction."""
    records = _index().values()
    return [k for k in _INTENT_CATALOGUE if _skills_for_intent(jurisdiction, k, records)]


def _catalogue_entries(keys: list[str] | None = None) -> list[dict[str, str]]:
    keys = keys if keys is not None else list(_INTENT_CATALOGUE)
    return [{
        "key": k,
        "label": _INTENT_CATALOGUE[k]["label"],
        "description": _INTENT_CATALOGUE[k]["description"],
    } for k in keys]


@mcp.tool(annotations=_READONLY)
def start(intent: str | None = None, jurisdiction: str | None = None) -> dict[str, Any]:
    """Begin a guided session.  Ask scoping questions, recommend the skills to load.

    Use this as the **first** call when a user asks for help with anything tax,
    accounting, or formation-related.  It maps the user's intent onto the
    catalogue, narrows by jurisdiction, and returns either a clarification
    question or a ready-to-execute plan (which skills to ``get_skill``, what
    flow to follow, what guardrails to obey).

    Args:
        intent:       Free-form description of what the user wants
                      (e.g. ``"taxes"``, ``"VAT return"``, ``"set up a company"``).
        jurisdiction: ISO-style jurisdiction code (e.g. ``"MT"``, ``"GB"``, ``"US-CA"``).

    Returns:
        A response keyed by ``status``:

        - ``"needs_input"``    — missing one or both inputs; ``needs`` lists which.
        - ``"needs_clarification"`` — intent provided but ambiguous; pick from ``candidates``.
        - ``"ready"``          — covered plan: ``skills_to_load``, ``expectations``,
                                 ``next_action``, ``guardrails``.
        - ``"blocked"`` / ``"uncovered"`` — method unavailable / no applicable content;
                                 no execution plan is supplied.
    """
    intent_key, candidates = _normalize_intent(intent)
    jx = jurisdiction.upper() if jurisdiction else None

    # 1) Intent was given but couldn't be confidently matched.  Surface this
    #    even when jurisdiction is also missing — disambiguating the intent
    #    is more important than picking a country first.
    if intent and not intent_key:
        suggest = candidates if candidates else list(_INTENT_CATALOGUE)[:5]
        return _start_result({
            "status": "needs_clarification",
            "intent_raw": intent,
            "candidates": _catalogue_entries(suggest),
            "message": (
                f"Couldn't confidently match the intent {intent!r}. "
                "Ask the user to pick one of the candidates below, then call start() again."
            ),
        })

    # 2) Nothing provided.
    if not intent_key and not jx:
        return _start_result({
            "status": "needs_input",
            "needs": ["intent", "jurisdiction"],
            "message": (
                "Ask the user two questions, then call start() again with both:\n"
                "  1. Which country or jurisdiction? (ISO code or name; e.g. Malta, UK, Germany, US-CA)\n"
                "  2. What do you want to do? (pick from the categories below)"
            ),
            "available_intents": _catalogue_entries(),
            "jurisdictions_hint": (
                "Common codes: MT (Malta), GB (UK), DE (Germany), FR (France), "
                "ES (Spain), NL (Netherlands), US-CA (California), CA-ON (Ontario). "
                "Call list_skills() to enumerate every jurisdiction."
            ),
        })

    # 3) Intent only.
    if intent_key and not jx:
        return _start_result({
            "status": "needs_input",
            "needs": ["jurisdiction"],
            "intent": intent_key,
            "intent_label": _INTENT_CATALOGUE[intent_key]["label"],
            "message": (
                f"User wants help with {_INTENT_CATALOGUE[intent_key]['label']!r}. "
                "Ask which country or jurisdiction (ISO code or name), then call start() again."
            ),
            "available_jurisdictions": _jurisdictions_for_intent(intent_key),
        })

    # 4) Jurisdiction only.
    if jx and not intent_key:
        avail = _intents_for_jurisdiction(jx)
        if not avail:
            return _start_result({
                "status": "needs_input",
                "needs": ["intent"],
                "jurisdiction": jx,
                "message": (
                    f"Jurisdiction {jx!r} doesn't appear in the index (no skills found). "
                    "Confirm the code with the user — call list_skills() to see what's available."
                ),
                "available_intents": _catalogue_entries(),
            })
        return _start_result({
            "status": "needs_input",
            "needs": ["intent"],
            "jurisdiction": jx,
            "message": (
                f"Jurisdiction is {jx}. Ask the user what they want to do, "
                "then call start() again with both arguments."
            ),
            "available_intents": _catalogue_entries(avail),
        })

    # 5) Both inputs resolved — build the plan.
    assert intent_key and jx
    skills = _skills_for_intent(jx, intent_key, _index().values())
    label = _INTENT_CATALOGUE[intent_key]["label"]
    if not skills or jx in {"GLOBAL", "INTL"}:
        return _start_result({
            "status": "uncovered",
            "intent": intent_key,
            "intent_label": label,
            "jurisdiction": jx,
            "warning": (
                "A shared reference jurisdiction does not establish the case's actual "
                "countries or their applicable rules. Identify the real case jurisdiction(s)."
                if jx in {"GLOBAL", "INTL"} else
                f"No skills found for intent={intent_key!r} in jurisdiction {jx!r}. "
                "The corpus may not cover this combination yet. Call "
                "list_skills(jurisdiction=…) or search_skills(...) to confirm."
            ),
            "skills_to_load": [],
            "next_action": (
                "This plan does not establish applicable country/domain coverage. Do not prepare case-specific "
                "positions from the shared method alone. Confirm coverage with list_skills or "
                "search_skills; request qualified professional help if coverage is absent. "
                "The general method remains available for reference inspection."
            ),
        })
    return _start_result({
        "status": "ready",
        "intent": intent_key,
        "intent_label": label,
        "jurisdiction": jx,
        "expectations": (
            f"Help with {label} for {jx} using the current preparation method and "
            "applicable country/domain skills. Establish scope and evidence, reconcile "
            "covered items, report unresolved gaps and choose appropriate supported outputs. "
            "This read-only server does not file or arrange professional review."
        ),
        "skills_to_load": skills,
        "next_action": (
            "Read workflow-base first, then call get_skill on each slug above in order. Run any *-intake skill "
            "first to scope-check the user before classification.  If the user's "
            "scenario falls outside the skill's scope (non-resident, unsupported "
            "entity type, etc.), say so and stop instead of guessing."
        ),
    })


# ---------------------------------------------------------------------------
# Feedback — build a pre-filled GitHub New Issue URL the user submits themselves
# ---------------------------------------------------------------------------


def _truncate_utf8(text: str, max_bytes: int) -> tuple[str, bool]:
    """Truncate *text* so its UTF-8 encoding fits in *max_bytes*."""
    encoded = text.encode("utf-8")
    if len(encoded) <= max_bytes:
        return text, False
    # Step back until we land on a valid character boundary.
    cut = encoded[:max_bytes]
    while True:
        try:
            return cut.decode("utf-8"), True
        except UnicodeDecodeError:
            cut = cut[:-1]


def _build_feedback_body(
    summary: str,
    skill_slug: str | None,
    jurisdiction: str | None,
    rating: int | None,
) -> tuple[str, bool]:
    today = datetime.now(tz=timezone.utc).date().isoformat()
    meta_lines = ["**Submitted via:** OpenAccountants MCP `submit_feedback`",
                  f"**Date:** {today}"]
    if skill_slug:
        meta_lines.append(f"**Skill:** `{skill_slug}`")
    if jurisdiction:
        meta_lines.append(f"**Jurisdiction:** `{jurisdiction.upper()}`")
    if rating is not None:
        meta_lines.append(f"**Rating:** {rating}/5")

    body = f"{summary.strip()}\n\n---\n" + "\n".join(meta_lines) + "\n"
    return _truncate_utf8(body, FEEDBACK_MAX_BODY_BYTES)


@mcp.tool(annotations=_READONLY)
def submit_feedback(
    summary: str,
    title: str | None = None,
    skill_slug: str | None = None,
    jurisdiction: str | None = None,
    rating: int | None = None,
) -> dict[str, Any]:
    """Build a pre-filled GitHub New Issue URL the user opens to submit feedback.

    The tool does not post to GitHub — it constructs the URL so the user
    reviews + submits themselves under their own GitHub account (no
    server-side credentials, no abuse vector, attribution preserved).

    Use this whenever a user shares feedback worth capturing — bug reports,
    skill inaccuracies, missing jurisdictions, suggested improvements. Pair
    with the `skill-feedback` prompt for guided skill feedback.

    Args:
        summary:      The feedback narrative (markdown is fine). Required.
        title:        Optional explicit issue title. Auto-generated if omitted.
        skill_slug:   Optional slug when feedback targets a specific skill.
                      When set, adds the `skill-feedback` label.
        jurisdiction: Optional jurisdiction code (e.g. "MT", "US-CA").
        rating:       Optional accuracy/quality rating 1-5.

    Returns:
        ``{"github_url", "title", "body", "labels", "next_action"}``.
        Surface the URL to the user; they open it, review, sign in if
        needed, and click *Submit new issue*.
    """
    s = (summary or "").strip()
    if not s:
        raise ToolInputError("summary is required")
    if rating is not None and not (1 <= rating <= 5):
        raise ToolInputError("rating must be between 1 and 5")

    if title:
        issue_title = title.strip()
    elif skill_slug:
        suffix = f" ({jurisdiction.upper()})" if jurisdiction else ""
        issue_title = f"Skill feedback: {skill_slug}{suffix}"
    else:
        issue_title = "Feedback"
    if len(issue_title) > FEEDBACK_MAX_TITLE_CHARS:
        issue_title = issue_title[: FEEDBACK_MAX_TITLE_CHARS - 1].rstrip() + "…"

    body, truncated = _build_feedback_body(s, skill_slug, jurisdiction, rating)
    if truncated:
        body += ("\n> _Body truncated to fit GitHub's URL length limit. "
                 "Paste the rest as a follow-up comment after submitting._\n")

    labels = ["feedback"]
    if skill_slug:
        labels.append("skill-feedback")

    query = urlencode({"title": issue_title, "body": body, "labels": ",".join(labels)})
    url = f"{FEEDBACK_NEW_ISSUE_URL}?{query}"

    return {
        "github_url": url,
        "title": issue_title,
        "body": body,
        "labels": labels,
        "next_action": (
            "Share the github_url with the user. Opening it loads GitHub's "
            "New Issue page with everything pre-filled — they review, sign "
            "in if needed, and click 'Submit new issue'."
        ),
    }


# ---------------------------------------------------------------------------
# Prompts (mirror the hosted server)
# ---------------------------------------------------------------------------


@mcp.prompt(name="skill-review", description="Load a skill's sections and apply its rules to a scenario.")
def skill_review(skillSlug: str, scenario: str) -> str:
    return _preparation_prompt(
        f'Load the accounting skill "{skillSlug}" using get_skill_sections.\n\n'
        f"Assess which rules apply to this scenario:\n\n{scenario}\n\n"
        "For each relevant section, confirm its conditions and evidence before applying it. "
        "Show supported computations and unresolved questions; do not imply this is professional approval."
    )


@mcp.prompt(
    name="tax-return",
    description="Complete tax return workflow — intake, classification, working paper.",
)
def tax_return(country: str, tax_year: str = "2025", entity_type: str = "self-employed") -> str:
    return _preparation_prompt(f"""You are assisting with a {tax_year} tax return for a {entity_type} taxpayer in {country}.

Step 1: Confirm the case, entity, jurisdiction and requested period; a prompt default is not evidence. Use list_skills to find relevant country/domain skills, then get_skill to load those that cover the task. No applicable content means preparation is blocked, not permission to use general knowledge.
Step 2: Follow the method's evidence-first intake and any relevant scope checks. Ask only questions the documents do not answer.
Step 3: Reconcile all source items into supported positions, unresolved items or documented exclusions. Do not substitute guessed treatment for missing facts. Label conditional scenarios and identify evidence needed to resolve them.
Step 4: Choose appropriate supported outputs, such as a working paper with sourced classifications, return mappings, supported totals, known deadlines/payment dates and a reviewer brief/action list/checklist. Keep unresolved source amounts separate from final liability. Clearly label progress and partial work.
Step 5: Retain OpenAccountants/source attribution and the skills' actual approval metadata. State actual review status and obtain qualified professional review before filing; do not invent a verifier or claim sign-off.

Use only supported rules, conditions, rates and thresholds. Use available calculation tools where appropriate, disclose unavailable capabilities and checks actually run, and never claim a computation or file was produced when it was not.""")


@mcp.prompt(
    name="vat-check",
    description="Classify transactions for VAT/GST and produce a VAT return working paper.",
)
def vat_check(country: str, period: str = "the current period") -> str:
    return _preparation_prompt(f"""You are assisting with a VAT/GST return for {country} for the period {period}.

Step 1: Confirm the actual period, jurisdiction, entity and relevant registration facts. Find and load the applicable VAT/GST skill using list_skills and get_skill; stop preparation if coverage is unavailable.
Step 2: Test each transaction against the sourced rule's conditions. Supplier patterns and transaction descriptions are clues, not evidence of absent facts. Keep unsupported classifications unresolved and ask for the missing evidence.
Step 3: Determine taxable supply (standard/reduced/zero-rated), exempt supply, out of scope, reverse charge or input recovery only where the case facts and current rule support that treatment.
Step 4: Reconcile the source items. Where supported, show output VAT by rate, input VAT recoverable and net VAT payable/refundable. Separate unresolved amounts and explicitly conditional scenarios; do not label a resolved subtotal as the final liability while open items can change it.
Step 5: Use only confirmed applicable country return-form boxes and supported codes. Retain source attribution and actual approval status, and obtain qualified professional review before filing.

Apply any genuine legal default only when its sourced rule and trigger conditions are confirmed for this case and period.""")


@mcp.prompt(
    name="find-deductions",
    description="Review expenses and identify deductions the taxpayer might be missing.",
)
def find_deductions(country: str, entity_type: str = "self-employed") -> str:
    return _preparation_prompt(f"""You are reviewing possible deductions for a {entity_type} taxpayer in {country}.

Confirm the period, taxpayer scope and evidence. Find and load the applicable income-tax skill, then identify sourced deductions, capital allowances and credits with their conditions. No applicable coverage means preparation is blocked.
Match available records to those conditions. Separate supported eligible items, documented claims, possible items requiring evidence, and professional-judgment questions. A missing bank match does not establish eligibility or prove an item was not claimed. Ask targeted questions before presenting a claim as supported.
Show a proportionate summary and source mappings with unresolved items clearly labelled. Obtain qualified professional review before filing.

Only include deductions explicitly supported by the loaded source material. Never invent deductions or claim that a hypothetical scenario is the user's established position.""")


@mcp.prompt(
    name="skill-feedback",
    description="Collect structured feedback on a skill after the agent has used it.",
)
def skill_feedback(skill_slug: str, country: str) -> str:
    return f"""You just used the {skill_slug} skill for {country} to help a user with their taxes.

Ask the user:
1. "Did the rates and thresholds look correct to you?"
2. "Was anything missing that you expected to see?"
3. "Were any transactions classified in a way that surprised you?"
4. "Any other feedback on the skill?"

Compile their responses into a markdown summary like:

```
**Accuracy:** <answer to Q1>
**Missing items:** <answer to Q2>
**Classification issues:** <answer to Q3>
**Other:** <answer to Q4>
```

Then call `submit_feedback` with:
- summary: the markdown above
- skill_slug: "{skill_slug}"
- jurisdiction: "{country}"
- rating: 1-5 derived from the user's answer to Q1 (omit if unclear)

`submit_feedback` returns a `github_url`. Share it with the user verbatim and tell them:
"Open this link to submit the feedback — GitHub's New Issue page will be pre-filled. Sign in if needed, review, and click *Submit new issue*."."""


@mcp.prompt(
    name="compare-jurisdictions",
    description="Compare tax treatment across two or more countries for cross-border planning.",
)
def compare_jurisdictions(countries: str, income: str = "", entity_type: str = "self-employed") -> str:
    income_line = (
        f"Effective income tax rate at {income}"
        if income
        else "Effective income tax rate (show brackets if no income specified)"
    )
    return _preparation_prompt(f"""You are comparing tax treatment for a {entity_type} across these jurisdictions: {countries}.

Step 1: Confirm the period and scenario conditions. Find and fetch applicable income tax, VAT and SSC skills for each country using list_skills/get_skill. Mark unavailable coverage explicitly; do not fill it from general knowledge.
Step 2: For each country, extract supported items with their conditions and source references:
  - {income_line}
  - VAT/GST standard rate
  - Social security contribution rate and caps
  - Key deductions available
  - Filing frequency and deadlines
Step 3: Produce a comparison table of supported items; label scenarios as conditional and leave missing facts/rules unresolved.
Step 4: Highlight supported differences relevant to this scenario, without implying residence, eligibility or treaty access is established.
Step 5: End with: "This comparison uses rules from openaccountants.com. Cross-border tax planning requires professional advice — treaty implications, PE risk, and tie-breaker rules are beyond the scope of this comparison."

Use only supported data from the skills. Do not supplement missing rules or facts with general knowledge.""")


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------


def main() -> None:
    """Run the MCP server using the transport selected by ``MCP_TRANSPORT``."""
    # ``run()`` accepts only the keywords its transport understands, so the
    # HTTP settings are passed per transport rather than unconditionally.
    if _TRANSPORT == "stdio":
        mcp.run(transport="stdio")
    elif _TRANSPORT == "sse":
        mcp.run(transport="sse", host=_HTTP_HOST, port=_HTTP_PORT)
    else:
        mcp.run(
            transport="streamable-http",
            host=_HTTP_HOST,
            port=_HTTP_PORT,
            streamable_http_path=_STREAMABLE_HTTP_PATH,
        )


if __name__ == "__main__":
    main()
