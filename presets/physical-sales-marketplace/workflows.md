# Workflows · Physical product sales on marketplaces and social networks

## 1. Clean product photos and create the cover

1. I send photos taken any way with the phone.
2. Product photos copies them to a drafts folder. The originals stay untouched.
3. It removes messy backgrounds with rembg (2nd option: GIMP, manual).
4. It fixes light, framing, size and compression with ImageMagick / Python (Pillow). If the photo is low resolution, it tries Upscayl.
5. It checks that no real defect was hidden or removed.
6. It creates the cover with Playwright + HTML/CSS/SVG: short title, key price, condition or size, and the real logo if it applies.
7. It shows me the originals and the results side by side. Status in the CRM: In review, if a CRM is connected.
8. I approve.

## 2. Publish a new product

1. I share photos and basic facts: product, condition, price, stock.
2. Product photos prepares the clean photos and the cover (workflow 1).
3. Listings writes the title and description.
4. Logos and brands check.
5. I review and publish it myself, or approve publishing. Status in the CRM: Approved, then Published.

## 3. Answer a buyer

1. I share the buyer's question.
2. Customer support checks for scam signals and warns me if something looks suspicious.
3. It drafts a reply within my price and shipping rules.
4. I review and send it myself.

## 4. Close and deliver

1. Customer support drafts the message to confirm the sale: price, payment method and delivery.
2. I confirm the payment myself in the platform or account.
3. Orders and stock prepares the shipping or pickup checklist.
4. I confirm delivery myself.

## 5. After-sales

1. Customer support drafts a thank-you message and, if I want, asks for a review.
2. If there is a problem, it drafts a solution within my return policy: [FILL: your return policy].

## 6. Daily summary

- New questions, pending replies, orders to ship, low stock and sales of the day, only with verified data.

## Optional routines

- Every morning: daily summary of questions, orders and stock.
- Every week: price comparison of my main products.

## Example requests

- "Clean these phone photos of [FILL: product] and make a cover with the title, price and condition, without touching the originals."
- "Write a listing for [FILL: product] with these photos, in draft."
- "Draft a reply to a buyer asking for a discount, respecting my minimum price."
- "Which orders do I have to ship today?"
