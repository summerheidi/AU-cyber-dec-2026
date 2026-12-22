# Methodology and data dictionary

## Scope and evidence

Independent December 2026 Australian cyber incident OSINT; include public disclosures or material developments, third-party exposure and explicitly labelled defensive operational effects. Exclude mere tracker edits to earlier incidents. An organisation may be named in a historical transcript or a verification queue without establishing compromise. The 17 December snapshot is historical and is not retrospectively edited when verification changes. Reconstructing it on 22 December does not mean it was committed on 17 December.

Source hierarchy: organisation/customer notices and official filings; government/regulatory statements; attributable reporting of direct notifications; secondary reporting; unverified claims and historical caption-only entries. Read notice text rather than tracker labels. Distinguish first located disclosure, detection, later update and first logging. A blank or `undated` disclosure date means not established; never substitute a crawl date. A source catalogue `verified_date` denotes retrieval or inspection during review (including indexed excerpts, where full retrieval was unavailable), not independent forensic confirmation. Blank dates identify earlier references not rechecked. Source-tier attribution describes the evidence used, not truth of all source claims. Archive URLs remain blank unless actually acquired. Avoid private inbox links, customer identities, leaked data and source excerpts containing personal information.

## Controlled status values

| Value | Meaning |
|---|---|
| `confirmed_data_exposure` | Confirmed exposure; information confirmed accessed or exposed; copying or misuse require separate evidence |
| `confirmed_incident_data_unconfirmed` | Confirmed incident; data scope unresolved; confirmed incident; do not infer data access |
| `confirmed_incident_no_data_exposed` | Confirmed incident; stated customer data unaffected; organisation explicitly denies exposure within stated scope |
| `unverified_report` | Unverified report; not a confirmed victim |
| `unverified_criminal_claim` | Unverified criminal allegation; allegation only; never include in confirmed counts |
| `precautionary_shutdown` | Precautionary / disruption; disruption/precaution only; no proven compromise |

## Incident types

- `direct_incident`: direct organisation incident or provisional historical direct classification.
- `supplier_exposure`: supplier or shared parent/group exposure; not proof of direct compromise.
- `vishing_social_engineering`: voice or helpdesk impersonation.
- `criminal_claim`: criminal allegation.
- `precautionary_disruption`: defensive service restriction.
- `operational_disruption`: downstream operational effect.

## Source tiers

- `primary_notice`: originating organisation notice, including a derivative screenshot reviewed privately when explicitly labelled. For restricted evidence, the public source URL may point to a sanitised repository evidence summary; this is not independent authentication of the original email.
- `asx_filing`: exchange filing.
- `government_regulator`: government/regulatory statement.
- `media_quoting_customer_notice`: attributable reporting of a customer notice.
- `media_secondary`: secondary media, register or compilation.
- `unverified_claim`: unverified report or allegation.
- `baseline_transcript_pending_primary`: historical transcript pending individual primary linkage.

## register.csv

| Field | Definition |
|---|---|
| `entity_name` | Canonical display label; may be a brand, parent or service, not necessarily a distinct legal entity. |
| `parent_or_group` | Known group/alias or contextual relationship; not proof of exposure. |
| `sector` | Research grouping. |
| `current_status` | Controlled status enum. |
| `incident_type` | Controlled type enum; provisional for historical leads. |
| `root_supplier` | Matching supplier/cluster label where known or reported; see notes for confidence. |
| `first_disclosed` | Earliest located public disclosure for this record; ISO date, blank or undated if not established. |
| `last_updated` | Record review or modification date, ISO. |
| `first_logged_entry` | Baseline 17 December or subsequent review date, not disclosure date. |
| `source_tier` | Evidence-tier enum. |
| `summary_notes` | Specific scope, qualifications and relationship confidence. |
| `source_url` | Best available public reference; blank for unresolved unsourced leads. |
| `archive_url` | Actual archive URI only; blank until acquired. |

A row is an entity–incident observation, not an independent attack. Separate rows for distinct incidents affecting the same entity. The required compatibility key is (entity_name, root_supplier, first_disclosed); if two distinct incidents collide under this key, add a documented incident identifier in a future schema migration rather than fabricating dates. Case-insensitive duplicate detection is enforced. Group and brand records overlap and cannot be summed as unique legal entities. Historical items without individual source links remain conservatively unverified, even where captions named them in a primary sector. Do not upgrade using an unrelated group or vendor notice alone.

## suppliers.csv

| Field | Definition |
|---|---|
| `supplier_name` | Stable cluster label; matching root_supplier in the register. |
| `service_category` | Supplier/parent platform role. |
| `incident_date_or_window` | Known incident/detection window as text; distinct from disclosure. |
| `first_disclosed` | Earliest located public disclosure or undated. |
| `status` | Controlled status; relationship confidence in notes. |
| `downstream_count_tracked` | Distinct linked entity labels excluding identical root name, including unresolved/disruption records. |
| `summary_notes` | Root identity, incident limitations, historical vs current, attribution uncertainty. |
| `primary_source_url` | Best available root/affected organisation evidence; not necessarily a supplier-authored notice. |

## sources.csv

`source_id` is a local catalogue ID; `entity_or_topic` identifies supported records; `publisher` identifies source host or publisher; `source_tier` uses the evidence enums; `published_date` is a known source publication date or blank; `url` is the clean public reference; `archive_url` is an actual capture only; `verified_date` records retrieval/review date or remains blank.

## Counting rules

Root incidents are separate from downstream affected entities. Count only independently supported root/cluster records; do not assume multiple attacks for multiple brands. The dashboard counts linked downstream labels, not people, victims, unique businesses or legal entities. A cluster can be a platform (e.g. GA CONNECT with an unnamed originating software provider); the Union Innovation Hub and Funraisin/Made With Ed root attribution remains unresolved. Do not infer another root from a duplicate disclosure. Partnered Health is one historical root and five newly confirmed clinics in December, not 22 new breaches. Unknown direct incident relationships prevent a complete root count. Record counts in the dashboard are rows, not unique entities. No headline breach total. Unconfirmed claims and precautionary records do not enter confirmed counts. No unconfirmed Redcat customers in victim tables; separately evidenced incidents at other organisations are not attributed to Redcat. No assumption of common campaign from shared attack methodology.

## Corrections and right of reply

Use the [GitHub correction form](https://github.com/summerheidi/AU-cyber-dec-2026/issues/new?template=correction.yml) with an organisation reference and public supporting source. No private customer data or leaked files. Corrections are logged with evidence and dates; the live register is updated without rewriting the historical briefing. Material errors receive prompt visible correction. Archive captures and entity-level corroboration are outstanding; do not treat structural validation as source authentication.

## Licensing

Research and original structured compilation are CC BY 4.0; scripts MIT. Third-party material is not relicensed. Official licence text is obtained from Creative Commons' own CC Legal Tools Data repository, corresponding to https://creativecommons.org/licenses/by/4.0/legalcode.txt.
