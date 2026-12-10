---
name: social-contributions-workflow-base
description: >
  Routing contract for social-contribution skills that declare this shared
  dependency. Load the universal workflow and the applicable country content
  before preparing contribution working papers. This method supplies no rates,
  contribution ceilings, payment dates, forms or national coverage rules. It
  separates employee, employer and self-employed routes and keeps payroll
  preparation distinct from a self-employed contribution calculation. Use when
  a country skill asks for social-contributions-workflow-base, including
  pension, health-insurance or social-security computations. Missing country
  rules, unresolved coverage and period mismatches stop the affected work.
  A qualified professional reviews the result before filing or payment.
version: 0.2
jurisdiction: GLOBAL
category: foundation
type: router
domain: payroll
tax_year: 2026
last_updated: 2026-12-05
tier: 2
depends_on:
  - workflow-base
---

# Social contributions workflow routing v0.2

> **General reference only.** This method routes work to other skills. It supplies no national social-security rules and does not replace professional review of a contribution calculation.

## The method, step by step

1. Read the existing client record and known job/country facts, then load `workflow-base` and the country contribution skill that requested this method. Read their scope, required inputs, refusal rules, sources and period labels. A required dependency that is held, missing, ambiguous or out of period cannot supply a usable rule; record the gap and stop the affected conclusion.
2. Establish the country and relevant subnational system, the contribution period, the person's work and residence locations, and their employee, employer or self-employed role. Separate established facts from unresolved questions, and ask only for missing or contradictory facts after checking the record. Do not infer statutory coverage solely from nationality, a bank account or the location of a customer.
3. For employer payroll, load `payroll-workflow-base` and the applicable country payroll content. For a self-employed calculation, use the country self-employed contribution rules; do not substitute payroll rates or caps. Keep employee deductions, employer cost and self-employed liabilities separate.
4. Take each scheme's coverage, contribution base, rate, floor, ceiling, relief, rounding and timing from the applicable country skill and its official sources for the requested period. This router sets no common values or order of deductions. A general conservative default must never override the country rules or fill a required missing fact; stop and resolve the gap instead.
5. Follow the country skill's computation and reconcile contributions already paid, deductions and any income-tax interaction. Use another country or cross-border content skill where the work requires it; a domestic method alone does not settle competing systems.
6. Hand off a working paper and reviewer brief under `workflow-base`, naming the exact skills and versions, scheme and role for each line, source inputs, calculations, amounts already paid, unresolved coverage or relief questions and actual review status. Loading a method does not establish review or approval of this calculation.

For authoring or reviewing a companion skill, `docs/skill-template.md` is the controlling repository standard. It requires the fixed core and the examples appropriate to the declared shape. This routing-only `router` carries no rates, deadlines or worked cases and needs no dummy calculation; a country computation has its own shape requirements. Loading any method version does not establish that a dependent country's law is current for the requested period.

## When to refuse or refer

- Required country content is held, missing, ambiguous or out of period: stop the affected conclusion and identify the content or evidence gap. Do not compute from remembered national rates.
- The relevant scheme, worker status, period or contribution base is unknown: obtain the missing facts before presenting a liability.
- Cross-border coverage, a special employment status, an exemption or a conflict between sources is unresolved: record it for a qualified professional; do not select a system or exemption without authority.
- Without review by a qualified professional in the relevant jurisdiction, do not label a calculation as approved for filing or payment.

## Sources

These repository contracts support the routing, evidence and authoring instructions only. Country content supplies the official scheme rules. The table records the exact current contract versions and relevant sections read; it does not certify those methods' national examples or a completed contribution calculation.

| Repository contract | URL | Read on |
|---|---|---|
| Universal workflow v0.2: scope, evidence states, dependency/record/question/output/review controls | https://github.com/openaccountants/openaccountants/blob/60f6c13313320692f17dddbfbdfa45400fc86e2d/skills/global/methods/workflow-base.md | 2026-12-05 |
| Controlling authoring standard: fixed core and declared-shape example requirements | https://github.com/openaccountants/openaccountants/blob/60f6c13313320692f17dddbfbdfa45400fc86e2d/docs/skill-template.md | 2026-12-05 |
| Payroll workflow v1.1: scope, country-evidence requirement and separate employee/employer workstreams | https://github.com/openaccountants/openaccountants/blob/60f6c13313320692f17dddbfbdfa45400fc86e2d/skills/global/methods/payroll-workflow-base.md | 2026-12-05 |

Earlier citation pins, retained as repository history rather than current operative reads: [universal workflow v0.1](https://github.com/openaccountants/openaccountants/blob/a92b2c4365f48772530d14b7709f5184f538c3bb/skills/global/methods/workflow-base.md), [authoring standard](https://github.com/openaccountants/openaccountants/blob/8cdabe2dd4bb575fb6817464ebd971a2b5903f5b/docs/skill-template.md) and [payroll workflow v1.0](https://github.com/openaccountants/openaccountants/blob/a92b2c4365f48772530d14b7709f5184f538c3bb/skills/global/methods/payroll-workflow-base.md).

Not yet confirmed: no country-specific legal rules are asserted by this router.
