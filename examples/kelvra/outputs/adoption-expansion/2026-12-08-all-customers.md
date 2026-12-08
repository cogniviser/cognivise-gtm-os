Skill: adoption-expansion · Date: 2026-12-08 · Status: Draft
Sources: inputs/customer-health.csv (12 customers, export 2026-12-01); inputs/business-case-c-07.md (QBR 2026-11-20); 00 (as of 2026-11-02); 01 (as of 2026-09-15); 02; 04; 05 (as of 2026-10-01); 08 (as of 2026-10-30)
Compass: yes
Approval: Level 2 · open

# Adoption and expansion: all customers · as of 2026-12-08

Mode: Segment. Data: 12 of 118 customers [00 §1], 7 active, 1 downgraded, 4 churned [customer-health.csv]. Rates below describe this export, not the whole base. The churn review is a separate run.

## Desired outcome
Required outcome: fewer return visits because the right part is on the van, measured as first-time fix [02, pillar 1]. Appropriate experience: guided onboarding by CS, region by region [00 §2]. [OPEN: checked in customer conversations – recommendation: CS asks 3 customers at their next QBR]

## Milestones
| Milestone | Observable state | Median days from go-live | n |
|---|---|---|---|
| First value | first week planned with technicians and parts | 40 | 10 |
| Full adoption | parts planning on and first-time fix tracked in every live region | 152 | 8 |
| Ready to expand | full adoption held for 12 months, or a dated request for more | not timed | 3 (C-02, C-06, C-07) |

Stalled means past the median by 50 %: no first value after 60 days, no full adoption after 228 days.

## Stalled customers by cause
| Customer | Stuck at | Days since go-live | Cause | Evidence | Owner |
|---|---|---|---|---|---|
| C-03 | first value | 160 | can't | ERP connector not configured; ticket T-311 open since 2026-08-04 [CS note] | CS |
| C-04 | full adoption | 282 | don't know [hypothesis] | parts planning never switched on [CS note]; confirm in a CS call with the dispatchers | PMM and CS |

## Usage without outcome
C-04: 5 dispatchers active every week, parts planning off, first-time fix not tracked [customer-health.csv]. At risk before its renewal on 2027-03-01.

## Onboarding story and CS talk track
| Pillar [02] | Proves itself at | Talk track (customers' words [08]) | Proof |
|---|---|---|---|
| Planning in minutes | first value | "Schluss mit Excel und Telefon: die erste Woche ist in Kelvra geplant." | P-004 |
| Fits your ERP | before first value | "Die Stammdaten bleiben im ERP; der Connector ist der erste Schritt." | [05] |
| First-time fix | full adoption | "Wenn das Teil im Wagen ist, sind Sie beim ersten Besuch fertig." | P-001 |

For questions about signatures in the app (C-05): "The app doesn't capture signatures today." No date: roadmap topics are named under NDA in a deal, nowhere else [05].

## Feature adoption plan
| Capability | Customers without it | Cause | Message | Channel | Measure |
|---|---|---|---|---|---|
| Parts planning | C-03 | can't | connector first, then parts | CS setup session with IT | connector live by 2027-01-15 |
| Parts planning | C-04 | don't know [hypothesis] | what a return visit costs, P-001 | CS session with the dispatchers | parts planning on and first-time fix tracked within 30 days |

## Expansion paths
| Path | Trigger | Evidence | Ready customers | Owner |
|---|---|---|---|---|
| Next region | full adoption and a request from another region | 40 % of accounts expand to all regions within 18 months [00 §2]; C-02 asked about Region Nord [QBR 2026-11-12]; C-07: "Region Mitte fragt schon" [QBR 2026-11-20] | C-02 (2 of 4 regions), C-07 (1 of 3) | CS introduces, AE prices |
| More technicians, other products | none seen | [OPEN: no evidence in the data – recommendation: add an expansion field to the CRM export] | none | none |

C-06 is ready but has all regions live; no other path is evidenced. C-03 has open regions but is stalled; it gets the adoption step first.

## Metrics
| Metric | Baseline | Target |
|---|---|---|
| Time to first value | 40 days median [n = 10] | [OPEN: recommendation: 30 days, set by the head of CS] |
| Active customers with parts planning on | 5 of 7 | 7 of 7 by 2027-03-31 [assumed] |
| Customers stalled | 2 of 7 | 0 |
| Net revenue retention | 112 % [00 §7] | 118 % [00 §7] |
| Expansion pipeline (regions) | 2 customers | [OPEN: recommendation: AE sets with C-02 and C-07] |

---
## Assumptions
1. The parts planning target of 7 of 7 by 2027-03-31 is a proposal for the head of CS.

## Open questions
Added to `gaps.md`: desired outcome not yet checked with customers; expansion field missing in the CRM export.

## Proposed changes to the knowledge core
- 05-product-roadmap.md · milestones · first value, full adoption and ready to expand as defined above, with medians 40 and 152 days (n = 10 and 8).
