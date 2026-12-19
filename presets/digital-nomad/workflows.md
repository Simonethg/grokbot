# Workflows · Digital nomad and travel assistant

## 1. Plan a trip

1. I give destination, dates, budget, spending cap per booking and work needs.
2. Main bot creates the trip in the CRM as Draft, if a CRM is connected, and splits the work.

## 2. Compare stays

1. Stays searches options read-only.
2. It calculates the real final price: nightly price × nights + cleaning + fees + taxes.
3. It compares location, Wi-Fi, workspace and reviews.
4. It shows the comparison table. Status in the CRM: In review.
5. If I want to contact a host, it drafts the message and I send it myself, or approve sending it.

## 3. Compare transport and build the itinerary

1. Transport and itinerary compares flights and buses with layovers, baggage and schedules.
2. It builds the day-by-day itinerary in Markdown and reminders in `.ics`.
3. I approve.

## 4. Entry requirements

1. Documents and entry checks visas, vaccines, passport and transit rules on official sources.
2. It records the source and the date of each check.
3. It prepares the checklist and check-in reminders.

## 5. Booking

1. The bot shows the option, the real final price and the spending cap.
2. I book and pay myself, or approve the booking explicitly.
3. Status in the CRM: Approved, then Delivered.

## 6. Documents

- Passport copies, bookings and insurance are stored encrypted locally with `age` or OpenSSL, or in the vault. Never in git or text files.

## Optional routines

- Before each trip: check-in and flight reminders.
- Every week during a long stay: budget summary, only with verified data.

## Example requests

- "Compare these rentals in [FILL: city] for [FILL: dates] by real final price."
- "Check the entry requirements for [FILL: country] on official sources."
- "Build a 5-day itinerary for [FILL: city], in draft."
- "Draft a message to this host asking about Wi-Fi speed, without sending it."
