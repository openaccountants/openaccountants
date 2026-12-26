#!/usr/bin/env python3
"""Row-by-row figure check: is every figure in a linked table row on the page that row links to?

For each table row above `## Worked cases` that carries a link (or says `same`, meaning
the link of the row above), every dollar-style amount and every percentage in the row
must appear on one of the pages linked in that row. Pages are fetched with curl;
PDFs go through pdftotext, Excel files are read from their XML. A page that cannot be
read (blocked, empty, image only) is reported as UNREADABLE, never as a miss.
Either a missing figure or an unreadable row fails the check.

Worked-case arithmetic is not checked here: check-examples.py recomputes it.
A figure the page does not print but that follows from it (half of a joint threshold,
the difference of two rates) is marked in the row with the word `derived` or `computed`
(for example "USD 125,000 (derived: half of the USD 250,000 joint threshold)"); figures in
such a row are reported as derived, not as misses, and zero amounts are ignored.

Usage:
  python3 scripts/check-row-sources.py FILE...          # report, exit 1 if any miss
  python3 scripts/check-row-sources.py --changed-only   # skills/**.md changed vs origin/$BASE_REF
Writes a markdown report to $GITHUB_STEP_SUMMARY when set.
"""
import html
import http.client
import http.cookiejar
import io
import json
import math
import os
import re
import subprocess
import sys
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
import zipfile
from decimal import Decimal, InvalidOperation
from datetime import date
from html.parser import HTMLParser

# A URL may hold balanced brackets (gibraltarlaws.gov.gi/...(01-07-24).pdf).
LINK_RE = re.compile(r"https?://(?:[^\s()|>\"\]]|\([^\s()|>\"\]]*\))+")
# Identifiers that look like numbers but are not figures (statute and form numbers).
IDENT_RE = re.compile(
    r"(?i)\b(?:"
    r"(?:arts?\.|articles?)\s*[\d.\-:()a-z\u2013]+(?:,(?![\d.\-:()a-z\u2013]*\s*%)[\d.\-:()a-z\u2013]+)*"
    r"|(?:section|sec\.|§|rcw|a\.r\.s\.|ilcs|mcl|g\.s\.|r\.c\.|k\.s\.a\.|n\.d\.c\.c\.|nrs|cite=|"
    r"form|line|schedule|pub\.?|publication|notice|rev\. ?proc\.?|rev\. ?rul\.?|act|chapter|ch\.|p\.l\.|"
    r"public law|regulation|reg\.|no\.)\s*[\d.\-:()a-z]+"
    r")"
)
# A word suffix must not force a grouped decimal back to its integer prefix.
# Reject a continuation of the numeric run, but retain ordinary prose punctuation.
FIG_RE = re.compile(
    r"\$\s?\d[\d,]*(?:\.\d+)?|"
    r"(?<![\w.,])\d{1,3}(?:,\d{3})+(?:\.\d+)?(?!\d|[.,]\d)|"
    r"(?<![\w.,])\d+(?:[.,]\d+)?\s?%"
)
NUM_RE = re.compile(r"\d[\d.,]*\d|\d")
# Only the observed official single-date EUR/table-A JSON route is qualified.
NBP_EUR_RE = re.compile(
    r"https://api\.nbp\.pl/api/exchangerates/rates/a/eur/"
    r"(?P<date>[0-9]{4}-[0-9]{2}-[0-9]{2})/\?format=json\Z")
NBP_FX_LABEL_RE = re.compile(r"NBP EUR/PLN (?:(?:mid|exchange) )?rate", re.I)
NBP_DECIMAL_RE = re.compile(r"(?:0|[1-9][0-9]*)\.[0-9]+\Z")


class NBPFXFigure(str):
    """A whole literal FX cell, compared only with a validated NBP mid value."""


class NBPRateText(str):
    def __new__(cls, mid):
        text = super().__new__(cls, f"NBP EUR/PLN mid rate: {mid}")
        text.mid = mid
        return text


def nbp_rate_text(url, raw):
    """Validate complete endpoint identity; expose no date/table metadata as figures."""
    route = NBP_EUR_RE.fullmatch(url)
    if not route:
        return None

    def unique_object(pairs):
        obj = {}
        for key, value in pairs:
            if key in obj:
                raise ValueError("duplicate JSON field")
            obj[key] = value
        return obj

    def invalid_constant(value):
        raise ValueError("nonfinite JSON number")

    try:
        day = date.fromisoformat(route['date'])
        obj = json.loads(raw.decode('utf-8'), object_pairs_hook=unique_object,
                         parse_float=Decimal, parse_int=Decimal,
                         parse_constant=invalid_constant)
        if (not isinstance(obj, dict) or set(obj) != {'table', 'currency', 'code', 'rates'}
                or obj['table'] != 'A' or obj['currency'] != 'euro' or obj['code'] != 'EUR'
                or not isinstance(obj['rates'], list) or len(obj['rates']) != 1):
            return None
        rate = obj['rates'][0]
        if (not isinstance(rate, dict) or set(rate) != {'no', 'effectiveDate', 'mid'}
                or rate['effectiveDate'] != day.isoformat()
                or not isinstance(rate['no'], str)
                or not re.fullmatch(r'(?!000)[0-9]{3}/A/NBP/' + str(day.year), rate['no'])):
            return None
        mid = rate['mid']
        if not isinstance(mid, Decimal) or not math.isfinite(mid) or mid <= 0:
            return None
        return NBPRateText(mid)
    except (ValueError, TypeError, OverflowError, InvalidOperation, RecursionError):
        return None


def table_rows(text):
    """Yield (row_text, urls) for linked table rows before ## Worked cases. `same` inherits."""
    body = re.split(r"(?m)^##\s+Worked cases", text)[0]
    last = []
    for line in body.splitlines():
        s = line.strip()
        if not s.startswith("|") or re.fullmatch(r"\|[\s:|-]+\|?", s):
            if not s.startswith("|"):
                last = []
            continue
        urls = [u.rstrip(".,;") for u in LINK_RE.findall(s) if "openaccountants" not in u]
        if not urls and re.search(r"\|\s*same\s*\|?\s*$", s, re.I):
            urls = list(last)
        if urls:
            last = urls
            yield s, urls


class EGPFigure(str):
    """Only explicit EGP amounts may use Egyptian pound word evidence."""


# Match complete whole-pound cells or ranges in one pass. FIG_RE alone
# accepts a grouped prefix even when there is a percentage or scale suffix.
_EGP_INTEGER = r"[1-9][0-9]{0,2}(?:,[0-9]{3})+"
_EGP_AMOUNTS = re.compile(
    rf"\bEGP\s+({_EGP_INTEGER})(?:\s+to\s+(?:under\s+)?(?:EGP\s+)?({_EGP_INTEGER}))?"
    r"(?=\s*(?:\||$|\bplus tax\b|\bat\s+[0-9]))")


def figures(row):
    """Grouped money/percentages, plus a literal official NBP EUR/PLN rate cell."""
    t = re.sub(r"\]\([^)]*\)", "]", row)
    t = LINK_RE.sub("", t)
    t = IDENT_RE.sub("", t)
    pounds = {m.span(i) for m in _EGP_AMOUNTS.finditer(t) for i in (1, 2) if m[i]}
    result = [EGPFigure(m[0]) if m.span() in pounds else m[0].strip() for m in FIG_RE.finditer(t)]
    cells = row.strip().strip('|').split('|')
    urls = LINK_RE.findall(row)
    # Explicit operand row: one official endpoint, exact currency-pair label,
    # and one complete value cell. Malformed values must fail, not disappear.
    if (len(cells) >= 3 and NBP_FX_LABEL_RE.fullmatch(cells[0].strip())
            and len(urls) == 1 and NBP_EUR_RE.fullmatch(urls[0])):
        result.append(NBPFXFigure(cells[1].strip()))
    return result


def _value(s):
    percent = s.rstrip().endswith("%")
    s = s.replace("$", "").replace("%", "").strip()
    s = s.replace(",", ".") if percent else s.replace(",", "")
    try:
        return float(s)
    except ValueError:
        return None


# A space, no-break space or thin space between digit groups ("1 234,56").
# A space, no-break space, thin space or apostrophe between digit groups ("1 234,56", Swiss "80'000").
GROUP_SPACE_RE = re.compile(r"(?<=\d)[ \u00a0\u202f\u2009'\u2019](?=\d{3}\b)")

_LEK_GROUP_SPACE = r"[ \u00a0\u202f\u2009]"
_WRAPPED_LEK_LEFT = re.compile(
    r"(?P<prose>.*?)\bderi" + _LEK_GROUP_SPACE + r"në"
    + _LEK_GROUP_SPACE + r"(?P<head>.*)", re.I)
_WRAPPED_LEK_RIGHT = re.compile(
    r"(?P<tail>[0-9]+(?:" + _LEK_GROUP_SPACE + r"[0-9]+)*)"
    + _LEK_GROUP_SPACE + r"lek(?:ë)?" + _LEK_GROUP_SPACE + r"(?P<prose>.+)", re.I)


def wrapped_lek_money_values(text):
    """One grouped integer wrapped within a continuous Albanian money phrase.

    Require prose around 'deri në ... lekë', one unindented continuation and
    no column/list clues. This bounded lexical guard is not universal PDF
    paragraph/cell provenance. Never rewrite text or join other numeric lines.
    """
    values = set()
    lines = text.split("\n")
    for left, right in zip(lines, lines[1:]):
        left = left.removesuffix("\r").lstrip(" \u00a0\u202f\u2009")
        right = right.removesuffix("\r")
        if (any(c in left + right for c in "\t\r\f\v\u2028\u2029|:")
                or re.search(_LEK_GROUP_SPACE + r"{2,}", left + right)):
            continue
        first = _WRAPPED_LEK_LEFT.fullmatch(left)
        last = _WRAPPED_LEK_RIGHT.fullmatch(right)
        if not first or not last:
            continue
        before, after = first['prose'], last['prose']
        if (not re.match(r"[^\W\d_]", before) or not re.match(r"[^\W\d_]", after)
                or re.search(r"[\d+\-\u2212]", before)
                or len(re.findall(r"[^\W\d_]{2,}", before)) < 2
                or len(re.findall(r"[^\W\d_]{2,}", after)) < 2):
            continue
        head, tail = first['head'], last['tail']
        if not re.fullmatch(r"[1-9][0-9]{0,2}(?:" + _LEK_GROUP_SPACE + r"[0-9]{3})+", head):
            continue
        groups = re.split(_LEK_GROUP_SPACE, head) + re.split(_LEK_GROUP_SPACE, tail)
        if any(len(group) != 3 for group in groups[1:]):
            continue
        digits = ''.join(groups)
        if len(digits) > len(str(2**53 - 1)):
            continue
        value = int(digits)
        number = float(value)
        # The caller rounds to six decimals. Reject integers whose float spacing
        # can swallow that resolution, as well as non-exact integer conversions.
        if not math.isfinite(number) or int(number) != value or math.ulp(number) >= 1e-6:
            continue
        values.add(value)
    return values


# Laws often write a rate in words ("twenty per cent", "centoventi per cento",
# "diez por ciento", "vingt pour cent", "vinte por cento", 百分之七十). These tables
# give the words for 1 to 200 in each language, so such a rate matches its digit.
def _strip_accents(s):
    import unicodedata
    return "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn")


def _en(n):
    u = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split()
    tens = "_ _ twenty thirty forty fifty sixty seventy eighty ninety".split()
    if n < 20: return [u[n]]
    if n < 100:
        t, r = divmod(n, 10)
        return [tens[t]] if r == 0 else [f"{tens[t]}-{u[r]}", f"{tens[t]} {u[r]}"]
    h, r = divmod(n, 100)
    head = f"{u[h]} hundred"
    return [head] if r == 0 else [f"{head} and {w}" for w in _en(r)] + [f"{head} {w}" for w in _en(r)]


def _it(n):
    u = "zero uno due tre quattro cinque sei sette otto nove dieci undici dodici tredici quattordici quindici sedici diciassette diciotto diciannove".split()
    tens = "_ _ venti trenta quaranta cinquanta sessanta settanta ottanta novanta".split()
    if n < 20: return [u[n]]
    if n < 100:
        t, r = divmod(n, 10)
        if r == 0: return [tens[t]]
        stem = tens[t][:-1] if r in (1, 8) else tens[t]
        return [stem + u[r]] + ([tens[t] + "tre"] if r == 3 else [])
    h, r = divmod(n, 100)
    head = "cento" if h == 1 else u[h] + "cento"
    return [head] if r == 0 else [head + w for w in _it(r)]


def _es(n):
    u = "cero uno dos tres cuatro cinco seis siete ocho nueve diez once doce trece catorce quince dieciseis diecisiete dieciocho diecinueve".split()
    veinti = "veinte veintiuno veintidos veintitres veinticuatro veinticinco veintiseis veintisiete veintiocho veintinueve".split()
    tens = "_ _ veinte treinta cuarenta cincuenta sesenta setenta ochenta noventa".split()
    if n < 20: return [u[n]]
    if n < 30: return [veinti[n - 20]]
    if n < 100:
        t, r = divmod(n, 10)
        return [tens[t]] if r == 0 else [f"{tens[t]} y {u[r]}"]
    if n == 100: return ["cien"]
    if n < 200: return ["ciento " + w for w in _es(n - 100)]
    return ["doscientos"]


def _fr(n):
    u = "zero un deux trois quatre cinq six sept huit neuf dix onze douze treize quatorze quinze seize dix-sept dix-huit dix-neuf".split()
    tens = "_ _ vingt trente quarante cinquante soixante".split()
    if n < 20: return [u[n]]
    if n < 70:
        t, r = divmod(n, 10)
        if r == 0: return [tens[t]]
        return [f"{tens[t]} et un"] if r == 1 else [f"{tens[t]}-{u[r]}"]
    if n < 80:
        r = n - 60
        return ["soixante et onze"] if r == 11 else [f"soixante-{u[r]}"]
    if n < 100:
        r = n - 80
        return ["quatre-vingts"] if r == 0 else [f"quatre-vingt-{u[r]}"]
    if n == 100: return ["cent"]
    if n < 200: return ["cent " + w for w in _fr(n - 100)]
    return ["deux cents"]


def _pt(n):
    u = "zero um dois tres quatro cinco seis sete oito nove dez onze doze treze catorze quinze dezasseis dezassete dezoito dezanove".split()
    br = {16: "dezesseis", 17: "dezessete", 19: "dezenove"}
    tens = "_ _ vinte trinta quarenta cinquenta sessenta setenta oitenta noventa".split()
    if n < 20: return [u[n]] + ([br[n]] if n in br else [])
    if n < 100:
        t, r = divmod(n, 10)
        return [tens[t]] if r == 0 else [f"{tens[t]} e {w}" for w in _pt(r)]
    if n == 100: return ["cem"]
    if n < 200: return ["cento e " + w for w in _pt(n - 100)]
    return ["duzentos"]


PERCENT_WORDS = r"(?:per\s*cent(?:um)?|percent|per\s+cento|por\s+ciento|pour\s+cent|por\s+cento)"
_WORD_VALUES = {}
for _n in range(1, 201):
    for _f in (_en, _it, _es, _fr, _pt):
        for _w in _f(_n):
            _WORD_VALUES[_w] = _n
_WORD_RE = re.compile(r"\b(" + "|".join(re.escape(w) for w in sorted(_WORD_VALUES, key=len, reverse=True))
                      + r")\s*(?:\(\s*[\d.,]+\s*\)\s*)?" + PERCENT_WORDS, re.IGNORECASE)
_ENGLISH_VALUES = {w: n for n in range(1, 201) for w in _en(n)}
_NUMBER_WORDS = {part for word in _ENGLISH_VALUES for part in re.split(r'[ -]+', word)}
_NUMBER_WORDS |= {'zero', 'a', 'half', 'thousand', 'million', 'billion', 'trillion', 'quadrillion', 'quintillion'}
_NUMBER_TOKEN = '(?:' + '|'.join(sorted(_NUMBER_WORDS, key=len, reverse=True)) + ')'
_HALF_PERCENT_RE = re.compile(
    r'\b(?P<phrase>' + _NUMBER_TOKEN + r'(?:[\s-]+' + _NUMBER_TOKEN + r')*)\s*'
    + PERCENT_WORDS + r"\b", re.IGNORECASE)
_SCALED_NUMBER_RE = re.compile(
    r"(?<![\w.,])(?P<number>(?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?)"
    r"\s+(?P<scale>million|billion)\b", re.IGNORECASE)
# German statutes use a decimal comma and the plural "Millionen". Keep the
# complete coefficient so "12,5 Millionen" never supplies a five-million suffix.
_GERMAN_MILLIONS_RE = re.compile(
    r"(?<![\w.,+\-\u2212])(?P<number>\d[\d., \u00a0\u202f\u2009'\u2019]*?)\s+Millionen\b",
    re.IGNORECASE)
_GERMAN_MILLION_COEFFICIENT_RE = re.compile(
    r"(?:\d{1,3}(?:\.\d{3})+|\d{1,3}(?:[ \u00a0\u202f\u2009'\u2019]\d{3})+|\d+)(?:,\d+)?")
# Consume the complete number-word run before looking it up: an unsupported
# "one thousand fifteen million" must never match its "fifteen million" suffix.
_MONEY_CARDINALS = {re.sub(r'[\s-]+', ' ', w): n for n in range(1, 1000) for w in _en(n)}
_MONEY_NUMBER_WORDS = _NUMBER_WORDS | {
    'point', 'minus', 'negative', 'plus', 'quarter', 'quarters', 'third', 'thirds',
    'sextillion', 'septillion', 'octillion', 'nonillion', 'decillion',
}
_MONEY_TOKEN = '(?:' + '|'.join(sorted(_MONEY_NUMBER_WORDS, key=len, reverse=True)) + ')'
_WORD_MONEY_RE = re.compile(
    r'(?<![\w./:\u2010-\u2015-])(?P<phrase>' + _MONEY_TOKEN
    + r'(?:[\s,\u2010-\u2015-]+' + _MONEY_TOKEN + r')*)(?![\w\u2010-\u2015-])',
    re.IGNORECASE)
_MONEY_UNIT_RE = re.compile(
    r'\s+(?:shillings?|dollars?|pounds?|euros?|rupees?|baht|rand)(?![\w\u2010-\u2015-])',
    re.IGNORECASE)
_WORD_MONEY_IDENTIFIER_RE = re.compile(
    r'\b(?:section|sec|article|art|chapter|ch|form|line|schedule|no|ref|id)[:.#]?\s*$',
    re.IGNORECASE)
_ZH_DIGITS = {"一": 1, "二": 2, "两": 2, "三": 3, "四": 4, "五": 5, "六": 6, "七": 7, "八": 8, "九": 9}


def _zh_number(s):
    if s == "百": return 100
    if "十" in s:
        a, _, b = s.partition("十")
        return (_ZH_DIGITS.get(a, 1) if a else 1) * 10 + (_ZH_DIGITS.get(b, 0) if b else 0)
    return _ZH_DIGITS.get(s)


def word_percent_values(page_text):
    """Rates the page writes in words, as numbers (20 for "twenty per cent")."""
    vals, page_text = spanish_decimal_percent_values_and_text(page_text)
    for m in _WORD_RE.finditer(_strip_accents(page_text)):
        vals.add(float(_WORD_VALUES[m.group(1).lower()]))
    for m in _HALF_PERCENT_RE.finditer(page_text):
        words = re.sub(r'[\s-]+', ' ', m.group('phrase').lower())
        while words.startswith(('and ', 'a ')):
            words = words.split(' ', 1)[1]
        fraction = re.search(r'(?:^| )(?:a half|one half|half)$', words)
        if not fraction:
            continue
        prefix = words[:fraction.start()].strip()
        if prefix:
            if not prefix.endswith(' and'):
                continue
            whole = _ENGLISH_VALUES.get(prefix[:-4])
            if whole is None:
                continue  # An unsupported full cardinal must not become a smaller suffix rate.
        else:
            whole = 0
        vals.add(whole + 0.5)
    for m in re.finditer(r"百分之([一二两三四五六七八九十百]{1,4})", page_text):
        v = _zh_number(m.group(1))
        if v: vals.add(float(v))
    return vals


def word_money_values(page_text):
    """Whole English cardinals (1–999) times million/billion, with a money unit."""
    vals = set()
    for m in _WORD_MONEY_RE.finditer(page_text):
        if not _MONEY_UNIT_RE.match(page_text, m.end()):
            continue
        prefix = page_text[max(0, m.start() - 80):m.start()]
        if _WORD_MONEY_IDENTIFIER_RE.search(prefix) or re.search(r'\d[\s,-]*$', prefix):
            continue
        words = re.sub(r'[\s\u2010-\u2015-]+', ' ', m.group('phrase').lower())
        words = re.sub(r'^(?:and )?(?:a )?', '', words, count=1)
        cardinal, _, scale = words.rpartition(' ')
        whole = _MONEY_CARDINALS.get(cardinal)
        if whole is not None and scale in ('million', 'billion'):
            vals.add(whole * (1_000_000 if scale == 'million' else 1_000_000_000))
    return vals


# A fraction coefficient must name a supported financial base, not an arbitrary
# noun that might be a unit quantity. A complete base ends at punctuation/end or
# a supported relative/prepositional continuation; 'benefit units' is not one.
_HALF_FINANCIAL_BASE_RE = re.compile(
    r'\s+of\s+(?:(?:a|an|the|such|that|those|these|any|each|its|their|your)\s+)?'
    r'(?:(?:social[\s-]+security\s+)?benefits?|'
    r'(?:(?:modified\s+)?adjusted\s+gross\s+|gross\s+|taxable\s+)?income|excess|AGI|tax)\b'
    r'(?=\s*(?:$|[.,;:)\]]|(?:received|described|paid|withheld|due|for|from|during|in|on|of|that|which)\b))',
    re.I)


def half_fraction_percent_values(page_text):
    """Literal 'one-half of <financial base>', only for percentage claims.

    Reuse the complete English number-word run to reject a smaller suffix in
    unsupported compounds. Unsupported objects remain misses; there is no
    arbitrary-unit inference or general fraction/arithmetic evaluation.
    """
    import unicodedata
    vals = set()
    for match in _WORD_MONEY_RE.finditer(page_text):
        prefix = page_text[max(0, match.start() - 80):match.start()]
        phrase = match['phrase']
        # A clause's ', plus one-half of ...' is an additive term, not a
        # malformed compound cardinal. Do not strip arbitrary numeric prefixes.
        if re.search(r'[,;:]\s*$', prefix):
            phrase = re.sub(r'^plus\s+', '', phrase, flags=re.I)
        if not re.fullmatch(r'one(?:[ \u00a0\u202f\u2009]+|-)half', phrase, re.I):
            continue
        last = prefix.rstrip()[-1:]
        if (_WORD_MONEY_IDENTIFIER_RE.search(prefix)
                or (last and unicodedata.category(last) == 'Sc')
                or re.search(r'(?:\d[\w.,]*[\s.,+\-\u2212]*|[+/\-\u2212]\s*)$', prefix)
                or re.search(r'\b' + _MONEY_TOKEN + r'\s+of\s+(?:(?:a|an|the)\s+)?$', prefix, re.I)):
            continue
        if not _HALF_FINANCIAL_BASE_RE.match(page_text, match.end()):
            continue
        vals.add(50.0)
    return vals


class PageValues(set):
    """Keep the narrow evidence needed for fraction and decimal-ratio matching.

    Ordinary values retain the existing untyped literal contract. A new word
    fraction never enters that set, and an explicitly labelled percentage is
    not also evidence of a bare decimal ratio one hundred times as large.
    Verified NBP mid values use a separate exact-decimal FX channel.
    German cardinal money stays separate so it cannot prove a percentage or ratio.
    """
    def __init__(self, values=(), *, ratio_values=(), fraction_percents=(), fx_rates=(), money_values=()):
        super().__init__(values)
        self.ratio_values = set(ratio_values)
        self.fraction_percents = set(fraction_percents)
        self.fx_rates = set(fx_rates)
        self.money_values = set(money_values)


_NUMERIC_PERCENT_SUFFIX_RE = re.compile(r'\s*(?:%|' + PERCENT_WORDS + r'\b)', re.I)



# Spanish statutory money amounts: consume the whole cardinal before the unit,
# including unsupported tokens, so a malformed compound cannot match a suffix.
_ES_UNITS = dict(zip("cero uno dos tres cuatro cinco seis siete ocho nueve diez once doce trece catorce quince dieciseis diecisiete dieciocho diecinueve".split(), range(20)))
_ES_UNITS.update({"un": 1})
_ES_SMALL = {w: n for n in range(1, 100) for w in _es(n)} | _ES_UNITS
_ES_HUNDREDS = dict(zip("cien ciento doscientos trescientos cuatrocientos quinientos seiscientos setecientos ochocientos novecientos".split(), [100, 100, 200, 300, 400, 500, 600, 700, 800, 900]))
# Feminine hundreds agree with unidades de inversión in Mexican statutes.
_ES_HUNDREDS.update(dict(zip(
    "doscientas trescientas cuatrocientas quinientas seiscientas setecientas ochocientas novecientas".split(),
    range(200, 1000, 100))))
_ES_NUMBER_WORDS = set(" ".join(_ES_SMALL).split()) | set(_ES_HUNDREDS) | set("mil millon millones billon billones trillon trillones coma punto menos negativo cero medio media y una veintiuna veintiun".split())
_ES_TOKEN = "(?:" + "|".join(sorted(_ES_NUMBER_WORDS, key=len, reverse=True)) + ")"
_ES_MONEY_RE = re.compile(r"(?<!\w)(?P<phrase>" + _ES_TOKEN + r"(?:[\s,-]+" + _ES_TOKEN + r")*)(?![\w-])\s+(?:de\s+)?(?:euros?|pesos?|unidad(?:es)?\s+de\s+inversion)\b", re.I)


def _es_cardinal(words):
    phrase = " ".join(words)
    if phrase in _ES_SMALL:
        return _ES_SMALL[phrase]
    if words and words[0] in _ES_HUNDREDS:
        h = _ES_HUNDREDS[words[0]]
        if len(words) == 1:
            return h if words[0] != "ciento" else None
        tail = _ES_SMALL.get(" ".join(words[1:]))
        if words[0] != "cien" and tail and tail < 100:
            return h + tail
    return None


# Consume the whole Spanish numeric run, even when malformed, before generic
# integer-word matching can mistake its fractional tail for a separate rate.
# The digit runs are possessive (*+): a digit run may itself hold commas, and commas
# also separate tokens, so without it a long run of numbers (a tax table) has
# exponentially many readings and the check never finishes.
_ES_DECIMAL_TOKEN = r"(?:" + _ES_TOKEN + r"|\d[\w.,]*+|(?:punto|coma)\d[\w.,]*+)"
_ES_DECIMAL_PERCENT_RE = re.compile(
    r"(?<![\w.,-])(?P<phrase>" + _ES_DECIMAL_TOKEN + r"(?:[\s,-]+" + _ES_DECIMAL_TOKEN
    + r")*)(?![\w-])\s+por\s+(?P<unit>ciento\w*)", re.I)


def spanish_decimal_percent_values_and_text(text):
    """Literal Spanish word decimals, retaining leading fractional zeroes."""
    values = set()
    text = _strip_accents(text)
    if not re.search(r"\spor\s+ciento", text, re.I):
        return values, text  # no Spanish percentage on the page: nothing to read

    def replace(match):
        phrase = match.group('phrase').lower()
        if not re.search(r"\b(?:punto|coma)(?![a-z])", phrase):
            return match.group()
        # Always hide a complete decimal run from suffix matching, including
        # malformed syntax. Never turn 'menos uno punto ...' into a positive rate.
        prefix = text[max(0, match.start() - 80):match.start()]
        if (match.group('unit').lower() != 'ciento' or '-' in phrase or re.search(r'\d', phrase)
                or re.search(r"(?:\d[\s,.-]*|[+\-\u2212]\s*|\b(?:articulo|seccion|capitulo)\s*)$", prefix)):
            return ' '
        words = phrase.split()
        if words and words[0] == 'y':
            words = words[1:]
        separators = [i for i, word in enumerate(words) if word in ('punto', 'coma')]
        if len(separators) != 1:
            return ' '
        i = separators[0]
        whole, fraction = _es_cardinal(words[:i]), words[i + 1:]
        zeros = 0
        while fraction and fraction[0] == 'cero':
            zeros += 1
            fraction = fraction[1:]
        tail = _es_cardinal(fraction) if fraction else 0
        places = zeros + (len(str(tail)) if fraction else 0)
        if whole is not None and tail is not None and 1 <= places <= 6:
            values.add(round(float(Decimal(whole) + Decimal(tail) / 10**places), 6))
        return ' '

    return values, _ES_DECIMAL_PERCENT_RE.sub(replace, text)


def spanish_money_values(text):
    values = set()
    text = _strip_accents(text).lower()
    for match in _ES_MONEY_RE.finditer(text):
        prefix = text[max(0, match.start() - 80):match.start()]
        if re.search(r"(?:\d[\s,.-]*|[+\-\u2212]\s*|\b(?:articulo|seccion|capitulo)\s*)$", prefix):
            continue
        words = re.sub(r"[\s,]+", " ", match.group("phrase")).split()
        total, last = 0, 10**12
        valid = True
        for scale, multiplier in (("millon", 1_000_000), ("millones", 1_000_000), ("mil", 1000)):
            if scale not in words:
                continue
            i = words.index(scale)
            n = _es_cardinal(words[:i]) if i else (1 if scale in ("millon", "mil") else None)
            if n is None or n <= 0 or multiplier >= last or (scale == "millon" and n != 1) or (scale == "millones" and n < 2):
                valid = False
                break
            total += n * multiplier
            last, words = multiplier, words[i + 1:]
        if words:
            tail = _es_cardinal(words)
            if tail is None or tail >= last:
                valid = False
            else:
                total += tail
        if valid and total > 0:
            values.add(total)
    return values


_DE_UNITS = dict(zip("ein zwei drei vier fünf sechs sieben acht neun".split(), range(1, 10)))
_DE_SMALL = _DE_UNITS | dict(zip(
    "zehn elf zwölf dreizehn vierzehn fünfzehn sechzehn siebzehn achtzehn neunzehn".split(),
    range(10, 20))) | {"eins": 1}
_DE_TENS = dict(zip(
    "zwanzig dreißig vierzig fünfzig sechzig siebzig achtzig neunzig".split(),
    range(20, 100, 10)))
_DE_SMALL |= _DE_TENS | {one + "und" + ten: u + t
                          for one, u in _DE_UNITS.items() for ten, t in _DE_TENS.items()}
_DE_SMALL = {word.casefold(): value for word, value in _DE_SMALL.items()}
_DE_MONEY_RE = re.compile(
    r"(?<![\w./:\u2010-\u2015-])(?P<word>[^\W\d_]+)\s+euros?(?![\w\u2010-\u2015-])", re.I)
_DE_NUMBER_MODIFIERS = {
    "null", "eine", "einer", "einem", "einen", "million", "millionen", "milliarde", "milliarden",
    "billion", "billionen", "trillion", "trillionen", "komma", "punkt", "minus", "plus",
    "negativ", "negative", "negativer", "negativen", "negativem", "negatives",
    "halb", "halbe", "halben", "hälfte", "drittel", "viertel",
}
_DE_NUMBER_RUN_RE = re.compile(
    r"(?:" + "|".join(re.escape(w) for w in sorted(
        set(_DE_SMALL) | _DE_NUMBER_MODIFIERS | {"hundert", "tausend", "und"},
        key=len, reverse=True)) + r")++")
_DE_MONEY_IDENTIFIER_RE = re.compile(
    r"(?:§|\b(?:art\.?|artikel|absatz|nr\.?|nummer|formular|zeile|kapitel|ref|id)[:.#]?)\s*$", re.I)


def _de_cardinal(word):
    """One whole German compound, 1–999999; unsupported scales never yield a suffix."""
    def small(text):
        if "hundert" not in text:
            return _DE_SMALL.get(text)
        if text.count("hundert") != 1:
            return None
        head, tail = text.split("hundert")
        h = _DE_UNITS.get(head) if head else 1
        t = _DE_SMALL.get(tail) if tail else 0
        return h * 100 + t if h and t is not None else None

    word = word.casefold()
    if len(word) > 100 or word.count("tausend") > 1:
        return None
    if "tausend" not in word:
        return small(word)
    head, tail = word.split("tausend")
    h = small(head) if head else 1
    t = small(tail) if tail else 0
    if head.endswith("eins"):
        return None  # The compound coefficient uses "ein", not standalone "eins".
    return h * 1000 + t if h and t is not None else None


def german_money_values(text):
    """Literal cardinal Euro amounts, excluding malformed runs, signs and ratios."""
    values = set()
    for match in _DE_MONEY_RE.finditer(text):
        value = _de_cardinal(match['word'])
        if value is None:
            continue
        start = max(0, match.start() - 200)
        prefix, suffix = text[start:match.start()], text[match.end():match.end() + 80]
        prefix = re.sub(r'(?:\bEUR|€)\s*$', '', prefix, flags=re.I)
        if (_DE_MONEY_IDENTIFIER_RE.search(prefix)
                or re.search(r"(?:\d[\w.,]*[\s,./:+\-\u2212]*|[+/÷\-\u2010-\u2015\u2212%$£]\s*)$", prefix)
                or re.match(r"\s*(?:[%/÷]|[.,]\s*\d|prozent\b|vom\s+hundert\b)", suffix, re.I)):
            continue
        if re.search(r"\b(?:USD|GBP|CHF|DKK|SEK|NOK|PLN|RON|CAD|AUD|JPY|KRW)\s*$", prefix, re.I):
            continue
        previous = re.search(r"([^\W\d_]+)[\s,.:;]+(?:und[\s,.:;]+)?$", prefix, re.I)
        if previous:
            word = previous[1].casefold()
            if ((previous.start(1) == 0 and start and text[start - 1].isalnum())
                    or _DE_NUMBER_RUN_RE.fullmatch(word)):
                continue
        values.add(value)
    return values


def spaced_cent_values(text):
    """PDF form constants such as '7 455 70', never joined across lines/columns.

    Consume and validate the entire run. Adjacent constants on a form line are
    accepted only when every group has an unambiguous thousands/cents shape.
    """
    values = set()
    for match in re.finditer(r"(?<![\d.,])\d+(?:[ \u00a0\u202f\u2009]\d+)+(?![\d.,])", text):
        groups = re.split(r"[ \u00a0\u202f\u2009]", match.group())
        parsed = set()
        i = 0
        while i < len(groups):
            whole = groups[i]
            if not 1 <= len(whole) <= 3 or (whole.startswith("0") and whole != "0"):
                break
            i += 1
            thousands = 0
            while i < len(groups) and len(groups[i]) == 3:
                whole += groups[i]
                thousands += 1
                i += 1
            if i == len(groups) or len(groups[i]) != 2 or (not thousands and whole != "0"):
                break
            parsed.add(float(whole + "." + groups[i]))
            i += 1
        else:
            values |= parsed
    return values

# Consume entire Korean Arabic-number compounds, including unsupported units,
# before parsing. A malformed "1경5억원" must not fall back to "5억원".
_KO_CHARS = r"0-9.,십백천만억조경해자양구간정재극일이삼사오육칠팔구영공"
_KO_START = (r"(?:(?<![A-Za-z_" + _KO_CHARS + r"])[0-9]|(?<!\w)[십백천만억조경해자양구간정재극일이삼사오육칠팔구영공])")
_KO_COMPOUND = (_KO_START + r"[" + _KO_CHARS + r"]*(?:\s+[0-9십백천만억조경해자양구간정재극]["
                + _KO_CHARS + r"]*)*(?<![.,])")
_KO_FRACTION_RE = re.compile(_KO_COMPOUND + r"\s*분의\s*" + _KO_COMPOUND
                             + r"(?:\s*분의\s*(?:" + _KO_COMPOUND + r")?[^\s<>()|;]*)*")
_KO_MONEY_RE = re.compile(_KO_COMPOUND + r"\s*원")
_KO_NUMBER_RE = re.compile(r"(?:[0-9]{1,3}(?:,[0-9]{3})+|[0-9]+)(?:\.[0-9]+)?")
_KO_SMALL = {'십': 10, '백': 100, '천': 1000}
_KO_LARGE = {'만': 10_000, '억': 100_000_000, '조': 1_000_000_000_000}


def _korean_number(text):
    """Parse a complete descending Korean compound with Arabic coefficients."""
    tokens = re.findall(r'[0-9][0-9.,]*|[^\s]', text)
    if not any(token[0].isdigit() for token in tokens):
        return None  # A unit heading such as "억원" is not an amount.
    total = group = Decimal(0)
    pending = None
    last_small, last_large = 10_000, 10**16
    for token in tokens:
        if _KO_NUMBER_RE.fullmatch(token):
            if pending is not None:
                return None
            pending = Decimal(token.replace(',', ''))
        elif token in _KO_SMALL:
            unit = _KO_SMALL[token]
            if unit >= last_small or (pending is not None and pending >= 10):
                return None
            group += (pending if pending is not None else 1) * unit
            pending, last_small = None, unit
        elif token in _KO_LARGE:
            unit = _KO_LARGE[token]
            coefficient = group + (pending if pending is not None else 0)
            if unit >= last_large or not coefficient or coefficient >= 10_000:
                return None
            if pending is not None and last_small < 10_000 and pending >= last_small:
                return None
            total += coefficient * unit
            group, pending, last_small, last_large = Decimal(0), None, 10_000, unit
        else:
            return None
    if pending is not None and last_small < 10_000 and pending >= last_small:
        return None
    remainder = group + (pending if pending is not None else 0)
    if last_large < 10**16 and remainder >= last_large:
        return None
    return total + remainder


def korean_values_and_text(page_text):
    """Normalize won compounds and literal fractions; hide their bare coefficients."""
    vals = set()

    def fraction(match):
        parts = match.group().split('분의')
        if len(parts) == 2:
            denominator, numerator = map(_korean_number, parts)
            if denominator is not None and denominator > 0 and numerator is not None:
                vals.add(round(float(numerator / denominator * 100), 6))
        return ' '

    def money(match):
        value = _korean_number(match.group()[:-1])
        if value is not None:
            vals.add(round(float(value), 6))
        return ' '

    page_text = _KO_FRACTION_RE.sub(fraction, page_text)
    return vals, _KO_MONEY_RE.sub(money, page_text)


_AL_SCALES = {'milion': 1_000_000, 'milione': 1_000_000,
              'miliard': 1_000_000_000, 'miliarde': 1_000_000_000}
# Unsupported number words/scales are consumed, not parsed: a compound must
# never supply a smaller, apparently valid Arabic-coefficient suffix.
_AL_NUMBER_WORDS = (
    'zero një nje dy tre katër kater pesë pese gjashtë gjashte shtatë shtate '
    'tetë tete nëntë nente dhjetë dhjete njëmbëdhjetë njembedhjete '
    'dymbëdhjetë dymbedhjete trembëdhjetë trembedhjete katërmbëdhjetë '
    'katermbedhjete pesëmbëdhjetë pesembedhjete gjashtëmbëdhjetë '
    'gjashtembedhjete shtatëmbëdhjetë shtatembedhjete '
    'tetëmbëdhjetë tetembedhjete nëntëmbëdhjetë nentembedhjete '
    'njëzet njezet tridhjetë tridhjete dyzet pesëdhjetë pesedhjete '
    'gjashtëdhjetë gjashtedhjete shtatëdhjetë shtatedhjete tetëdhjetë '
    'tetedhjete nëntëdhjetë nentedhjete qind njëqind njeqind mijë mije '
    'milion milionë milione miliard miliardë miliarde bilion bilionë bilione '
    'trilion trilionë trilione gjysmë gjysme pikë pike presje minus plus '
    'negativ negative e USD EUR GBP CHF'
).split()
_AL_COMPOUND_WORD = (r'(?:[^\W\d_]*(?:qind|dhjet[eë]|mij[eë])|'
                     r'(?:(?:nj[eë]|dy|tre|kat[eë]r|pes[eë]|gjasht[eë]|shtat[eë]|tet[eë]|n[eë]nt[eë])?'
                     r'qind|nj[eë]zet|dyzet|(?:tri|pes[eë]|gjasht[eë]|shtat[eë]|tet[eë]|n[eë]nt[eë])'
                     r'dhjet[eë])[^\W\d_]+)')
_AL_NUMERIC_PUNCT = r'+\-−.,/%$€£'
# The same punctuation is consumed before, within and after numeric tokens,
# and as standalone tokens: whitespace cannot restart a malformed number.
# Digit-start alphanumeric tokens are consumed too, solely for rejection.
_AL_NUMBER_TOKEN = (r'(?:[' + _AL_NUMERIC_PUNCT + r']*\d[\w' + _AL_NUMERIC_PUNCT
                    + r']*|[' + _AL_NUMERIC_PUNCT + r']|(?:'
                    + '|'.join(re.escape(w) for w in sorted(set(_AL_NUMBER_WORDS), key=len, reverse=True)
                               if not re.fullmatch(_AL_COMPOUND_WORD, w))
                    + '|' + _AL_COMPOUND_WORD + r')\b)')
_AL_MONEY_RUN_RE = re.compile(
    r'(?<![\w' + _AL_NUMERIC_PUNCT + r'])(?P<phrase>' + _AL_NUMBER_TOKEN
    + r'(?:\s+' + _AL_NUMBER_TOKEN + r')*)\s+lek(?:ë|e)?\b(?!%)', re.I)


def albanian_money_values_and_text(text):
    """Integer Arabic coefficient + million/billion + explicit Albanian lek unit."""
    values = set()

    def money(match):
        phrase = _strip_accents(match.group('phrase')).lower()
        if not re.search(r'\b(?:milion\w*|miliard\w*|bilion\w*|trilion\w*)\b', phrase):
            return match.group()  # Ordinary unscaled lek figures keep their existing handling.
        valid = re.fullmatch(r'([1-9][0-9]*)\s+(milion|milione|miliard|miliarde)', phrase)
        if valid:
            try:
                values.add(int(valid[1]) * _AL_SCALES[valid[2]])
            except ValueError:
                pass  # An oversized coefficient must fail closed, not abort source checking.
        return ' '  # Hide the complete run, including invalid compounds and bare coefficients.

    return values, _AL_MONEY_RUN_RE.sub(money, text)


_DK_SPACE = r'[ \u00a0\u202f\u2009]'
_DK_NUMERIC_PUNCT = r'+\-−.,/%$€£'
# Consume the complete numeric/scale/currency run, including invalid compounds,
# so neither a suffix amount nor its unscaled coefficient becomes evidence.
_DK_NUMBER_TOKEN = (
    r'(?:[' + _DK_NUMERIC_PUNCT + r']*[0-9][\w' + _DK_NUMERIC_PUNCT + r']*|'
    r'[' + _DK_NUMERIC_PUNCT + r']|(?:mio|mia)\.(?!\w)|'
    r'(?:million|millioner|milliard|milliarder|tusind|minus|plus|DKK|EUR|USD|GBP|CHF|NOK|SEK)\b)')
_DK_MONEY_RUN_RE = re.compile(
    r'(?<![\w' + _DK_NUMERIC_PUNCT + r'])(?P<phrase>' + _DK_NUMBER_TOKEN
    + r'(?:\s+' + _DK_NUMBER_TOKEN + r')*)\s+kr\.(?![\w%])', re.I)
_DK_COEFFICIENT = (r'(?:0|[1-9][0-9]*|[1-9][0-9]{0,2}(?:\.[0-9]{3})+|'
                   r'[1-9][0-9]{0,2}(?:' + _DK_SPACE + r'[0-9]{3})+)(?:,[0-9]+)?')
_DK_MILLION_RE = re.compile(
    r'(?:DKK' + _DK_SPACE + r'+)?(?P<number>' + _DK_COEFFICIENT + r')\s+mio\.', re.I)


def danish_money_values_and_text(text):
    """Bound Danish 'mio. kr.' only; mask coefficients before other normalizers."""
    values = set()

    def money(match):
        phrase = match.group('phrase')
        if not re.search(r'\bmio\.', phrase, re.I):
            return match.group()  # No expansion of other scales or unscaled krone amounts.
        valid = _DK_MILLION_RE.fullmatch(phrase)
        if valid and not any(c in phrase for c in '\t\f\v\u2028\u2029'):
            number = re.sub(_DK_SPACE, '', valid['number']).replace('.', '').replace(',', '.')
            try:
                parts = Decimal(number).as_tuple()
                amount = Decimal((parts.sign, parts.digits, parts.exponent + 6))
                value = round(float(amount), 6)
                # Match the reader's numeric precision without rounding a source
                # into another amount or admitting unsafe large-integer neighbours.
                if (math.isfinite(value) and amount <= 2**53 - 1
                        and Decimal(str(value)) == amount):
                    values.add(value)
            except (ValueError, OverflowError, InvalidOperation):
                pass
        return ' '

    return values, _DK_MONEY_RUN_RE.sub(money, text)


def page_values(page_text):
    """Every number on the page, read the English way (1,234.56) and the European way
    (1.234,56, 1 234,56, 2,25 %), so a page that writes figures with a decimal comma is
    not reported as a miss."""
    if isinstance(page_text, NBPRateText):
        return PageValues(fx_rates=(page_text.mid,))
    danish, page_text = danish_money_values_and_text(page_text)
    wrapped_values = wrapped_lek_money_values(page_text)
    vals, page_text = albanian_money_values_and_text(page_text)
    korean, page_text = korean_values_and_text(page_text)
    vals |= wrapped_values | korean
    page_text = re.sub(r"\.{2,}", " ", page_text)  # dot leaders: "250,400.....3,916.09"
    ratio_values = set(vals)
    for text in (page_text, GROUP_SPACE_RE.sub("", page_text)):
        for match in NUM_RE.finditer(text):
            number = match.group()
            parsed = set()
            v = _value(number)
            if v is not None:
                parsed.add(round(v, 6))
            try:
                parsed.add(round(float(number.replace(".", "").replace(",", ".")), 6))
            except ValueError:
                pass
            vals |= parsed
            if not _NUMERIC_PERCENT_SUFFIX_RE.match(text, match.end()):
                ratio_values |= parsed
    vals |= word_percent_values(page_text)
    other_values = word_money_values(page_text) | spanish_money_values(page_text) | spaced_cent_values(page_text)
    for m in _SCALED_NUMBER_RE.finditer(page_text):
        multiplier = 1_000_000 if m.group('scale').lower() == 'million' else 1_000_000_000
        other_values.add(round(float(Decimal(m.group('number').replace(',', '')) * multiplier), 6))
    for m in _GERMAN_MILLIONS_RE.finditer(page_text):
        number = m.group('number').strip()
        if (not _GERMAN_MILLION_COEFFICIENT_RE.fullmatch(number)
                or re.search(r"[+\-\u2212][ \u00a0\u202f\u2009]*$", page_text[:m.start()])):
            continue
        number = GROUP_SPACE_RE.sub('', number).replace('.', '').replace(',', '.')
        other_values.add(round(float(Decimal(number) * 1_000_000), 6))
    return PageValues(vals | other_values | danish, ratio_values=ratio_values | other_values,
                      fraction_percents=half_fraction_percent_values(page_text),
                      money_values=german_money_values(page_text))


def found(fig, vals):
    if isinstance(fig, NBPFXFigure):
        return bool(NBP_DECIMAL_RE.fullmatch(fig)) and Decimal(fig) in getattr(vals, 'fx_rates', ())
    v = _value(fig)
    if v is None:
        return True
    if not fig.endswith("%") and round(v, 6) in getattr(vals, 'money_values', ()):
        return True
    if round(v, 6) in vals:
        return True
    if fig.endswith("%"):
        if round(v, 6) in getattr(vals, 'fraction_percents', ()):
            return True
        # 5.2% written as a bare 0.052 (rate sheets), not an explicit 0.052%.
        if round(v / 100, 6) in getattr(vals, 'ratio_values', vals):
            return True
    return False


def read_bytes(raw):
    """Bytes of a fetched URL to plain text."""
    if raw[:4] == b"%PDF":
        r = subprocess.run(["pdftotext", "-layout", "-", "-"], input=raw, capture_output=True)
        return r.stdout.decode("utf-8", "replace")
    if raw[:2] == b"PK":
        try:
            z = zipfile.ZipFile(io.BytesIO(raw))
            xml = " ".join(z.read(n).decode("utf-8", "ignore") for n in z.namelist() if n.endswith(".xml"))
            # Some law sites (consigliograndeegenerale.sm) serve a ZIP of PDFs.
            pdfs = " ".join(read_bytes(z.read(n)) for n in z.namelist() if n.lower().endswith(".pdf"))
            return re.sub(r"<[^>]+>", " ", xml) + " " + pdfs
        except zipfile.BadZipFile:
            return ""
    t = raw.decode("utf-8", "replace")
    flight = next_flight_text(t)
    article = next_data_text(t)
    # Some sites (vero.fi) keep a table as JSON inside a long attribute value: keep that text too.
    attrs = " ".join(html.unescape(a) for a in re.findall(r'="([^"]{50,})"', t))
    t = re.sub(r"(?is)<script\b.*?</script\b[^>]*>|<style\b.*?</style\b[^>]*>", " ", t)
    return html.unescape(re.sub(r"<[^>]+>", " ", t)) + flight + article + (" " + attrs if attrs else "")


# Next.js sites (finlex.fi and others) ship the page text inside
# <script>self.__next_f.push([1,"..."])</script> blocks, not in the HTML body.
NEXT_F_RE = re.compile(r'self\.__next_f\.push\(\[\d+,("(?:[^"\\]|\\.)*")\]\)')


def next_flight_text(page):
    """The text carried in Next.js data blocks, or "" when the page has none."""
    parts = []
    for lit in NEXT_F_RE.findall(page):
        try:
            parts.append(json.loads(lit))
        except ValueError:
            continue
    if not parts:
        return ""
    return " " + html.unescape(re.sub(r"<[^>]+>", " ", "".join(parts)))


def next_data_text(page):
    """Article bodies in Pages Router JSON, excluding analytics, IDs and other metadata."""
    bodies = []

    class DataScripts(HTMLParser):
        def __init__(self):
            super().__init__(convert_charrefs=False)
            self.active = False
            self.buffer = []
            self.scripts = []

        def handle_starttag(self, tag, attrs):
            if tag == 'script':
                ids = [value for key, value in attrs if key == 'id']
                self.active = ids == ['__NEXT_DATA__']
                self.buffer = []

        def handle_data(self, data):
            if self.active:
                self.buffer.append(data)

        def handle_endtag(self, tag):
            if tag == 'script' and self.active:
                self.scripts.append(''.join(self.buffer))
                self.active = False

    parser = DataScripts()
    parser.feed(page)
    parser.close()

    def article_bodies(node):
        if not isinstance(node, dict):
            return
        for key in ('articleBody', 'body', 'content', 'detail'):
            value = node.get(key)
            if isinstance(value, str):
                bodies.append(value)
        for key in ('article', 'post', 'news', 'news_detail', 'news_detial', 'response', 'data'):
            article_bodies(node.get(key))

    for body in parser.scripts:
        try:
            data = json.loads(body)
        except (ValueError, TypeError):
            continue
        if isinstance(data, dict) and isinstance(data.get('props'), dict):
            article_bodies(data['props'].get('pageProps'))
    text = re.sub(r'(?is)<script\b.*?</script\b[^>]*>|<style\b.*?</style\b[^>]*>', ' ', ' '.join(bodies))
    return ' ' + html.unescape(re.sub(r'<[^>]+>', ' ', text)) if text else ''


_cache = {}

# FisconetPlus (Belgium) pages are a script shell; the same document is served as JSON,
# with base64 content (a PDF or HTML), by the public REST endpoint.
FISCONET_RE = re.compile(r"fisconet[^/]*/document/([0-9a-fA-F-]{8,})")


def fisconet_text(doc_id):
    import base64
    r = subprocess.run(["curl", "-sL", "-m", "90", "-A", "Mozilla/5.0", "-H", "Accept: application/json",
                        "https://eservices.minfin.fgov.be/myminfin-rest/fisconetPlus/public/document/" + doc_id],
                       capture_output=True)
    try:
        content = json.loads(r.stdout)["data"]["content"]["content"]
    except (ValueError, KeyError, TypeError):
        return ""
    if content.lstrip().startswith("<"):
        return html.unescape(re.sub(r"<[^>]+>", " ", content))
    try:
        return read_bytes(base64.b64decode(content))
    except ValueError:
        return ""


RETS_HOST_RE = re.compile(r"^https://www\.retsinformation\.dk(?:/|$)")
RETS_LTA_RE = re.compile(r"^https://www\.retsinformation\.dk/eli/lta/([0-9]{4})/([0-9]+)(?:#[^\s]*)?$")
RETS_MAIN_RE = re.compile(r"/static/js/main\.[0-9a-f]+\.js")
RETS_JS_MESSAGE = "you need to enable javascript to run this app"
RETS_DENIAL_RE = re.compile(r"access denied|request rejected|verifying your browser|captcha|just a moment", re.I)


class RetsHTML(HTMLParser):
    """Visible text and the observed app's head markers; attributes are not evidence."""
    def __init__(self):
        super().__init__()
        self.in_head = self.in_title = False
        self.skipped = 0
        self.bases, self.titles, self.main_scripts, self.text = [], [], [], []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "head":
            self.in_head = True
        if self.in_head:
            if tag == "base":
                self.bases.append(attrs.get("href"))
            if tag == "title":
                self.in_title = True
            src = attrs.get("src")
            if tag == "script" and isinstance(src, str) and RETS_MAIN_RE.fullmatch(src):
                self.main_scripts.append(src)
        if tag in ("script", "style"):
            self.skipped += 1

    def handle_endtag(self, tag):
        if tag == "head":
            self.in_head = False
        if tag == "title":
            self.in_title = False
        if tag in ("script", "style") and self.skipped:
            self.skipped -= 1

    def handle_data(self, data):
        if self.in_title:
            self.titles.append(data)
        if not self.skipped:
            self.text.append(data)


def retsinformation_text(url, raw):
    """Read the observed canonical-lta UI contract, never an alternate after denial."""
    route = RETS_LTA_RE.fullmatch(url)
    page = RetsHTML()
    page.feed(raw.decode("utf-8", "replace"))
    if (not route or page.bases != ["/"] or len(page.main_scripts) != 1
            or "".join(page.titles).strip() != "Retsinformation"
            or RETS_DENIAL_RE.search(" ".join(page.text))
            or " ".join(" ".join(page.text).split()) !=
               "Retsinformation You need to enable JavaScript to run this app."):
        return ""
    # Publisher main.7ed0f344.js (4 Dec 2026): POST api/document/ + canonical ELI,
    # non-raw mode. No redirects or alternate endpoint after a failed request.
    endpoint = "https://www.retsinformation.dk/api/document/eli/lta/" + "/".join(route.groups())
    try:
        response = subprocess.run([
            "curl", "-s", "-m", "45", "-A", "Mozilla/5.0 (OpenAccountants figure check)",
            "-H", "Accept: application/json", "-H", "Content-Type: application/json",
            "--data", '{"isRawHtml":false}', "-w", "\n%{http_code}", endpoint,
        ], capture_output=True)
        if response.returncode or not response.stdout[-3:].startswith(b"2"):
            return ""
        records = json.loads(response.stdout[:-4])
        if not isinstance(records, list) or len(records) != 1 or not isinstance(records[0], dict):
            return ""
        document = records[0]
        if type(document.get("id")) is not int or document["id"] <= 0:
            return ""
        items = document.get("metadata")
        if not isinstance(items, list):
            return ""
        metadata = {}
        for item in items:
            if (not isinstance(item, dict) or not isinstance(item.get("displayName"), str)
                    or not isinstance(item.get("displayValue"), str) or item["displayName"] in metadata):
                return ""
            metadata[item["displayName"]] = item["displayValue"]
        # These are actual publisher identity fields, not digits parsed from a title.
        if (metadata.get("Forskriftens nummer") != route[2]
                or metadata.get("År for udstedelse") != route[1]
                or metadata.get("Offentliggjort i (publiceringsmedie)") != "Lovtidende A"
                or not document.get("accessionNumber")
                or metadata.get("Accession") != document["accessionNumber"]):
            return ""
        native = document.get("documentHtml")
        if not isinstance(native, str):
            return ""
        body = RetsHTML()
        body.feed(native)
        text = " ".join(body.text)
        if body.main_scripts or RETS_JS_MESSAGE in text.lower() or RETS_DENIAL_RE.search(text):
            return ""
        return text if len(text.strip()) >= 400 else ""
    except (ValueError, TypeError, OSError, subprocess.SubprocessError):
        return ""


# Recognize unsupported navigation variants too, so shells never reach generic HTML.
LEYCHILE_NAV_RE = re.compile(r"^https?://www\.bcn\.cl/leychile/navegar(?:[/?#]|$)", re.I)
LEYCHILE_MAIN_RE = re.compile(r"main\.[0-9a-f]+\.bundle\.js\Z")
LEYCHILE_LOADING = "este proceso demora demasiado"
LEYCHILE_DENIAL_RE = re.compile(
    r"access denied|request rejected|verifying your browser|just a moment|"
    r"sesion_web_requerida|complete the captcha|verify you are human", re.I)


class LeyChileHTML(HTMLParser):
    """Body text only: attributes, head metadata and executable code are not law."""
    VOID = set("area base br col embed hr img input link meta param source track wbr".split())

    def __init__(self):
        super().__init__()
        self.text, self.bases, self.titles, self.main_scripts, self.stack = [], [], [], [], []
        self.skipped = self.in_title = self.app_roots = self.loaders = self.scripts = 0
        self.valid = True

    def handle_starttag(self, tag, attrs):
        values = dict(attrs)
        if tag not in self.VOID:
            self.stack.append(tag)
        if tag in ("head", "script", "style", "noscript"):
            self.skipped += 1
        if tag == "title":
            self.in_title += 1
        if tag == "base":
            self.bases.append(values.get("href"))
        if tag in ("base", "script") and len(values) != len(attrs):
            self.valid = False
        if tag == "script":
            self.scripts += 1
            if LEYCHILE_MAIN_RE.fullmatch(values.get("src", "")):
                self.main_scripts.append(values["src"])
        self.app_roots += tag == "app-root"
        self.loaders += values.get("id") == "_load_"

    def handle_endtag(self, tag):
        if tag not in self.VOID:
            if not self.stack or self.stack.pop() != tag:
                self.valid = False
        if tag in ("head", "script", "style", "noscript") and self.skipped:
            self.skipped -= 1
        if tag == "title" and self.in_title:
            self.in_title -= 1

    def handle_data(self, data):
        if self.in_title:
            self.titles.append(data)
        if not self.skipped:
            self.text.append(data)


def leychile_route(url):
    """Only whole-norma requests; never discard an explicit version or selector."""
    try:
        parsed = urllib.parse.urlsplit(url)
        pairs = urllib.parse.parse_qsl(parsed.query, keep_blank_values=True, strict_parsing=True)
        query = dict(pairs)
        if (parsed.scheme != "https" or parsed.netloc != "www.bcn.cl"
                or parsed.path != "/leychile/navegar" or parsed.fragment
                or len(query) != len(pairs) or set(query) - {"idNorma", "idVersion"}
                or not re.fullmatch(r"[1-9][0-9]*", query.get("idNorma", ""))):
            return None
        version = query.get("idVersion", "")
        if version:
            if date.fromisoformat(version).isoformat() != version:
                return None
        return query["idNorma"], version
    except (ValueError, TypeError):
        return None


def leychile_document_text(url, raw):
    """Validate actual norma/vigencia fields; expose only ordered native t/h content."""
    route = leychile_route(url)
    if not route:
        return ""

    def unique(pairs):
        result = {}
        for key, value in pairs:
            if key in result:
                raise ValueError("duplicate field")
            result[key] = value
        return result

    def invalid(value):
        raise ValueError("nonfinite JSON")

    try:
        document = json.loads(raw.decode("utf-8-sig"), object_pairs_hook=unique,
                              parse_constant=invalid)
        if not isinstance(document, dict) or set(document) & {"error", "codigo", "message"}:
            return ""
        metadata = document["metadatos"]
        if not isinstance(metadata, dict) or metadata.get("id_norma") != route[0]:
            return ""
        vigencia = metadata["vigencia"]
        start, end = vigencia["inicio_vigencia"], vigencia["fin_vigencia"]
        if (not isinstance(start, str) or not isinstance(end, str)
                or date.fromisoformat(start).isoformat() != start):
            return ""
        if end and (date.fromisoformat(end).isoformat() != end or end < start):
            return ""
        selected = metadata["tipo_version"]
        versions = metadata["vigencias"]
        if (not isinstance(versions, list) or selected not in ("0", "1", "2", "7")
                or sum(isinstance(v, dict) and v.get("desde") == start
                       and v.get("hasta") == end and v.get("tipo_version") == selected
                       for v in versions) != 1):
            return ""
        if route[1]:
            if route[1] < start or end and route[1] > end:
                return ""
        elif selected != "2":
            return ""  # Do not silently select a historical or deferred version.
        nodes = document["html"]
        if not isinstance(nodes, list) or not nodes:
            return ""
        pieces, seen = [], set()

        def visit(items, depth=0):
            if depth > 64:
                raise ValueError("excessive depth")
            for item in items:
                if (not isinstance(item, dict) or type(item.get("i")) is not int
                        or item["i"] < 0 or item["i"] in seen
                        or not isinstance(item.get("t"), str)):
                    raise ValueError("invalid native node")
                seen.add(item["i"])
                if len(seen) > 10000:
                    raise ValueError("excessive nodes")
                page = LeyChileHTML()
                page.feed(item["t"])
                page.close()
                if not page.valid or page.stack or page.scripts or page.app_roots:
                    raise ValueError("non-native or incomplete HTML")
                pieces.extend(page.text)
                children = item.get("h", [])
                if not isinstance(children, list):
                    raise ValueError("invalid children")
                visit(children, depth + 1)

        visit(nodes)
        text = " ".join(pieces)
        if (len(text.strip()) < 400 or LEYCHILE_LOADING in text.lower()
                or LEYCHILE_DENIAL_RE.search(text)
                or not re.search(r"\bart[ií]culo\s+(?:[0-9]+|[úu]nico)\b", text, re.I)):
            return ""
        return text
    except (ValueError, TypeError, KeyError, AttributeError, RecursionError):
        return ""


class LeyChileNoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None


def leychile_text(url, raw):
    """Observed public UI flow (5 Dec 2026); no login, challenge or 403 retry branch."""
    route = leychile_route(url)
    page = LeyChileHTML()
    page.feed(raw.decode("utf-8", "replace"))
    page.close()
    visible = " ".join(page.text)
    if (not route or not page.valid or page.stack or page.bases != ["/leychile/"]
            or "".join(page.titles).strip() != "Ley Chile - Biblioteca del Congreso Nacional"
            or len(page.main_scripts) != 1 or page.app_roots != 1 or page.loaders != 1
            or LEYCHILE_LOADING not in visible.lower() or LEYCHILE_DENIAL_RE.search(visible)):
        return ""
    # Actual main.c4b25b054edd3e859958.bundle.js getNorma caller/defaults.
    base = "https://nuevo.leychile.cl/servicios/Navegar/"
    params = [("idNorma", route[0]), ("idVersion", route[1]), ("idLey", ""),
              ("tipoVersion", ""), ("cve", ""), ("agrupa_partes", "1"), ("r", "")]
    headers = {"User-Agent": "Mozilla/5.0 (OpenAccountants figure check)",
               "Accept": "application/json, text/plain, */*",
               "Origin": "https://www.bcn.cl", "Referer": url}
    try:
        # This jar is isolated in RAM. Never import, inspect, log or persist its values.
        opener = urllib.request.build_opener(
            LeyChileNoRedirect(), urllib.request.HTTPCookieProcessor(http.cookiejar.CookieJar()))
        request = urllib.request.Request(base + "sesion-web", method="POST", headers=headers)
        with opener.open(request, timeout=45) as response:
            if response.status != 204 or response.read():
                return ""
        request = urllib.request.Request(base + "get_norma_json?" + urllib.parse.urlencode(params),
                                         headers=headers)
        with opener.open(request, timeout=45) as response:
            if response.status != 200:
                return ""
            raw = response.read()
        return leychile_document_text(url, raw)
    except urllib.error.HTTPError as error:
        error.close()  # Close the response without reading its body or retrying.
        return ""
    except (OSError, ValueError, http.client.HTTPException):
        return ""


def fetch(url):
    """Return page text, or None when the page cannot be read."""
    if url in _cache:
        return _cache[url]
    nbp = NBP_EUR_RE.fullmatch(url)
    fisco = FISCONET_RE.search(url)
    if fisco:
        text = fisconet_text(fisco.group(1))
        _cache[url] = text if len(text) >= 400 else None
        return _cache[url]
    headers = []
    if "boe.es/datosabiertos/" in url:  # the BOE open-data API answers 400 without it
        headers = ["-H", "Accept: application/xml"]
    try:
        r = subprocess.run(["curl", "-s" if RETS_HOST_RE.match(url) or LEYCHILE_NAV_RE.match(url) or nbp else "-sL", "-m", "45", "-A", "Mozilla/5.0 (OpenAccountants figure check)",
                            *headers, "-w", "\n%{http_code}", url], capture_output=True)
    except (OSError, subprocess.SubprocessError):
        _cache[url] = None
        return None
    if r.returncode:
        _cache[url] = None
        return None
    raw, code = r.stdout[:-4], r.stdout[-3:].decode("ascii", "replace")
    if nbp:
        _cache[url] = nbp_rate_text(url, raw) if not r.returncode and code == '200' else None
        return _cache[url]
    # Wettenbank serves its Anubis browser check with HTTP 200 and enough text
    # to pass the length check. Its figures are not evidence from the statute.
    browser_check = (re.search(
        rb"(?is)<title\b[^>]*>\s*Even geduld\s*-\s*Wettenbank\s*</title>", raw)
        and b"anubis" in raw.lower())
    radware_check = (re.search(rb"(?is)<title\b[^>]*>\s*Radware Page\s*</title>", raw)
                     and b"verifying your browser before proceeding" in raw.lower())
    rets_shell = RETS_HOST_RE.match(url) and (
        RETS_LTA_RE.fullmatch(url) or RETS_JS_MESSAGE.encode() in raw.lower()
        or re.search(rb"(?is)<title\b[^>]*>\s*Retsinformation\s*</title>", raw))
    if LEYCHILE_NAV_RE.match(url):
        text = leychile_text(url, raw) if code == "200" and not (browser_check or radware_check) else ""
    elif rets_shell:
        text = (retsinformation_text(url, raw)
                if not r.returncode and code.startswith("2") and not (browser_check or radware_check) else "")
    else:
        text = read_bytes(raw) if code.startswith("2") and not (browser_check or radware_check) else ""
    _cache[url] = text if len(text) >= 400 else None
    return _cache[url]


# In ETA statutes both the coefficient and scale can be written in words.
# Accept a whole threshold after a statutory comparison, never a suffix of a
# compound amount. The dual construct forms already include the multiplier.
_EGP_COUNTS = {
    "ثلاثة": 3, "أربعة": 4, "خمسة": 5, "ستة": 6, "سبعة": 7, "ثمانية": 8, "تسعة": 9, "عشرة": 10,
    "عشرين": 20, "ثلاثين": 30, "أربعين": 40, "خمسين": 50, "ستين": 60,
    "سبعين": 70, "ثمانين": 80, "تسعين": 90, "مائة": 100, "خمسمائة": 500,
}
_EGP_SCALE = {"ألف": 1000, "آلاف": 1000, "مليون": 1000000, "ملايين": 1000000}
_EGP_THRESHOLD = re.compile(
    r"\b(?:عن|على|تجاوز|يجاوز|السنوي|السنوى)\s+"
    r"(?:(?P<dual>مليوني|مليونى|ألفي|ألفى)|(?P<count>\w+)\s+(?P<scale>ملايين|مليون|آلاف|ألف))"
    r"\s+جنيه(?=\s*(?:$|\.(?=\s|$)(?!\s*(?:[\d%٪]|و|إسترليني|قرش|قروش))|(?:ويقل|ولا|وال|عن|كل|التى|التي|فضلا)\b))")


def eta_pounds(text):
    """Read only complete whole-pound thresholds from Egyptian tax authority text."""
    text = ''.join(c for c in unicodedata.normalize("NFKC", text)
                   if unicodedata.category(c) not in ("Cf", "Mn") and c != "ـ")
    amounts = set()
    for m in _EGP_THRESHOLD.finditer(text):
        if m["dual"]:
            amounts.add(2000 if m["dual"].startswith("ألف") else 2000000)
            continue
        count = _EGP_COUNTS.get(m["count"])
        if count and (count <= 10) == (m["scale"] in ("ملايين", "آلاف")):
            amounts.add(count * _EGP_SCALE[m["scale"]])
    return amounts


def check_text(text, fetcher=fetch):
    """Return (rows_checked, misses, unreadable). misses: (figure, urls, row)."""
    misses, unreadable, n = [], [], 0
    eta = {}
    for row, urls in table_rows(text):
        figs = figures(row)
        if not figs:
            continue
        n += 1
        pages = [fetcher(u) for u in urls]
        readable = [p for p in pages if p]
        if not readable:
            unreadable.append((urls, row))
            continue
        evidence = [page_values(p) for p in readable]
        vals = PageValues(set().union(*evidence),
                          ratio_values=set().union(*(p.ratio_values for p in evidence)),
                          fraction_percents=set().union(*(p.fraction_percents for p in evidence)),
                          fx_rates=set().union(*(p.fx_rates for p in evidence)),
                          money_values=set().union(*(p.money_values for p in evidence)))
        derived = bool(re.search(r"(?i)\b(derived|computed)\b|in words on the page", row))
        for f in figs:
            if (_value(f) == 0 and not isinstance(f, NBPFXFigure)) or derived:
                continue
            if isinstance(f, EGPFigure):
                for url, page in zip(urls, pages):
                    if page and url.startswith("https://eta.gov.eg/") and url not in eta:
                        eta[url] = eta_pounds(page)
                if any(_value(f) in eta.get(url, ()) for url in urls):
                    continue
            if not found(f, vals):
                if len(readable) < len(pages):
                    unreadable.append((urls, row))
                    break  # The figure may be on a linked page we could not read.
                misses.append((f, urls, row))
    return n, misses, unreadable


def changed_files():
    base = os.environ.get("BASE_REF", "main")
    diff = subprocess.run(
        ["git", "diff", "--name-only", "-z", "--diff-filter=AM", f"origin/{base}...HEAD", "--", "skills/"],
        capture_output=True, text=True,
    )
    if diff.returncode:
        raise SystemExit(f"Cannot determine changed Guides (git diff exited {diff.returncode}). {diff.stderr.strip()}")
    return [f for f in diff.stdout.split("\0") if f.endswith(".md") and not f.endswith("README.md")]


def main(argv):
    files = changed_files() if "--changed-only" in argv else [a for a in argv if not a.startswith("--")]
    lines, total_miss, total_unreadable = ["## Row-by-row figure check", ""], 0, 0
    for f in files:
        text = open(f, encoding="utf-8", errors="replace").read()
        if re.search(r"(?m)^reviewed_by:", text.split("\n---", 1)[0]):
            continue
        n, misses, unreadable = check_text(text)
        total_miss += len(misses)
        total_unreadable += len(unreadable)
        lines.append(f"**{f}**: {n} rows checked, {len(misses)} figure(s) not found on the linked page, "
                     f"{len(unreadable)} row(s) whose page could not be read")
        for fig, urls, row in misses:
            lines.append(f"- MISS `{fig}` not on {' '.join(urls)} | row: {row[:160]}")
        for urls, row in unreadable:
            lines.append(f"- UNREADABLE {' '.join(urls)} | row: {row[:120]}")
        lines.append("")
    if not files:
        lines.append("No changed skill files.")
    lines.append(f"Total misses: {total_miss}. A miss is a figure that is not on the page its row links to: "
                 "fix the figure or the link, or write the figure the way the page writes it.")
    lines.append(f"Total unreadable rows: {total_unreadable}. Unreadable evidence must be resolved before publication.")
    report = "\n".join(lines)
    print(report)
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a") as fh:
            fh.write(report + "\n")
    return 1 if total_miss or total_unreadable else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
