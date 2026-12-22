# Australian Cyber Incidents Research — December 2026

> [!IMPORTANT]
> **Repository:** summerheidi/AU-cyber-dec-2026  
> **Scope:** Publicly disclosed cyber incidents, third-party supply-chain exposures and defensive operational disruptions affecting Australian organisations in December 2026, including explicitly labelled earlier material developments.  
> **Last updated:** 22 December 2026, source review commenced by 11:01 am AEDT; no earlier retrospective freeze time asserted.  
> **National posture:** CI-ISAC raised its community threat level from Elevated to High on 18 December. National Cabinet coordination was announced for the week of 21 December; outcome not yet established in this review.

> [!WARNING]
> Independent OSINT compilation of organisation notices, ASX filings, government statements and attributable media reporting. Inclusion is not a finding of fault or wrongdoing. **Confirmed incidents do not establish confirmed data theft; precautionary shutdowns are not confirmed breaches.** This initial public register includes historical and unverified research leads, explicitly marked. Many historical records still await individual primary-source linkage. Do not use the number of rows as a breach count.

[Live register](data/register.csv) · [Supplier register](data/suppliers.csv) · [Source catalogue](data/sources.csv) · [Methodology](METHODOLOGY.md) · [Change log](CHANGELOG.md)

## Status legend

| Status | Meaning | Record rows |
|---|---|---:|
| 🔴 Confirmed data exposure | Information accessed or identified as exposed; not necessarily exfiltrated | 107 |
| 🟠 Confirmed incident — data unconfirmed, potential or denied | Acknowledged incident, no confirmed data exposure in the stated scope | 39 |
| 🟡 Unverified report / criminal claim | No established compromise | 155 |
| 🔵 Precautionary shutdown / operational disruption | No established breach of named entity | 24 |

## Current Situation Snapshot

Computed from the linked CSV records, not external tracker totals. Root counts below represent independently supported cluster incident records, not a national attack count. Tracked organisations are distinct downstream labels per cluster, including unresolved and operational records; parent and brand labels can overlap. Partnered Health is historical. A root may be an affected platform rather than an identified originating vendor. Unresolved roots are not zero incidents.

| Cluster / Category | Root Incidents | Tracked Organisations | Primary Status | Key Drivers |
|---|---:|---:|---|---|
| Yotpo | 1 | 113 (60 confirmed incident/exposure) | Confirmed exposure | E-commerce reviews / loyalty |
| Bazaarvoice | 1 | 5 (5 confirmed incident/exposure) | Confirmed exposure | E-commerce reviews |
| Simpology | 1 | 1 (1 confirmed incident/exposure) | Confirmed exposure | Mortgage technology |
| Moorup Technology | 1 | 1 (1 confirmed incident/exposure) | Confirmed incident; data scope unresolved | Device trade-in |
| Union Innovation Hub / ACTU | Not resolved | 6 (5 confirmed incident/exposure) | Confirmed incident; data scope unresolved | Union systems connector |
| Redcat | 1 | 0 (0 confirmed incident/exposure) | Confirmed incident; data scope unresolved | Hospitality loyalty |
| Dicker Data | 1 | 0 (0 confirmed incident/exposure) | Confirmed incident; data scope unresolved | Cloud partner administration |
| Golf Australia / GA CONNECT | 1 | 8 (1 confirmed incident/exposure) | Confirmed incident; data scope unresolved | Handicap and club platform |
| accesso | Not resolved | 1 (0 confirmed incident/exposure) | Unverified report | Ticketing |
| Campaign Monitor | 1 | 1 (1 confirmed incident/exposure) | Confirmed incident; data scope unresolved | Email marketing |
| Funraisin / Made With Ed | Not resolved | 2 (2 confirmed incident/exposure) | Confirmed incident; data scope unresolved | Charity fundraising technology |
| InfoDynamics | Not resolved | 0 (0 confirmed incident/exposure) | Unverified report | Energy technology |
| Triple Whale | 1 | 2 (2 confirmed incident/exposure) | Confirmed incident; data scope unresolved | Retail analytics |
| Turnitin | 1 | 1 (1 confirmed incident/exposure) | Confirmed incident; data scope unresolved | Education technology |
| Partnered Health | 1 (historical) | 22 (22 confirmed incident/exposure) | Confirmed exposure | Healthcare group incident |
| 1Bill | 1 | 1 (1 confirmed incident/exposure) | Confirmed incident; data scope unresolved | Energy / billing |

## Research journal

<!-- INSERT NEWER JOURNAL ENTRIES ABOVE THIS LINE -->

| Date | Window | Highlights | Full briefing |
|---|---|---|---|
| 22 Dec 2026 | 18–22 Dec + earlier missed disclosures | High threat level; identity supply chain; additional retail notices | [22 December](updates/2026-12-22.md) |
| 17 Dec 2026 | 1–17 Dec | Historical caption baseline | [17 December](updates/2026-12-17-baseline.md) |

## 22 December 2026 — Reporting Window: 18–22 December 2026

- [CI-ISAC High threat posture](https://ci-isac.org.au/resources-posts/ci-isac-raises-cyber-threat-level-from-elevated-to-high): response capacity is under pressure; prepare containment during holiday staffing.
- [Dicker Data](https://www.dickerdata.com.au/blog/cyber-security-incident-update): 57 partner-managed tenancies targeted across 48 partners; several accessed. Data theft not established.
- [AMP Bank](https://www.amp.com.au/amp/online-services/security-alerts) / Simpology: mortgage information exposed. Golf Australia disconnected licensed third-party integrations; clubs' disruption is not a club breach.
- Officeworks and Origin have distinct incident rows. NTEU, Hearing Australia and Medmate have acknowledged incidents with unresolved information scope. The Memo and Minimax have been added; IKEA Australia remains unverified for local exposure.

| Category | Selected additions |
|---|---|
| Confirmed exposure | AMP Bank / Simpology; Baby Bunting; The Memo; Minimax; GUESS Australia; five Partnered Health practices confirmed in December (earlier root) |
| Confirmed incident; scope unresolved | Dicker Data; Home Affairs; Golf Australia; Moorup Technology; Klevo; Isentia; Redcat; Industrie |
| Material updates | Origin portal; Officeworks two suppliers; NSW Police; Legal Aid NSW; Hearing Australia; Medmate; NTEU |
| Watch | Unverified Australian scope and notification leads; preserve primary notices; no named Redcat clients without evidence |

<details><summary>View newly tracked Yotpo downstream organisations (18–22 Dec review)</summary>

- ALEXANDRA — Confirmed exposure (primary_notice)
- Minimax — Confirmed exposure (primary_notice)
- Dr. Dough Donuts — Confirmed exposure (primary_notice)
- Tiger Mist — Confirmed exposure (primary_notice)
- I.AM.GIA — Confirmed exposure (primary_notice)
- Henne — Confirmed exposure (primary_notice)
- GUESS Australia — Confirmed exposure (primary_notice)
- Loop Australia — Confirmed exposure (primary_notice)
- Orange Sherbet — Confirmed exposure (primary_notice)
- endota — Confirmed exposure (primary_notice)
- Supplement Mart — Confirmed exposure (primary_notice)
- Tommee Tippee — Confirmed exposure (primary_notice)
- Industrie — Confirmed incident; data scope unresolved (primary_notice)
- Kmart Australia — Confirmed exposure (media_quoting_customer_notice)
- Bed Threads — Confirmed exposure (media_secondary)
- Bras N Things — Confirmed exposure (media_secondary)
- ELK the Label — Confirmed exposure (media_secondary)
- Kidstuff — Confirmed exposure (media_secondary)
- STRAND / Strandbags — Confirmed exposure (media_secondary)
- Mocka — Confirmed exposure (media_secondary)
- Nourished Life — Confirmed exposure (media_secondary)
- The Future Collective Company — Confirmed exposure (media_secondary)
- Flora & Fauna — Confirmed incident; data scope unresolved (media_secondary)
- Card.Gift — Confirmed exposure (media_secondary)
- Feather & Noise — Confirmed exposure (media_secondary)
- Princess Polly — Confirmed exposure (media_secondary)
- Showpo — Confirmed exposure (media_secondary)
- ToniMay — Confirmed exposure (media_secondary)
- Go-To Skincare — Confirmed exposure (media_secondary)
- Archies Footwear — Confirmed exposure (media_secondary)
- Beacon Lighting — Confirmed exposure (media_secondary)
- Macro Mike — Confirmed exposure (media_secondary)
- Pablo & Rusty's — Confirmed exposure (media_quoting_customer_notice)

Unverified leads are separated in the full briefing. These are newly logged names, not necessarily new attack dates.

</details>

**Read the full 22 December briefing → [updates/2026-12-22.md](updates/2026-12-22.md)**

## 17 December 2026 — Initial Baseline (1–17 December 2026)

Reconstructed directly from the corrected 17 December briefing captions, with abbreviations expanded and spelling normalised. This preserves point-in-time historical coverage as at 17 December; later updates appear in the current register and 22 December briefing. Nala, Crop Shop Boutique, Oboz and certain group operating brands were historical mentions, not independently verified data breaches.

<details><summary>View 17 December baseline by sector</summary>

- **Retail & Consumer Goods:** Woolworths Group; Everyday Rewards; Endeavour Group; Dan Murphy's; Bunnings; Wesfarmers; Officeworks; Sparky Direct; 4WD Supacentre; Adventure Kings; DoorDash Australia; Boost Juice; Retail Zoo; Designer Appliances; JB Hi-Fi Commercial/Education; Billabong; Quiksilver; Rip Curl; Roxy; Volcom; KMD Brands; Kathmandu; Oboz; LSKD; Muscle Nation; Bonds; Bondi Sands; MXstore; Pushys; Quad Lock; Antler Australia; Maytronics Australia; David Jones; McPherson's; Miele Australia; Meshki; Purebaby; Kikki.K; Alpha-H; DECIEM / The Abnormal Beauty Company / The Ordinary; Nala; Bydee; Decjuba; Hello Molly; Huxbaby; Mode Mischief; Selfie Leslie; Crop Shop Boutique; Sheet Society; Scanlan Theodore; P.E Nation; Universal Store Holdings; Sportscraft; TEAMM8; SABA; JAG; Simone Pérèle; Mr Vitamins; Independence Australia
- **Third-Party Suppliers:** accesso; Bazaarvoice; Campaign Monitor; Funraisin / Made With Ed; InfoDynamics; Triple Whale; Turnitin; Yotpo
- **Healthcare & Aged Care:** 4Cyte Pathology; Albury Wodonga Health; Austin Health; Bendigo Health; Cabrini Health; Estia Health; ForHealth Group; Latrobe Community Health Service; Mind Australia; Monash IVF Group; Regis Healthcare; St Vincent's Hospital Melbourne; SwanCare; Workforce Health Assessors
- **Banking, Finance & Insurance:** Australian Finance Group; BrokerEngine; NAB; nib; nib Travel; PetSure; Regional Australia Bank; Summerland Bank; World Nomads
- **Travel, Aviation & Entertainment:** Alliance Aviation Services; Alliance Airlines; Virgin Australia; Crown Resorts; TFE Hotels; Merlin Entertainments; Village Roadshow Theme Parks; Australian Outback Spectacular; Paradise Country; SEA LIFE Melbourne Aquarium; Sea World; Warner Bros. Movie World; Wet'n'Wild Gold Coast
- **Energy:** 1Bill; Energy Queensland; Origin Energy; Yurika Metering
- **Technology & Logistics:** Australia Post; Latitude.sh; Megaport
- **Government (Federal, State, Local & Law Enforcement):** Australian Charities and Not-for-profits Commission; Federal Attorney-General's Department; Tasmanian Government; Berri Barmera Council; North Sydney Council; Corrective Services NSW; NSW Police Force; Legal Aid Commission of Tasmania; Legal Aid Queensland; Legal Aid NSW
- **Queensland Government Entities:** Courts and Tribunal Services; Forensic Science Queensland; Maritime Safety Queensland; Office of Liquor and Gaming Regulation; Office of the Public Guardian; Queensland Department of Housing and Public Works; Queensland Department of Justice; Queensland Department of Transport and Main Roads; Queensland Parliamentary Service; Queensland Rural and Industry Development Authority
- **Education:** James Cook University; James Cook University Singapore; Murdoch University; TAFE NSW; TAFE Queensland; University of Sydney
- **Unions:** ANMF; CPSU; MEAA; Professionals Australia
- **Charities:** Black Dog Institute; Children's Cancer Institute; MS Plus

- **Operationally affected or targeted:** ANZ; BIG W; Blue Card Services; BWS; Chemist Warehouse; HealthyLife; Inghams Group; MILKRUN; Powerlink; QCase; Queensland Homelessness Information Platform; Queensland public schools; Surf Life Saving Australia.
- **Requiring verification:** see historical briefing.
- **Unconfirmed criminal allegations:** segregated in historical briefing; not confirmed victims.

</details>

**Read the full immutable 17 December baseline → [updates/2026-12-17-baseline.md](updates/2026-12-17-baseline.md)**

## Corrections & Right of Reply

Submit a sourced correction or request for right of reply using the [correction form](https://github.com/summerheidi/AU-cyber-dec-2026/issues/new?template=correction.yml). Do not submit personal information, raw customer emails or leaked records publicly.

## How to Cite

Winter, H. V. / Perspective. *Australian Cyber Incidents Research — December 2026*. https://github.com/summerheidi/AU-cyber-dec-2026 (accessed 22 December 2026; cite the relevant commit or dated briefing for reproducibility).

## Licence

- **Research, journal entries, documentation, and datasets** (`README.md`, `METHODOLOGY.md`, `CHANGELOG.md`, `updates/`, `data/`): licensed under [Creative Commons Attribution 4.0 International (CC BY 4.0)](LICENSE). You may share and adapt this material for any purpose, including commercial and media use, provided you give appropriate credit, link to the licence, and indicate if changes were made.
- **Scripts and code** (`scripts/`): licensed under the [MIT License](LICENSE-CODE).
- **Third-party material:** Linked statements, ASX filings, media articles, and quoted excerpts remain the property of their respective owners and are referenced for research and reporting purposes only.
