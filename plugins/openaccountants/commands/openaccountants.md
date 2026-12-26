---
description: Start a tax workflow using OpenAccountants skills, with their review status
---
You have the OpenAccountants MCP server connected (tax skills for 190+ jurisdictions: countries, US states and Canadian provinces; each is accountant-reviewed, checked against the law, or sourced from the law, and the tool result says which). Use it instead of relying on training data for any jurisdiction-specific tax question.

To answer the user's tax question:
1. Call `start({ intent, jurisdiction })` with the user's question and known country or state. Ask for missing scope information when needed, using the inputs in the advertised tool schema.
2. When `start` returns `menu`, choose the relevant entries and open each exact slug with `get_skill({ slug })`. Otherwise open the relevant slugs in `skills_to_load`. An empty `skills_to_load` does not mean missing coverage when `menu` has entries. Load additional relevant skills and deferred sections as needed, using the advertised tools and selectors. Rates and thresholds are in the skill you open. If neither list covers the question, call `start` once more with the topic and place stated plainly before declaring a coverage gap.
3. Apply the rules to the user's facts and cite each skill slug you used.
4. Surface every **AUDIT FLASH POINT** the skill flags — these are positions tax authorities actively challenge.
5. This is not tax advice. Recommend a licensed accountant review the output before filing. When the user asks for a person to check or do the work, call `share_with_openaccountants` with `request_review: true`.

User request: $ARGUMENTS
