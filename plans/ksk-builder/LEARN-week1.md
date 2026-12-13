# 💶 KSK application builder: learn week, part 1 (2026-12-09)

Amir picked option A from `plans/income-track3-build-sell-2026-11.md`. This is the first learning pass:
$0 API, web search + the official KSK site read as text. Nothing built, downloaded, bought or signed up for.

## TL;DR
- ✅ Still no self-serve KSK tool found (English or German). Only free guides and human help.
- ⚠️ The market is smaller than it looked: ~14,475 applications a year (2023, secondary source), and the insured total is SHRINKING (191,099 → 183,383, 2024 → 2026).
- ⚠️ Legal line: a fixed form-filler is OK by the Smartlaw ruling. A tool that tells a person "you qualify" may cross into legal advice. v1 must not give verdicts.
- ⚠️ Speed: this earns through SEO, so first money is months away. Amir said on 11-28 that speed now beats owning the asset.
- Decision for Amir is at the end.

---

## 1. 📋 How the KSK application works (facts)
| Fact | Source |
|---|---|
| Step 1: a short web form on the KSK site, then the KSK posts you the forms (or you download them) | [KSK Anmeldung](https://www.kuenstlersozialkasse.de/kuenstler-und-publizisten/anmeldung) |
| The signed forms go back **by post only**. Emailed forms are not processed | same page |
| Forms: the "Fragebogen zur Prüfung der Versicherungspflicht" (PDF) + a package of Anlagen and filling notes (PDF) | same page |
| A guide describes it as a 29-section questionnaire (personal data, bank details, proof of work) | [Settle in Berlin](https://www.settle-in-berlin.com/health-insurance-germany/ksk-insurance-guide-germany-english/) |
| Another guide says 16 pages in 2026, asking for the exact activity, side jobs, start date and expected income (sets the first-year contribution) | [Randstad](https://www.randstad.de/freelance/ratgeber/kuenstlersozialkasse/) |
| Later steps (income forecast, proof requests, end of the starter phase) are online via BundID (eID or ELSTER). Username + password alone is not accepted | [KSK Formulare](https://www.kuenstlersozialkasse.de/service-und-medien/formulare) |
| Language: forms are German only. The official site has one short English overview PDF | KSK Anmeldung page |
| Income floor: 3,900 EUR/year profit. Starters (first 3 years) are exempt from the floor | [finanzleser](https://www.finanzleser.de/versicherungen/krankenversicherung/kuenstlersozialkasse) |
| Insurance starts on the day the application arrives. Processing 3-6 months (guide; other guides say 6-12 weeks or 6-9 months) | Bayernportal (state portal, search result) |
| Free of charge | [Bremen service portal](https://www.service.bremen.de/dienstleistungen/sozialversicherung-fuer-kuenstlerisch-oder-publizistisch-selbstaendig-taetige-personen-anmelden-193390) |
| Rejections: 3,362 of 14,475 in 2023 (23.2%); many for missing information even after a reminder (ratgeber source, not the KSK; exact page not pinned, also in `income-500-options-2026-11-05.md` Offer 5) | ratgeber |
| Content rejections happen too, e.g. a singer whose work was judged social-therapeutic, not art | [test.de](https://www.test.de/Kuenstlersozialkasse-Kreative-gut-versichert-1164806-5980699/) |
| Appeal (Widerspruch): 1 month, free | Bayernportal (state portal, search result) |
| Insured on 1 Jan: 2024 = 191,099 · 2025 = 186,592 · 2026 = 183,383 (music 50,588) | [KSK in Zahlen](https://www.kuenstlersozialkasse.de/service-und-medien/ksk-in-zahlen) |

What this means for a product (my reading):
- The tool's output = the German Fragebogen filled in, ready to print, sign and post, plus a checklist of proofs.
- The pain is real: German-only forms, a long questionnaire, and 1 in 4 rejected, often for missing information. That is exactly what a guided form fixes.
- Follow-on products for the same user: starter-phase end check, yearly income forecast, Widerspruch letter (⚠️ the last one is the riskiest legally, see 2).

## 2. ⚖️ The legal line (RDG)
- § 2 RDG: legal advice = work "in a concrete matter of someone else" that needs "a legal check of the single case" ([Kammergericht Berlin](https://www.berlin.de/gerichte/kammergericht/das-gericht/rechtsdienstleistungsgesetz/)).
- BGH Smartlaw (I ZR 113/20, 2021): a document generator built on typical cases is allowed, "like a form handbook" ([LTO](https://www.lto.de/recht/juristen/b/bgh-urteil-izr11320-vertragsgenerator-smartlaw-keine-unzulaessige-rechtsdienstleistung-rak-hamburg-rdg-legal-tech)).
- Open reform: a 2026 lobby-register entry aims to clarify that AI-supported systems are not unauthorized legal advice; status not checked ([Lobbyregister](https://www.lobbyregister.bundestag.de/media/b8/85/758545/Lobbyregister-Regelungsvorhaben-Detailansicht-RV0025039-2026-06-15_12-10-20.pdf)).
- No source found on tools for social-insurance applications specifically.

Safe shape for v1 (hypothesis, not legal advice):
- ✅ Explain each question in English, show the KSK's own criteria, fill the German form from the user's answers, checklist of proofs.
- ❌ No "you qualify / you don't" verdict on the person's case. No AI-written Widerspruch for their letter.
- Before launch: one paid check by a German lawyer (IT/Legal Tech). Cost not checked.

## 3. 📈 Demand and rivals
| Item | Finding |
|---|---|
| Paid tools | None found (English or German), incl. Kontist / Accountable / Feather / Sorted |
| Paid templates | None found on Gumroad / Etsy / Payhip |
| Human help | Agencies in Berlin "for a few hundred euros" ([All About Berlin](https://allaboutberlin.com/guides/ksk-kuenstlersozialkasse)); Feather refers to a partner |
| Free content (= rivals for traffic) | All About Berlin, Settle in Berlin, Feather, Accountable, BBK Berlin English FAQ ([BBK](https://www.bbk-berlin.de/en/faqs-for-artists/kunstlersozialkasse-ksk)), remoteworkeurope. Crowding for content: -1 |
| Search volume | ❓ Not found in public pages. Needs Amir's own keyword tool |

Market math (hypothesis):
- ~14,475 applicants a year ≈ 1,200 a month, all languages.
- English-only tool: share of English speakers unknown. If 10%, that's ~120 a month. 15 sales would then be 1 in 8 of all of them: too high.
- German + English tool: 15 sales a month = ~1.3% of all applicants. More realistic, but German SEO is the more crowded side.
- Price idea 29-39 EUR (vs a few hundred for an agency). Not tested.

## 4. 🔢 Rescore after this week (same scale as 11-17)
| Learn | Build | No clients | Proof | Crowd | Total | vs 11-17 |
|---|---|---|---|---|---|---|
| 1 | 2 | 2 | 1 | -1 | **5** | was 6: free English guides are strong traffic rivals; market shrinking |

## 5. ❓ Still unknown (rest of the learn week)
1. Search volume for "KSK application English", "Künstlersozialkasse Antrag", "KSK Fragebogen ausfüllen" (Amir's keyword tool).
2. The real Fragebogen: fields, page count, whether the PDF is fillable. Needs the official PDF (1.06 MB) + Anlagen package (831 KB) from kuenstlersozialkasse.de. ⚠️ A download needs Amir's yes.
3. Share of non-German applicants (no public number found).
4. Lawyer cost for the RDG check.
