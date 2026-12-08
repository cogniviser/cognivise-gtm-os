# Format: abm-play

Plan language: the internal language in `00-company.md`; lines a buyer reads are in the buyer's language. Under 1,000 words outside the tables. A plan for one account uses the same sections with one row per table.

## Template

```markdown
Skill: abm-play · Date: YYYY-MM-DD · Status: Draft
Sources: <account list, capacity, knowledge-core files with dates>
Compass: <yes | no on question …>
Approval: Level <2 | 3> · <open | name, date>

# ABM play: <quarter or account> · as of <date>

## Routed and excluded
| Account | Decision | Rule |

## Account screen
| Account | Fit (fields) | Signal [source, date] | Expires | Strength | Tier |
(sorted by tier, then strength; one sentence on any signal that doesn't count and why; one sentence that personal data was left out, if any was found)

## Capacity and tiers
- Tier 1: <accounts>. Capacity: <named roles and counts>.
- Tier 2: <clusters, each with its shared problem and owner>.
- Budget: <amount, source> or [OPEN].

## Buying groups (tier 1)
| Account | Known (roles) | Gaps | Way in |

## Shared story and role entries
<Shared story: the problem in the buyer's words [08], the change, one approved proof ID.>
| Role | Entry | Number | Proof |

## Channels by region
- <country>: <first-touch channels allowed; what waits for consent>; unclear: [OPEN: … – recommendation: …]

## Sequence (6 weeks, from <date>)
| Week | Role | Channel | Sender | Mode | Content | Goal |

## Handoffs
| Reaction | Next step | Owner | Within |

## Measurement and stop rule
<Baseline with sources; metrics per tier; targets or [OPEN]; stop rule.>

---
## Assumptions
## Open questions
## Proposed changes to the knowledge core
```

## Example (Kelvra, fictional)

`examples/kelvra/outputs/abm-play/2026-12-08-q1-2027.md`: ten accounts, one excluded, two routed, four tier 1 for two AEs, one tier 2 cluster, a Swiss account with an open outreach rule. Excerpt:

```markdown
| TA-05 | 5 (1,500, 105, 26 %, ERP module) | whitepaper download [marketing automation, 2026-11-28] | 2026-12-28 | 2 | 2 |

Shared story: "Excel und Telefon" make dispatchers play "Feuerwehr" [08, 14 of 24 calls]. When the part isn't in the van, the technician drives twice. ... first-time fix rose from 71 % to 84 % in 9 months at one machine builder (P-001).
```
