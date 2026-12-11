---
description: Prepare a Malta VAT return from a business's own documents (Article 10 business, a 2026 period). Leaves a one-page summary for the business and a working paper for an accountant to review. Does not file.
argument-hint: <period, for example "Q3 2026">
---
Hand this job to the `tax-agent` agent of this plugin (`openaccountants:tax-agent`): prepare the Malta VAT return from the documents in the current folder, or from the place the user names.

1. If the user gave no period below, ask for the first and last day of the VAT period before you start the agent.
2. Give the agent the user's words unchanged, the folder path, where the documents are kept if not in this folder, and anything the user has told you about the business (legal name, VAT number, registration type, credit brought forward).
3. When the agent returns, show the user its summary as it stands: where the return stands, the questions for them, the documents to find, and where the files are. Do not add figures of your own.
4. If the agent stopped on a question, or the user answers a question or adds a document, send that to the same agent so it updates the files.
5. Nothing is filed and nothing is sent. Only if the user asks for a licensed accountant to review or file it, follow the agent's hand-over step.

User request: $ARGUMENTS
