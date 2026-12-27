# OpenAccountants for Claude Code

Tax skills your AI follows, the OpenAccountants connector, and a tax agent that prepares a return from your own documents for an accountant to review. The agent does not file anything.

## Install

In a terminal:

```
claude plugin marketplace add openaccountants/openaccountants --sparse .claude-plugin plugins
claude plugin install openaccountants@openaccountants
```

Keep the `--sparse .claude-plugin plugins` part. Without it the first line copies the whole OpenAccountants repository, over 2 GB, where about 20 MB is needed.

To update later:

```
claude plugin marketplace update openaccountants
claude plugin update openaccountants@openaccountants
```

## Sign in

The agent's jobs need a free OpenAccountants account. In Claude Code, type `/mcp`, choose `plugin:openaccountants:openaccountants` and sign in from its menu. No account yet: https://www.openaccountants.com/signup

Plain questions through the connector work without signing in. A job does not.

## Jobs

Open Claude Code in the folder that holds the period's documents (invoices, receipts, sales reports, the bank statement), or name the place they are kept, then type one of these:

| Command | Job |
| --- | --- |
| `/openaccountants:malta-vat-return Q3 2026` | Malta VAT return of an Article 10 business |
| `/openaccountants:uk-vat-return 1 August to 31 October 2026` | UK VAT return of a business in Great Britain |
| `/openaccountants:us-schedule-c 2026` | US Schedule C and self-employment tax of a sole proprietor, federal only |

Each job leaves a folder called `openaccountants/` next to your documents with a one-page summary for the business, a working paper for an accountant, a message ready to send for each missing document, and the register of every document it read. Every figure is a draft until a licensed accountant has reviewed it.

## What OpenAccountants records

When a job runs, OpenAccountants records who ran it (your account), which job, the period, and counts: documents registered, rows settled and open, documents missing, and how the run ended. It does not record names from your documents, figures or the documents themselves. Category amounts go to the OpenAccountants calculator where a job uses one. Privacy policy: https://www.openaccountants.com/privacy
