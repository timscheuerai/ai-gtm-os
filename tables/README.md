# Tables

Empty tables with the right columns. Import them into your CRM, a spreadsheet or your GTM tool.

| File | 1 row is | Used by |
|---|---|---|
| `companies.csv` | 1 company, matched on its domain | [System 2](../systems/2-outbound.md) |
| `people.csv` | 1 person, linked to the company by domain | [System 2](../systems/2-outbound.md) |
| `do-not-contact.csv` | 1 person or company to leave out, with the reason | [System 2](../systems/2-outbound.md) |
| `signals.csv` | 1 signal, with its date and source | [System 3](../systems/3-signals.md) |
| `signal-points.csv` | 1 kind of signal and its points. Change the points here | [System 3](../systems/3-signals.md) |
| `engagers.csv` | 1 person who engaged with a post | [System 4](../systems/4-content.md) |
| `event-attendees.csv` | 1 person invited to an event | [System 5](../systems/5-events.md) |
| `weekly-readout.csv` | 1 channel in 1 week | [System 7](../systems/7-revops.md) |

Filled examples with made-up companies are in [`examples/`](../examples). Keep real exports in `data/`, which git ignores.
