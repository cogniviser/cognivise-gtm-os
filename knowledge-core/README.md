# Knowledge core

This folder holds your company's knowledge core: the single approved source for ICP, positioning, competitors, proof, product and analysts. Every skill reads from it.

It is empty in the template. Run the `knowledge-core-setup` skill to create the files from its templates (`.claude/skills/knowledge-core-setup/templates/`) and fill them with the builder skills:

| File | Built by |
|---|---|
| `governance.md` | created from the template; adapt owners and approval levels |
| `00-company.md` | `company-voice-profile` |
| `01-icp-personas.md` | `icp-builder` (with `customer-research`) |
| `02-positioning-messaging.md` | `positioning-workshop`, `strategic-narrative` |
| `03-competitors/<name>.md` | `competitor-profile` |
| `04-proof-library.md` | `proof-harvest` |
| `05-product-roadmap.md` | `product-intake`, `pricing-packaging`, `adoption-expansion` |
| `06-analyst-landscape.md` | `analyst-radar` |
| `07-market.md` | `company-voice-profile`, updated by the radars |

Files here change only after approval by the PMM lead, with a new version number and a changelog entry.
