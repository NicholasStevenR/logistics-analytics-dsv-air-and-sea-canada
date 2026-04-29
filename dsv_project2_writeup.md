# Project 2: CBSA Trade Compliance — PARS Accuracy & Documentation Error Rate
**DSV Air & Sea Canada | Freight Forwarding Analytics Portfolio**
*Nicholas Steven | nicholassteven@dal.ca | (782) 882-4111*

---

## Overview

This project analyses CBSA trade compliance performance across DSV Air & Sea Canada's import operations, tracking monthly Pre-Arrival Review System (PARS) accuracy rates and documentation error rates over a 24-month observation window. DSV Canada's high-volume Trans-Pacific and Trans-Atlantic import portfolio requires systematic eManifest compliance management: errors in ACI (Advance Commercial Information) or eManifest data create PARS rejections that delay cargo release, generate CBSA examination referrals, and produce administrative correction costs that compound across DSV's hundreds of weekly entries. The analysis identifies two compliance events — an ACI system transition in May Year 1 and CBSA enhanced examination targeting in November Year 2 — and evaluates the protocol responses that restored accuracy to target levels following each event.

## Chart 1: Monthly PARS Accuracy Rate vs. 95% Target

The line chart tracks monthly PARS accuracy across all DSV Canada import entries, with the 95.0% target and 90.0% critical threshold marked and the critical zone shaded.

For the majority of the 24-month window, DSV Canada's PARS accuracy held at or above 95.0% — reflecting the systematic quality controls that DSV's compliance team applies to ACI and eManifest data preparation. However, two events produced accuracy dips that required targeted protocol responses:

**May Year 1** recorded a PARS accuracy rate of **92.4%** — below the 95.0% target but above the 90.0% critical threshold. The May Year 1 dip was driven by a transition in CBSA's ACI system — specifically, updates to the cargo and conveyance reporting validation rules that required freight coordinators to adjust data entry procedures for carrier equipment identification and shipper reference number formats. During the first weeks of an ACI system update, entries prepared under the legacy format structure may fail new validation rules that were not applied to pre-transition test submissions, generating PARS rejections for technically correct data presented in an outdated format.

**November Year 2** produced a more challenging compliance period at **91.7%** accuracy with an error rate of **6.9%** — driven by CBSA's implementation of enhanced examination targeting criteria for Asia-origin freight at Vancouver and Toronto ports. Enhanced examination periods introduce additional HS code specificity requirements and stricter commodity description validation that go beyond standard eManifest filing expectations. The transition period before DSV Canada's compliance team has fully operationalised the enhanced requirements creates a window of elevated error frequency.

## Chart 2: Monthly Documentation Error Rate vs. 3.0% Target

The line chart tracks the monthly eManifest documentation error rate, with protocol intervention timelines annotated.

**Month 6 protocol intervention** (following the May Year 1 ACI transition): DSV Canada implemented a mandatory format validation checklist for all ACI submissions covering carrier equipment codes, shipper reference number formats, and commodity description field character requirements. A dual-operator review process was introduced for the first week of any future CBSA system update window, requiring a senior compliance specialist to verify all entries against updated validation requirements before transmission. Post-intervention, PARS accuracy returned to above 95.0% by Month 8 and remained within target through Month 22.

**Month 23 protocol intervention** (following the November Year 2 enhanced examination period): DSV Canada introduced a mandatory HS code four-digit chapter verification step for all Asia-origin entries, cross-referencing commodity descriptions against the CBSA Tariff Classification Reference for the specific sub-headings flagged under the enhanced examination criteria. This targeted intervention reduced error rates in subsequent months by addressing the specific classification field discrepancies that were driving the November Y2 rejection rate.

## Analytical Insights

The May Year 1 ACI transition event highlights a vulnerability common to all freight forwarders operating high-volume CBSA filing programmes: when CBSA updates ACI validation rules, the absence of a systematic change management protocol — including pre-update test submissions with the CBSA liaison and a mandatory post-update format review for all active entry templates — creates conditions where compliance accuracy degrades before the team identifies the source of the rejections. DSV Canada's Month 6 response addressed this gap, but the protocol should be proactively extended: CBSA's CARM (Assessment and Revenue Management) modernisation programme has produced multiple system updates since 2022, and each update represents a potential PARS accuracy risk if ACI templates are not reviewed and updated in advance.

The November Year 2 enhanced examination targeting illustrates that CBSA's enforcement posture toward Asia-origin freight is variable and subject to risk-assessment adjustments that are not always communicated to freight forwarders before taking effect. DSV Canada's compliance monitoring programme should include a quarterly review of CBSA's Customs Notice releases and Customs Tariff Memoranda for changes affecting Asia-origin commodity categories — particularly HS chapters frequently associated with under-valuation risk (Ch.61-62 apparel, Ch.64 footwear) or mis-description risk (Ch.84-85 electronics and machinery) — to provide advance warning of enhanced examination periods before they affect filing accuracy.

## Skills Demonstrated

This project demonstrates practical knowledge of CBSA ACI/eManifest compliance monitoring, PARS accuracy rate analysis, system transition change management, and the protocol response framework for enhanced examination periods. The dual-chart structure — monthly PARS accuracy alongside documentation error rate with intervention annotations — reflects the compliance performance dashboard format used in CBSA audit preparation and internal quality assurance reviews. Technical execution used Python with NumPy (seeded simulation, controlled compliance event injection) and Matplotlib (annotated accuracy line chart, error rate line chart with protocol intervention markers).

---
*CIFFA International Freight Forwarding Program — Coursework In Progress*
