# BOM, budget and ordering

## BOM columns (one row per unique part; one sheet per subsystem plus a roll-up)
| Part no. | Description | Subsystem | Make / Buy | Vendor | Vendor SKU | Qty on robot | Spares | Unit cost (date checked) | Ext. cost | Status (spec / ordered / received / installed) | CAD link |

- Part numbers: `3658-27-<subsystem>-<nnn>` (a proposal; adopt or replace with the team's own
  scheme). The same number goes in CAD, the part log and the BOM.
- Pull quantities from CAD (frc-cad) once the assembly exists. Until then, use the parameter tables.
- Separate columns for robot-cost-rule accounting if the manual requires it (per manual, TBD).

## Budget sheet
| Category | Budget | Committed | Spent | Remaining | Notes |
Categories: drivetrain, mechanisms, electrical, raw stock, fasteners and consumables, spares,
tools, events and travel, other. Budget values: OPEN (team-profile.md).

## Ordering workflow
1. Request (part, qty, vendor link, needed-by date, who asked).
2. Check stock and the BOM; group orders per vendor to save shipping.
3. Mentor approval → order placed **by a person** → record order number and expected date.
4. Receive: check contents against the order, update the BOM status, file the packing slip.

## Vendors already in the stack (product pages read 2026-12)
WCP (Kraken X60/X44), SDS (MK5i), CTRE (Talon FX ecosystem, CANcoder, Pigeon 2, licenses). Others the
team uses: add them with their URL. Check lead times early in build season; popular items sell out.
