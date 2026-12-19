---
description: Prepare a US Schedule C and self-employment tax from a sole proprietor's own documents (tax year 2026, federal only). Leaves a one-page summary for the owner and a working paper for an accountant to review. Does not file. Needs a free OpenAccountants sign-in.
argument-hint: <tax year, for example "2026", or "1 January to 30 November 2026">
---
Hand this job to the `tax-agent` agent of this plugin (`openaccountants:tax-agent`): prepare the US Schedule C and self-employment tax from the documents in the current folder, or from the place the user names.

1. Before the first run, tell the user in one line: the job needs a free OpenAccountants sign-in, and OpenAccountants records who ran which job, the period, and counts of documents and open items. No names from the documents, no figures and no documents are recorded.
2. If the user gave no tax year below, ask for it before you start the agent.
3. Give the agent the user's words unchanged, the folder path, where the documents are kept if not in this folder, and anything the user has told you about the business (the owner's name, what the business does, the accounting method it has used, whether the owner also had wages or another business in the year).
4. When the agent returns, show the user its summary as it stands: where the schedule stands, the questions for them, the documents to find, and where the files are. Do not add figures of your own.
5. If the agent says sign-in is needed, show its sign-in steps as they are and stop.
6. If the agent stopped on a question, or the user answers a question or adds a document, send that to the same agent so it updates the files.
7. Nothing is filed, and no message or document is sent. Only if the user asks for a licensed accountant to review or file it, follow the agent's hand-over step.

User request: $ARGUMENTS
