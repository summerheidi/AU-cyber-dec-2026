# Australian Cyber Incidents Research — December 2026

> [!IMPORTANT]
> **Repository:** summerheidi/AU-cyber-dec-2026  
> **Scope:** Publicly disclosed cyber incidents, third-party supply-chain exposures and defensive operational disruptions affecting Australian organisations in December 2026, including explicitly labelled earlier material developments.  
> **Last updated:** 22 December 2026 (AEDT), afternoon source reconciliation. Original morning reporting snapshot retained in episode and dated briefing; see the [post-video delta](updates/2026-12-22-post-video.md).  
> **National posture:** CI-ISAC raised its community threat level from Elevated to High on 18 December. National Cabinet met on 22 December; ASD reported 1,089 incident reports for 1 July–21 December 2026 versus 639 over the same 2025 period ([report](https://www.theguardian.com/technology/2026/dec/22/australia-cyber-attacks-national-cabinet-protect-yourself-online-albanese-warns)). These are reports to ASD, not this register's incident count.

> [!WARNING]
> Independent OSINT compilation of organisation notices, ASX filings, government statements and attributable media reporting. Inclusion is not a finding of fault or wrongdoing. **Confirmed incidents do not establish confirmed data theft; precautionary shutdowns are not confirmed breaches.** This initial public register includes historical and unverified research leads, explicitly marked. Many historical records still await individual primary-source linkage. Do not use the number of rows as a breach count.

[Live register](data/register.csv) · [Supplier register](data/suppliers.csv) · [Source catalogue](data/sources.csv) · [Methodology](METHODOLOGY.md) · [Change log](CHANGELOG.md)

## One Take No Brakes — video reports

| Episode | Reporting coverage | Watch | Research briefing |
|---|---|---|---|
| **Episode 2 — 22 December** | Changes 18–22 December, plus earlier missed disclosures | [Watch Episode 2 on YouTube](https://youtu.be/7eCKjtHgMKA) | [Full 22 December report](updates/2026-12-22.md) |
| **Episode 1 — 17 December** | Historical baseline, 1–17 December | [Watch the original on YouTube](https://youtu.be/NLO-Do3DJrk) | [Full 17 December baseline](updates/2026-12-17-baseline.md) |

The musical reports are companion summaries of the research, not authoritative sources or independent breach counts. Refer to the dated briefings and structured source catalogue for evidence and qualifications.

## Status legend

| Status | Meaning | Record rows |
|---|---|---:|
| 🔴 Confirmed data exposure | Information accessed or identified as exposed; not necessarily exfiltrated | 127 |
| 🟠 Confirmed incident — data unconfirmed, potential or denied | Acknowledged incident, no confirmed data exposure in the stated scope | 42 |
| 🟡 Unverified report / criminal claim | No established compromise | 133 |
| 🔵 Precautionary shutdown / operational disruption | No established breach of named entity | 27 |

## Current Situation Snapshot

Computed from the linked CSV records, not external tracker totals. Root counts below represent independently supported cluster incident records, not a national attack count. Tracked organisations are distinct downstream labels per cluster, including unresolved and operational records; parent and brand labels can overlap. Partnered Health is historical. A root may be an affected platform rather than an identified originating vendor. Unresolved roots are not zero incidents.

| Cluster / Category | Root Incidents | Tracked Organisations | Primary Status | Key Drivers |
|---|---:|---:|---|---|
| Yotpo | 1 | 112 (61 confirmed incident/exposure) | Confirmed exposure | E-commerce reviews / loyalty |
| Bazaarvoice | 1 | 6 (6 confirmed incident/exposure) | Confirmed exposure | E-commerce reviews |
| Simpology | 1 | 1 (1 confirmed incident/exposure) | Confirmed exposure | Mortgage technology |
| Moorup Technology | 1 | 1 (1 confirmed incident/exposure) | Confirmed incident; data scope unresolved | Device trade-in |
| Union Innovation Hub / ACTU | Not resolved | 6 (5 confirmed incident/exposure) | Confirmed incident; data scope unresolved | Union systems connector |
| Redcat | 1 | 0 (0 confirmed incident/exposure) | Confirmed incident; data scope unresolved | Hospitality loyalty |
| Dicker Data | 1 | 0 (0 confirmed incident/exposure) | Confirmed incident; data scope unresolved | Cloud partner administration |
| Golf Australia / GA CONNECT | 1 | 8 (1 confirmed incident/exposure) | Confirmed incident; data scope unresolved | Handicap and club platform |
| accesso | 1 | 2 (1 confirmed incident/exposure) | Confirmed exposure (downstream reporting) | Ticketing |
| Campaign Monitor | 1 | 1 (1 confirmed incident/exposure) | Confirmed incident; data scope unresolved | Email marketing |
| Funraisin / Made With Ed | Not resolved | 2 (2 confirmed incident/exposure) | Confirmed incident; data scope unresolved | Charity fundraising technology |
| InfoDynamics | Not resolved | 0 (0 confirmed incident/exposure) | Unverified report | Energy technology |
| Triple Whale | 1 | 2 (2 confirmed incident/exposure) | Confirmed incident; data scope unresolved | Retail analytics |
| Turnitin | 1 | 1 (1 confirmed incident/exposure) | Confirmed incident; data scope unresolved | Education technology |
| Partnered Health | 1 (historical) | 22 (22 confirmed incident/exposure) | Confirmed exposure | Healthcare group incident |
| 1Bill | 1 | 1 (1 confirmed incident/exposure) | Confirmed incident; data scope unresolved | Energy / billing |

## Research journal

**22 December — afternoon verification:** [Current source reconciliation](updates/2026-12-22-afternoon.md). Live CSV supersedes earlier narrative classifications; historical episode snapshots are preserved. Twenty existing records reviewed and one additional Bunnings system incident recorded (same root cause).

**Post-video update — 22 December:** [Evidence and changes](updates/2026-12-22-post-video.md) · [Sanitised customer-notice evidence](evidence/2026-12-22-customer-notices.md). The published Episode 2 remains the earlier snapshot; later evidence is recorded separately.

<!-- INSERT NEWER JOURNAL ENTRIES ABOVE THIS LINE -->

| Date | Window | Highlights | Full briefing | Video |
|---|---|---|---|---|
| 22 Dec 2026 | 18–22 Dec + earlier missed disclosures | High threat level; identity supply chain; additional retail notices | [22 December](updates/2026-12-22.md) | [Episode 2](https://youtu.be/7eCKjtHgMKA) |
| 17 Dec 2026 | 1–17 Dec | Historical caption baseline | [17 December](updates/2026-12-17-baseline.md) | [Original](https://youtu.be/NLO-Do3DJrk) |

## 22 December 2026 — Reporting Window: 18–22 December 2026

### Post-video evidence and developments

- **Popcultcha:** customer-notice-supported exposure through Yotpo (names, emails, phone numbers); screenshot inspected, original email not authenticated.
- **Beserk:** separate server incident, 16 December; public notice 17 December confirms customer-data leak. Remove provisional Yotpo attribution.
- **JB Hi-Fi:** additional Bazaarvoice exposure disclosed 22 December; separate from historical Commercial/Education entry.
- **State Trustees Victoria:** reported personal-data access; original notice and scope pending.
- **Marine and Safety Tasmania:** reported precautionary public-service shutdown; no demonstrated data exposure.
- **Tasmanian Treasury and Natural Resources and Environment:** verification upgrades to precautionary shutdowns (17 December, restored; no evidence of compromise reported).
- **Australia Post:** missed 17 December injunction development added. **Kmart:** stronger source and data scope. **PetPost:** remains unverified.
- **National Cabinet:** meeting held; reported ASD figures and attribution assessment in [post-video report](updates/2026-12-22-post-video.md).

**Companion video:** [One Take No Brakes Episode 2 — 18–22 December Australia Cyber Report](https://youtu.be/7eCKjtHgMKA). Changes only; unchanged historical entries are not repeated.

- [CI-ISAC High threat posture](https://ci-isac.org.au/resources-posts/ci-isac-raises-cyber-threat-level-from-elevated-to-high): response capacity is under pressure; prepare containment during holiday staffing.
- [Dicker Data](https://www.dickerdata.com.au/blog/cyber-security-incident-update): 57 partner-managed tenancies targeted across 48 partners; several accessed. Data theft not established.
- [AMP Bank](https://www.amp.com.au/amp/online-services/security-alerts) / Simpology: mortgage information exposed. Golf Australia disconnected licensed third-party integrations; clubs' disruption is not a club breach.
- Officeworks and Origin have distinct incident rows. NTEU, Hearing Australia and Medmate have acknowledged incidents with unresolved information scope. The Memo and Minimax have been added; IKEA Australia remains unverified for local exposure.

### Full changes-only organisation index — 22 December

The following names are newly logged or have material changes relative to the 17 December episode, including missed earlier December disclosures. This is a reporting delta, not a count of new attacks. Unchanged records remain in the baseline and live register. Evidence categories below reflect the current register; inclusion of a lead is not a finding of compromise.

#### 1A — Newly logged confirmed exposure

**Yotpo (32 newly logged confirmed brand labels; includes post-video Popcultcha; mixed public and restricted customer-notice evidence):** ALEXANDRA; Archies Footwear; Beacon Lighting; Bed Threads; Bras N Things; Card.Gift; Dr. Dough Donuts; ELK the Label; endota; Feather & Noise; Go-To Skincare; GUESS Australia; Henne; I.AM.GIA; Kidstuff; Kmart Australia; Loop Australia; Macro Mike; Minimax; Mocka; Nourished Life; Orange Sherbet; Pablo & Rusty's; Popcultcha; Princess Polly; Showpo; STRAND / Strandbags; Supplement Mart; The Future Collective Company; Tiger Mist; Tommee Tippee; ToniMay.

- **Banking, Finance & Insurance:** AMP Bank.
- **Gaming & lottery (UK subsidiary):** Gatherwell.
- **Hospitality:** San Churro.
- **Legal:** Macpherson Kelley.
- **Retail & Consumer Goods:** Baby Bunting; Beserk (separate direct incident); frank body; JB Hi-Fi (Bazaarvoice); PHE International; Rolex Australia; The Memo.
- **State government:** State Trustees Victoria (reported client notification; original notice pending).
- **Technology / financial services:** Simpology.

**Partnered Health:** five additional clinic confirmations in the 14 December outcome of an earlier incident: Champion Drive Medical Centre; Dromana Family Doctors; Joondalup City Medical Group; Kealba Family Practice; Rockingham City Family Practice. The total historical footprint is 22 clinics. Not five new attacks.

<details><summary>Earlier 17 clinics — historical context only</summary>

Blackburn Road Medical Centre; Broadway General Practice; Bundall Medical Centre; Cardiff Medical Centre & Skin Cancer Clinic; Castle Hill Family Doctors; Chancellor Park Family Medical Practice; Dural Medical Centre; Indooroopilly General Practice; Mornington Family Doctors; Noosaville Seven Day Medical Centre; North Canberra Family Practice; Park Beach Family Practice; Park Orchards Family Practice; Sans Souci Medical Practice; Templestowe District Medical Centre; Wentworth Avenue Family Practice; Wyong Family Practice.

</details>

Frank body confirms supplier exposure but its originating notice does not identify Yotpo. Rolex Australia is associated with its parent's systems; local scope is unquantified. Gatherwell is a UK subsidiary, not evidence of Australian customer exposure.

#### 1B — Newly logged confirmed incidents, data scope unresolved or denied

- **Aged care:** Chung Wah Community Care.
- **Banking, Finance & Insurance:** Fair Go Finance; Nimble.
- **Federal government:** Department of Home Affairs.
- **Financial technology:** Klevo Group / Fly Wallet.
- **Gaming & lottery:** Jumbo Interactive.
- **Hospitality technology:** Redcat.
- **Local government:** Sunshine Coast Council.
- **Media intelligence:** Isentia.
- **Retail & Consumer Goods:** ALDI Australia; Flora & Fauna; Industrie; Wild Secrets; Wild Secrets Lingerie.
- **Retail technology:** Moorup Technology.
- **Sport & recreation:** Golf Australia.
- **Technology:** Dicker Data.
- **Union technology:** Union Innovation Hub / ACTU.

ALDI reports customer data unaffected. Sunshine Coast Council reports internal file access, with no personal or sensitive information compromised. Dicker Data: 57 tenancies managed by 48 partners targeted, several accessed; persistence risk, not established persistence across all tenants. Redcat's unnamed clients are not inferred victims. PHE group exposure is confirmed, but Wild Secrets brand-specific scope is unresolved. The Union Innovation Hub relationship is reported; it does not establish compromise of the iMIS product or database.

#### 2 — Previously named organisations: changes and material corrections

| Organisation(s) | Change |
|---|---|
| Origin Energy | Separate customer portal incident, unrelated to 1Bill or July incident. |
| Officeworks | Separate Moorup Technology and Bazaarvoice incidents; customer exposure qualified. |
| David Jones | Separate direct and Yotpo incidents; missed incident-level distinction. |
| 4WD Supacentre; Hello Molly | Additional reported Yotpo relationships; Hello Molly's additional notice not independently authenticated. |
| Billini; Kantoko | Confirmation upgrades. |
| NTEU; Medmate; Hearing Australia | Incident acknowledgement or supplier confirmation; data scope unresolved. |
| Legal Aid NSW; NSW Police Force | Confirmation and scope developments. |
| Queensland Department of Justice | Information relating to 199 victims of crime. |
| Woolworths Group | Recovery reporting expects online shopping unavailable into early 2027. |
| University of Sydney | Correct December 2026 server incident classification; distinct from December 2025 code-repository breach. |
| Billabong; Quiksilver; TEAMM8; Bonds | Stronger notification evidence; not independent new attacks. |
| Pushys; Muscle Nation | Potential legacy exposure and reported vendor offboarding, respectively. |
| CPSU; MEAA; Professionals Australia; ANMF WA; NTEU | Newly identified common provider context; not newly disclosed attacks on each union. |

Bureau of Meteorology and Australian Services Union remain unresolved; no material status upgrade is asserted and they are not part of the changes-only song. Earlier incident context (Kinatico / Cited, Coles / Liquorland, Quest / RMS, ACT Government / Bookeasy) remains in the full briefing; do not treat historical incidents as new December compromises.

#### 3A — New reports requiring verification

**Not confirmed victims.** Source-linked reports still require stronger entity-specific evidence. Source-pending collection leads have no retained organisation-specific public reference and should not be described as substantiated incident reports.

- **Source-linked leads:** Aje; AS Colour; Bikebug; Bulk Nutrients; EP World / Ena Pelly; Mingle; Mountain Bike Direct; OtterBox; OZtrail; Petal & Pup; PetPost; Speedo Australia; Spell; Sportsgirl; Sussan; Suzanne Grae.
- **Source-pending collection leads:** Aje Athletica; AMF Magnetics; Beautyheaven; Beginning Boutique; Canningvale; Commonry; Creswick Woollen Mills; DB Cosmetics; Early Settler; Eckersley's Art & Craft; Hairhouse Warehouse; Mizuno Australia; Nudie Jeans; Nutra Naturals; OmniHyper; Pablo & Co.; Price Attack; SEA LIFE Sydney Aquarium; Surf Dive 'n Ski.
- **Australian exposure scope unresolved:** IKEA Australia; marlies dekkers; Naturo Pet Foods; Patagonia.
- **Riot Art & Craft:** first-hand recipient reports a 21 December Yotpo notification; original email not independently authenticated. No private link or personal data published.

#### 3B — Newly identified unconfirmed criminal claims

R&F Property Australia — reported INC Ransom allegation; not independently confirmed. Excluded from confirmed counts.

#### 3C — Reported operational disruption / precautionary shutdowns

**Golf Australia / GA CONNECT:** Bexley Golf Club; Cabramatta Golf Club; Castle Hill Country Club; Keperra Country Golf Club; Scone Golf Club; Thurgoona Country Club Resort; Yering Meadows Golf Club. No individual club breach established; Keperra's specific notice remains outstanding.

**Other reported defensive or operational impacts:** ACT Policing / Australian Federal Police; City of Tea Tree Gully; CPSU/CSA Western Australia; Energex; Ergon Energy Network; Ergon Energy Retail; Gympie Regional Council; Royal Australian College of General Practitioners; Tasmania Parks and Wildlife Service; Tasmanian Department of Natural Resources and Environment; Tasmanian Department of Treasury and Finance; Water Corporation WA. Several individual reports remain unverified; consult the live register for status. No established breach of these entities.

**Read the full 22 December briefing → [updates/2026-12-22.md](updates/2026-12-22.md)**

## 17 December 2026 — Initial Baseline (1–17 December 2026)

**Companion video:** [Original One Take No Brakes — 17 December Australia Cyber Report](https://youtu.be/NLO-Do3DJrk).

Reconstructed directly from the corrected 17 December briefing captions, with abbreviations expanded and spelling normalised. This preserves point-in-time historical coverage as at 17 December; later updates appear in the current register and 22 December briefing. Nala, Crop Shop Boutique, Oboz and certain group operating brands were historical mentions, not independently verified data breaches.

### Full historical organisation list — 17 December

**Retail & Consumer Goods:** 4WD Supacentre; Adventure Kings; Alpha-H; Antler Australia; Billabong; Bondi Sands; Bonds; Boost Juice; Bunnings; Bydee; Crop Shop Boutique; Dan Murphy's; David Jones; DECIEM / The Abnormal Beauty Company / The Ordinary; Decjuba; Designer Appliances; DoorDash Australia; Endeavour Group; Everyday Rewards; Hello Molly; Huxbaby; Independence Australia; JAG; JB Hi-Fi Commercial/Education; Kathmandu; Kikki.K; KMD Brands; LSKD; Maytronics Australia; McPherson's; Meshki; Miele Australia; Mode Mischief; Mr Vitamins; Muscle Nation; MXstore; Nala; Oboz; Officeworks; P.E Nation; Purebaby; Pushys; Quad Lock; Quiksilver; Retail Zoo; Rip Curl; Roxy; SABA; Scanlan Theodore; Selfie Leslie; Sheet Society; Simone Pérèle; Sparky Direct; Sportscraft; TEAMM8; Universal Store Holdings; Volcom; Wesfarmers; Woolworths Group.

**Third-Party Suppliers:** accesso; Bazaarvoice; Campaign Monitor; Funraisin / Made With Ed; InfoDynamics; Triple Whale; Turnitin; Yotpo.

**Healthcare & Aged Care:** 4Cyte Pathology; Albury Wodonga Health; Austin Health; Bendigo Health; Cabrini Health; Estia Health; ForHealth Group; Latrobe Community Health Service; Mind Australia; Monash IVF Group; Regis Healthcare; St Vincent's Hospital Melbourne; SwanCare; Workforce Health Assessors.

**Banking, Finance & Insurance:** Australian Finance Group; BrokerEngine; NAB; nib; nib Travel; PetSure; Regional Australia Bank; Summerland Bank; World Nomads.

**Travel, Aviation & Entertainment:** Alliance Airlines; Alliance Aviation Services; Australian Outback Spectacular; Crown Resorts; Merlin Entertainments; Paradise Country; SEA LIFE Melbourne Aquarium; Sea World; TFE Hotels; Village Roadshow Theme Parks; Virgin Australia; Warner Bros. Movie World; Wet'n'Wild Gold Coast.

**Energy:** 1Bill; Energy Queensland; Origin Energy; Yurika Metering.

**Technology & Logistics:** Australia Post; Latitude.sh; Megaport.

**Government (Federal, State, Local & Law Enforcement):** Australian Charities and Not-for-profits Commission; Berri Barmera Council; Corrective Services NSW; Federal Attorney-General's Department; Legal Aid Commission of Tasmania; Legal Aid NSW; Legal Aid Queensland; North Sydney Council; NSW Police Force; Tasmanian Government.

**Queensland Government Entities:** Courts and Tribunal Services; Forensic Science Queensland; Maritime Safety Queensland; Office of Liquor and Gaming Regulation; Office of the Public Guardian; Queensland Department of Housing and Public Works; Queensland Department of Justice; Queensland Department of Transport and Main Roads; Queensland Parliamentary Service; Queensland Rural and Industry Development Authority.

**Education:** James Cook University; James Cook University Singapore; Murdoch University; TAFE NSW; TAFE Queensland; University of Sydney.

**Unions:** ANMF; CPSU; MEAA; Professionals Australia.

**Charities:** Black Dog Institute; Children's Cancer Institute; MS Plus.

**Operationally Affected or Targeted (as at 17 Dec):** ANZ; BIG W; Blue Card Services; BWS; Chemist Warehouse; HealthyLife; Inghams Group; MILKRUN; Powerlink; QCase; Queensland Homelessness Information Platform; Queensland public schools; Surf Life Saving Australia.

**Requiring Verification (as at 17 Dec):** Australian Services Union; Billini; Inglewood Coffee Roasters; Kantoko; Medmate; National Tertiary Education Union; The Good Guys Commercial; Unison Label.

**Unconfirmed Criminal Claims (as at 17 Dec):** Amana Living; Arnold Thomas & Becker; Bureau of Meteorology; Cooper Grace Ward; Everlight Radiology; Hearing Australia; H.J. Langdon & Co / Langdon Ingredients; Macquarie University Hospital; Metro Finance; Repco / GPC Asia Pacific; Velocity Trade; Warrigal.

**Read the full immutable 17 December baseline → [updates/2026-12-17-baseline.md](updates/2026-12-17-baseline.md)**

## Corrections & Right of Reply

Submit a sourced correction or request for right of reply using the [correction form](https://github.com/summerheidi/AU-cyber-dec-2026/issues/new?template=correction.yml). Do not submit personal information, raw customer emails or leaked records publicly.

## How to Cite

Summer\_\_Heidi. *Australian Cyber Incidents Research — December 2026*. https://github.com/summerheidi/AU-cyber-dec-2026 (accessed 22 December 2026; cite the relevant commit or dated briefing for reproducibility).

## Licence

- **Research, journal entries, documentation, and datasets** (`README.md`, `METHODOLOGY.md`, `CHANGELOG.md`, `updates/`, `data/`): licensed under [Creative Commons Attribution 4.0 International (CC BY 4.0)](LICENSE). You may share and adapt this material for any purpose, including commercial and media use, provided you give appropriate credit, link to the licence, and indicate if changes were made.
- **Scripts and code** (`scripts/`): licensed under the [MIT License](LICENSE-CODE).
- **Third-party material:** Linked statements, ASX filings, media articles, and quoted excerpts remain the property of their respective owners and are referenced for research and reporting purposes only.
