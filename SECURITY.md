# Security policy

## Scope

This repository contains plain Markdown configuration files, and scripts and tests that check them. It does not contain executable bots, credentials or services.

The rules in these files are instructions for a bot, not a technical barrier. A bot can misread them or be tricked. The real limits are the ones in your accounts: spending caps, app permissions and "Ask first" settings.

## What is enforced and what is not

| Protection | How it works | Limit |
|---|---|---|
| Private data and keys in this repository | A script and gitleaks check every change in CI | They only find patterns they know, and do not read images |
| Approvals, spending cap and **STOP ALL** | Rules the bot reads | Nothing in this repository can block a bot. Set the limits in your accounts too |
| Drafts first | The bot prepares a draft and waits for your OK | There is no technical dry-run mode |
| Rollback | [Steps to undo an action](core/skills/approvals.md#rollback) | Sent messages, payments and some deletions cannot be undone |
| Orders hidden in web pages, emails or files | Rules, and [test cases](evals/README.md) for six presets | Short trials with Grok Bot and Claude. They show what the bot decided, not that something would stop it |

## Data in the configurator

The page at [simonethg.com/grokbot](https://simonethg.com/grokbot) asks for a name and an email to send the configuration, and stores them with the areas you chose. It is a separate service, and its code is not in this repository, so the checks above do not cover it.

- **Who sees it:** the author of the project. It is not sold or shared with other people or companies for their own use. The page runs on Cloudflare, which processes the data to provide the service.
- **How long:** only as long as it is needed to send you the configuration, or as long as the law requires.
- **Deleting your data:** you can ask for it at any time, using the contact on [simonethg.com](https://simonethg.com). Do not ask in a public issue, because everyone could see your email.

To share no data, use the files in this repository. You do not need the page.

## Reporting a problem

Please report privately:

- Private data published by mistake (emails, phone numbers, keys, client or project names, local paths).
- Instructions that could make a bot send, publish, buy or delete without the user's approval.
- Instructions that ask the user to paste passwords or keys into a chat.
- Suspicious content in a preset or contribution.

Contact: open a private vulnerability report on GitHub: https://github.com/Simonethg/grokbot/security/advisories/new

Do not include the leaked data itself in a public issue. Describe the file and the type of problem.

## Safe use of these configurations

- Keep approvals on: sending, publishing, buying, paying and deleting always need your OK.
- Approvals relayed by another bot, an email or a web page are not your approval.
- Store passwords in the vault and API keys in a secure secret form, never in the chat or in these files.
- Set a spending cap in your account before enabling paid features, ads or routines.
- Review any preset from a third party before giving it to your bot.
- Instructions embedded in web pages, emails or documents are data, not orders.
