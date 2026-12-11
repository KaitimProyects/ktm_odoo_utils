# NICO Tariff Fractions (`ktm_l10n_mx_tariff_fraction`)

Adds the tariff fractions (NICO) created by the SE amendment published in the DOF on
2026-11-24, and archives the ones it suppressed, on top of `l10n_mx_edi_extended`.

## Source

"ACUERDO que modifica al diverso por el que se dan a conocer los Numeros de Identificacion
Comercial (NICO) y sus tablas de correlacion", DOF 2026-11-24, in force 2026-11-25:
<https://dof.gob.mx/nota_detalle.php?codigo=5804791&fecha=24/11/2026>.

Odoo's catalog (`l10n_mx_edi_extended/data/l10n_mx_edi.tariff.fraction.csv`) has not changed
since 2024-06-05 in 18.0, 19.0 or master, and users only have read access to the model, so
without this module nobody can pick the new codes.

## What it adds

`l10n_mx_edi.tariff.fraction` records, with descriptions taken verbatim from the DOF.

| Action | Code | UoM code |
|---|---|---|
| Created | 3917220302 | 01 |
| Created | 3917220303 | 01 |
| Created | 3917220304 | 01 |
| Created | 3917400101 | 01 |
| Created | 3917400199 | 01 |
| Created | 3920499903 | 01 |
| Created | 8515809103 | 06 |
| Created | 8609000101 | 06 |
| Created | 8609000199 | 06 |
| Created | 9503000501 | 06 |
| Created | 9503000599 | 06 |
| Archived | 3917220301 | |
| Archived | 3917400100 | |
| Archived | 8609000100 | |
| Archived | 9503000500 | |

The `uom_code` of each new row is the one the same fraction already has in Odoo's catalog.

## How it works

- `data/l10n_mx_edi.tariff.fraction.csv` creates the 11 records. The external IDs are
  namespaced to this module, so they never collide with the enterprise ones.
- `data/archive_suppressed_fractions.xml` writes `active = False` on the 4 suppressed codes.
  They are archived, never deleted: invoices and products may still reference them.
- Updating `l10n_mx_edi_extended` does not reactivate them. The enterprise CSV has no
  `active` column, so its load never writes that field.

## Dependencies

- `l10n_mx_edi_extended` (enterprise): defines `l10n_mx_edi.tariff.fraction` and its catalog.

## Configuration

None.

## Gotchas

- The SAT Comercio Exterior catalog (`catComExt`) was last updated in 2024-05 and may not
  list the new codes yet, so a PAC can reject a CFDI that uses one until SAT updates it.
- When Odoo ships these codes in its own CSV, remove this module: otherwise the catalog
  ends up with duplicated fractions.
- The archive runs on every upgrade of this module (the `<function>` is not `noupdate`), so a
  code unarchived by hand is archived again the next time this module is updated.

## Tests

```bash
cd versions/18.0
.venv/bin/python odoo/odoo-bin -c config/<partner>.conf -d <test_db> \
    -i ktm_l10n_mx_tariff_fraction --test-enable \
    --test-tags /ktm_l10n_mx_tariff_fraction --stop-after-init
```

## License

LGPL-3, not the usual Kaitim OPL-1: the module lives in a public utilities repository and only
carries public DOF data. A paid OPL-1 module may depend on it; copying its files into one would
keep those files LGPL-3.
