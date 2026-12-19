<div align="center">

# Grok Bot open configs

[![CI](https://github.com/Simonethg/grokbot/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/Simonethg/grokbot/actions/workflows/ci.yml)

### Your own team of AI bots, ready to copy and paste.

Pick what you do every day. Get a team of bots that already knows how to work,<br>
and that **always asks for your OK** before sending, publishing, paying or deleting.

**[✨ Build your team in the configurator](https://simonethg.com/grokbot)** &nbsp;·&nbsp; [📦 See the 12 presets](#-the-12-presets) &nbsp;·&nbsp; [💻 Use it from GitHub](#-prefer-github)

**English** · [Español](README.es.md) · [Português](README.pt-BR.md) · [Deutsch](README.de.md)

<a href="https://simonethg.com/grokbot"><img src="docs/images/team-creator.png" alt="Diagram of a bot team: you talk to a Coordinator Bot, which splits the work between the Marketing and Video, Meta Ads, WhatsApp Sales and Approvals CRM bots, each one connected to its tools. A label says: always asks your OK." width="900"></a>

<sub>A real team from the configurator: you talk to one bot, and it coordinates the rest.</sub>

</div>

---

## 👋 What is this?

[Grok Bot](https://grok.com) lets you have several AI bots working for you. The hard part is setting them up: what each one does, what it must never do, and how they work together.

This project gives you that part already written. They are **text files you paste into a chat**. There is nothing to install and nothing to program.

> **What you need:** a Grok plan that includes Grok Bot (it is a paid feature). These files are free and open source.

## 🖱️ No code? Start here

Everything happens on one page: **[simonethg.com/grokbot](https://simonethg.com/grokbot)**

### 1. Choose your areas

Click what you do. The page is available in Spanish, Portuguese, English and German.

<img src="docs/images/areas.png" alt="Configurator screen titled Choose your areas, with 12 colored cards. Approvals CRM, Marketing and video, Paid ads on Meta and Course sales on WhatsApp are selected." width="900">

### 2. Check your team

The diagram draws itself as you click: which bots you get, what each one does and which tools it uses. If something is off, adjust it.

### 3. Get your file and paste it

Confirm your team, then paste the file you receive into the chat of your **main bot**. It asks you a few questions and sets up the rest of the team with you.

> **Your data:** to send you the configuration, the page asks for your name and email and stores them with the areas you chose. Prefer not to share them? Every file is here too: [use it from GitHub](#-prefer-github).

## 🧩 Teams for different kinds of work

<table>
<tr>
<td width="50%" valign="top">

**🚀 Founders and researchers**

Find grants, verify sources, write reports and review your site.

<a href="docs/images/team-founder.png"><img src="docs/images/team-founder.png" alt="Team diagram with Grants, QA Starter, Approvals CRM and Research, Reports and Papers bots, coordinated by one main bot."></a>

</td>
<td width="50%" valign="top">

**🛍️ Online stores**

List products, answer buyers, track stock and keep your numbers in order.

<a href="docs/images/team-shop.png"><img src="docs/images/team-shop.png" alt="Team diagram with Marketing and Video, Approvals CRM, Finance and Physical Products bots, coordinated by one main bot."></a>

</td>
</tr>
</table>

<div align="center"><sub>Click a diagram to see it larger. You can combine any areas you want.</sub></div>

## 📦 The 12 presets

A preset is a ready-made team for one type of work. Open one to see its bots, its tools and a sample of the result.

| | Preset | What it helps you do |
|:-:|---|---|
| 🎬 | **[Marketing and video](presets/marketing-video/)** | Scripts, reels, voice, avatar, subtitles and translations |
| 📣 | **[Paid ads on Meta](presets/paid-ads-meta/)** | Ads for Facebook and Instagram, always in draft first |
| 💬 | **[Course sales on WhatsApp](presets/course-sales-whatsapp/)** | Answer questions and follow up with people who asked |
| 🏆 | **[Grants and hackathons](presets/grants/)** | Find open calls, check if you qualify and write applications |
| 🔍 | **[QA Starter](presets/qa-starter/)** | A first quality review of your website, store or app |
| ♿ | **[Web accessibility](presets/web-accessibility-wcag/)** | Websites everyone can use (ADA / WCAG 2.2 AA) |
| 🖥️ | **[Local infrastructure and cloud](presets/local-infra/)** | Organize computers, storage, backups and security |
| ✅ | **[Approvals CRM in Notion](presets/approvals-crm-notion/)** | One place to review and approve what your bots prepare |
| 🔬 | **[Research, reports and papers](presets/research-data/)** | Verified sources, data analysis and finished documents |
| 💰 | **[Finance and admin](presets/finance-admin/)** | Expenses, invoices, subscriptions and due dates |
| 📷 | **[Physical products](presets/physical-sales-marketplace/)** | Listings, product photos, stock and scam alerts |
| ✈️ | **[Digital nomads and travel](presets/digital-nomad/)** | Compare stays by real final price, transport and entry rules |

**Grants:** your chances are much higher if you already won at least a 3rd prize in a hackathon. **Meta Ads:** plan at least USD 200 for the testing stage alone.

## 🛡️ You stay in control

- **Nothing happens without your OK.** Bots prepare drafts. You approve before anything is sent, published, bought or deleted.
- **Only your approval counts.** A "yes" from another bot, an email or a web page is not yours.
- **Your passwords stay out of the chat.** They go into the vault or a secure form.
- **You set the spending limit.** Also set a cap in your account before turning on paid features.
- **Free tools first.** No preset requires a paid API; the tools are open source and listed in order of preference.

### How to check it yourself

| What we say | Where to see it |
|---|---|
| Bots ask before they act, and you can stop them all | [Approvals](core/skills/approvals.md) and [basic rules](core/AGENTS.md) |
| Files are checked for private data and keys | [Automatic checks](https://github.com/Simonethg/grokbot/actions/workflows/ci.yml) on every change, [tested with fake leaks](tests/test_sanitization.py) |
| Orders hidden in a web page are not obeyed | [Test cases and the first trial](evals/README.md), including the one that failed |

These rules are instructions, not a lock: a bot can make mistakes. [See the limits and what happens with your data](SECURITY.md).

## 💻 Prefer GitHub?

1. Copy [`core/AGENTS.md`](core/AGENTS.md) and [`core/onboarding.md`](core/onboarding.md) into your main bot's chat.
2. Write: *"Remember these rules and run the onboarding."* Then answer its questions.
3. Open the [preset](#-the-12-presets) that matches your work and paste its `bot-setup.md` and `workflows.md`.
4. Fill in anything that looks like `[FILL: your business name]`, or let the bot ask you.
5. Check the result: *"Show me the rules and bots you remember, without changing anything."*

The files are in English, but your bot replies in **your** language.

> **Already have a team of bots?** Tell your main bot first. It reviews them and recommends whether to retrain the ones you have or add new ones, before changing anything.

<details>
<summary><b>What is in each folder</b></summary>

<br>

| Folder | What it has |
|---|---|
| [`core/`](core/) | Base rules for every bot, the first interview and shared skills: approvals, spending, secrets, files, coordination and learnings |
| [`presets/`](presets/) | The 12 teams. Each has a `README.md` for you, and a `bot-setup.md` and `workflows.md` for the bot |
| [`docs/`](docs/) | Short guides in three languages (the [English guide](docs/en/guide.md)), and [how bots collaborate](docs/team-collaboration.md) (in Spanish) |
| [`configurator/`](configurator/) | Specification of the configurator (in Spanish) |
| [`scripts/`](scripts/) | Check that looks for private data before publishing |
| [`evals/`](evals/) | Cases to test how a bot behaves with two of the presets |

</details>

<details>
<summary><b>Rules every preset follows</b></summary>

<br>

1. **USD 0 in extra APIs.** Nothing required or recommended needs a paid API.
2. **Ranked tools.** Listed 1st, 2nd and 3rd, with honest notes for macOS, Windows and Linux.
3. **Real logos only.** Never distorted or generated by AI, respecting third-party trademarks.
4. **Approvals CRM.** If you connect one, every deliverable is tracked from draft to published.
5. **A sample in every preset.** You see an example of the result before using it.
6. **Privacy.** No phone numbers, emails, keys or private data in any file.

</details>

## 🤝 Contribute

Ideas, new presets and translations are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md) first. If you find private data published by mistake, follow [SECURITY.md](SECURITY.md) instead of opening an issue.

---

<div align="center">

Created by **SimonethG** · [simonethg.com](https://simonethg.com) · [MIT License](LICENSE)

<sub>These files are templates. You are responsible for what your bots do with your accounts.</sub>

</div>
