# NICO Tariff Fractions (`ktm_l10n_mx_tariff_fraction`)

Adds the tariff fractions (NICO) created by the SE amendment published in the DOF on
2026-11-24, on top of `l10n_mx_edi_extended`, and keeps the fractions it suppressed active
until SAT updates its catalog (see [SAT catalog lag](#sat-catalog-lag)).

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
| Kept active | 3917220301 | |
| Kept active | 3917400100 | |
| Kept active | 8609000100 | |
| Kept active | 9503000500 | |

The `uom_code` of each new row is the one the same fraction already has in Odoo's catalog.

## SAT catalog lag

The SAT Comercio Exterior catalog (`catComExt.xsd`, last modified 2024-05-14) still only
accepts the 4 previous codes and rejects the new ones (PAC error `CCE161`). Customs asks for
the new NICO while SAT accepts the old, so since 18.0.1.1.0 the 4 suppressed fractions are
reactivated and the 11 new ones stay active too. Nothing is deleted.

Once SAT updates `catComExt`, a later version of this module will archive the 4 previous
fractions again: replace `data/reactivate_previous_fractions.xml` with a `<function>` that
writes `{'active': False}` on the same 4 references.

## How it works

- `data/l10n_mx_edi.tariff.fraction.csv` creates the 11 records. The external IDs are
  namespaced to this module, so they never collide with the enterprise ones.
- `data/reactivate_previous_fractions.xml` writes `active = True` on the 4 suppressed codes
  (they were archived by 18.0.1.0.0). Nothing is deleted: invoices and products may reference them.
- Updating `l10n_mx_edi_extended` does not change their state. The enterprise CSV has no
  `active` column, so its load never writes that field.

## Dependencies

- `l10n_mx_edi_extended` (enterprise): defines `l10n_mx_edi.tariff.fraction` and its catalog.

## Configuration

None.

## Gotchas

- Until SAT updates `catComExt`, a PAC rejects a CFDI that uses a new code (`CCE161`); use the
  previous code for those invoices.
- When Odoo ships these codes in its own CSV, remove this module: otherwise the catalog
  ends up with duplicated fractions.
- The reactivation runs on every upgrade of this module (the `<function>` is not `noupdate`), so a
  code archived by hand is reactivated the next time this module is updated.
- Databases that installed 18.0.1.0.0 have the 4 codes archived; upgrading to 18.0.1.1.0
  reactivates them.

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
