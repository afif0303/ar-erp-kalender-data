# ar-erp-kalender-data

Calendar data for the AR ERP Seasonal Theme modules (`ar_erp_theme_kalender_*`, Odoo 17.0–20.0).
Installed modules download `v1/<country>.json` once a week and verify `v1/<country>.json.sig`
(Ed25519) before applying it. Files without a valid signature are ignored.

| File | Country |
|---|---|
| `v1/id.json` | Indonesia |
| `v1/my.json` | Malaysia |
| `v1/sg.json` | Singapore |
| `v1/bn.json` | Brunei |
| `v1/in.json` | India |

## Updating a date (e.g. a new or revised government decree)

1. Edit the entry in `v1/<country>.json` (`source`: `official` once the decree is published).
2. Sign it: `python3 tools/sign_data.py --key <private key> v1/<country>.json`
3. Commit both the `.json` and the `.json.sig`, then push.

Never commit the private key.
