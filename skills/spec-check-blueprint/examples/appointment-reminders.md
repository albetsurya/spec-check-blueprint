# Worked example: dental appointment-reminder preview

Synthetic example, not a tested product. An operator previews and copies a reminder; no real patient data, accounts, database or automatic delivery. Record those exclusions in PRD, architecture, the data design and release plan instead of pretending each is a new subsystem. Core docs may use a justified N/A; no fake backup or SSO evidence is expected.

## Spec Check and traceability

| Point | Example |
| --- | --- |
| Tujuan | Clinic staff can preview a correct reminder before copying it. |
| Batasan | Local transient form, Indonesian, no storage or messaging. |
| Kasus gagal | Missing time disables Copy; write-denied clipboard still offers manual selection. |
| Contoh input dan output | Demo, 20 December 2026 at 09.00 WIB → “Halo Demo, pengingat janji temu Anda 20 Desember 2026 pukul 09.00 WIB.” Missing time → “Isi jam janji temu.” |
| Cara mengetes selesai | Run AC-01–03 on the preview with synthetic inputs. No real patient or chat account. |

| ID | Requirement | Verification | Phase |
| --- | --- | --- | --- |
| R-01 | Preview valid date/time; reject missing time | AC-01 valid exact preview; AC-02 missing time shows error and disables copy | P-01 |
| R-02 | Copy or manually select the valid text | AC-03 test scoped browser permission denied, then verify manual selection; separately verify successful copy in the same check | P-02 after P-01 |

G1: PENDING product review at this doc revision. AC-01–03: NOT RUN. G2/G3: PENDING. First action: confirm locale/timezone and exact fallback behavior; then authorize P-01. No launch evidence is implied.
