# Customer-notice evidence — 22 December 2026 (AEDT)

**Collection:** two privately supplied screenshots and accompanying recipient account, inspected 22 December. Sanitised research summaries only; raw images, recipient identity, inbox metadata and private links are not published. The recorded hashes identify the supplied image bytes, not authentic original emails. Full headers, sender authentication, recipient scope and public publication dates cannot be established from screenshots.

## EV-20261222-01 — Popcultcha

- Source type: screenshot of apparent originating customer notice; original email not independently authenticated. SHA-256: `d2716de91d61c5d9c9206c96a6737b83062382db3f0d45a890320c23f576cef6`.
- Notice describes Yotpo providing reviews and Collector Club rewards. Yotpo informed the retailer of a claim on 11 December and later acknowledged unauthorised access and downloading including customer records.
- Stated fields: names, email addresses, phone numbers. Notice excludes login credentials, payment and order information, and says the retailer website and checkout were unaffected.
- Assessment: customer-notice-supported exposure via Yotpo. No independent authentication, public disclosure date or affected count established. Upgrade from verification queue; not a separate root attack.

## EV-20261222-02 — Beserk

- Source type: screenshot of apparent originating customer notice, independently corroborated in substance by [public notice dated 17 December](https://www.beserk.com.au/blogs/news/beserk-cybersecurity-incident). SHA-256: `7d9559abff33de7e21e3955f55701bc3ed9c26da1f002d176d8b3be9868318f6`.
- Screenshot describes breach of a customer-data server late 16 December and theft of names and emails; a fraudulent delivery/address-update email sought payment. Public notice confirms leaked details and scam communications, excludes banking/payment data, and says technical investigation continues.
- Recipient reports not receiving the scam email; do not infer all affected customers did. Reference to Shopify is remediation, not evidence of supplier compromise. No basis for provisional Yotpo attribution. Initial access and affected count unknown.
- Assessment: confirmed exposure based on public notice; screenshot provides additional scope. Separate direct incident, not a Yotpo downstream record.

## EV-20261222-03 — Additional recipient observations

- PetPost: recipient believes Yotpo association; no notice supplied. Retain as unverified. Kmart: already confirmed, with [ABC customer-notice reporting](https://www.abc.net.au/news/2026-12-19/kmart-yotpo-data-breach/107519640); do not count twice.

## Handling and confidence

The screenshots are non-public evidence and are not attached to this repository. The sanitised summary provides the review trail; source catalogue records it as a primary-notice derivative, not an independently authenticated original. Do not infer a broader breach population, date of disclosure or initial access from the screenshots. The public repository contains no recipient-identifying information.
