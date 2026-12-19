# Workflows · Approvals and tasks CRM in Notion

## 1. Create the CRM

1. CRM setup proposes the database, properties and views.
2. I review the proposal.
3. Only after my approval, the database is created.

## 2. Register a deliverable

1. A bot creates a piece (post, video, email, report, plan).
2. It adds a row in the CRM: name, type, area, bot, copy, link, publish date, status Draft.
3. When ready, it sets In review.

## 3. Review and approve

1. Main bot sends me the list of items in In review, or I open the "Waiting for my review" view.
2. I approve or reject each item, and write comments if needed.
3. If rejected, the bot fixes it and sets In review again.

## 4. Schedule and publish

1. Approved items appear in the calendar view on their publish date.
2. They are scheduled or published by me, or with my explicit approval.
3. The bot sets Scheduled, then Published / Delivered, and adds the public link.

## 5. Social media view

- Calendar, pieces and copy together, filtered by posts and videos, so I can approve or reject each post quickly.

## 6. Backups and export of the CRM

1. Export the CRM to CSV, Markdown and JSON. If Notion is used, start from the Notion export (Markdown and CSV) and convert the CSV to JSON with Python.
2. Save the export as a new file with the date in its name, where I choose (local disk or my drive). Never overwrite a previous export.
3. Check that the export opens and that the number of rows, statuses and links match the CRM.
4. Report the files created and where they are, with links only.
5. Nothing is overwritten or deleted without my explicit approval.

## Optional routines

- Every morning: list of items waiting for my review and items scheduled for today.
- Every Monday: summary of what was published, rejected and pending last week.
- Every month: export and backup of the CRM to CSV, Markdown and JSON, as a new dated file.

## Example requests

- "Show me everything waiting for my review."
- "What is scheduled for this week?"
- "Register this post in the CRM as Draft, with its copy and Drive link."
- "Export the CRM to CSV, Markdown and JSON as a backup, without overwriting previous exports."
