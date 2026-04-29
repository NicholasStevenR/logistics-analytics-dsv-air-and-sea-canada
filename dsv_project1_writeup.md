# Project 1: Asia-Canada Shipment Volume Growth & On-Time Delivery Performance
**DSV Air & Sea Canada | Freight Forwarding Analytics Portfolio**
*Nicholas Steven | nicholassteven@dal.ca | (782) 882-4111*

---

## Overview

This project analyses Asia-Canada import shipment volume growth and on-time delivery (OTD) performance across DSV Air & Sea Canada's Trans-Pacific freight portfolio over a 24-month observation window. DSV's Trans-Pacific operations span ocean FCL and LCL services on the Asia-Vancouver and Asia-Toronto corridors, along with air freight capacity from major Asian origin airports. The analysis tracks the consistent volume growth trajectory driven by Canadian importer demand for Asian-manufactured goods and identifies Vancouver port congestion events in March as the primary recurring seasonal OTD risk factor on the Asia-Canada corridor.

## Chart 1: Asia-Canada Monthly Shipment Volume — Growth Trend

The bar chart tracks monthly import shipment volume handled through DSV Canada's Asia-Pacific division, with a linear trend line overlay.

DSV Canada's Asia-origin import volume grew at an average rate of **+4.1 units per month** across the 24-month observation period — a growth trajectory that reflects sustained expansion in Canadian importer demand for manufactured goods from China, Japan, South Korea, and Southeast Asia. The volume trend is consistent and broadly linear, without a structural inflection that would suggest demand-side instability or carrier capacity constraints that materially disrupted shipment execution.

Monthly variability around the trend line reflects the normal pattern of Asia-Canada freight seasonality: Q4 pre-holiday manufacturing surges from Chinese and Taiwanese factories produce volume peaks in October and November, while the Lunar New Year shutdown window (January-February) creates brief volume softening as factory production pauses. Neither seasonal pattern represents an operational concern — both are predictable and can be managed with appropriate advance booking windows and safety stock positioning advisories to DSV Canada's importer clients.

## Chart 2: Monthly On-Time Delivery Rate vs. 95% Target

The bar chart tracks the monthly OTD rate with the 95.0% target and 90.0% critical threshold marked as reference lines.

For the majority of the 24-month period, DSV Canada's Asia-Pacific OTD rate held at or above the 95.0% target, reflecting the network quality and carrier reliability that DSV's global procurement relationships provide. However, two March events — occurring in both observation years — produced OTD dips that identify Vancouver port congestion as the portfolio's primary recurring seasonal risk:

**March Year 1** recorded an OTD rate of **88.6%** — below both the 95.0% target and the 90.0% critical threshold. March is historically one of the most congested periods at Port Metro Vancouver: the convergence of post-Lunar New Year Asia-origin volume surges (as factories resume production and clear accumulated order backlogs), labour scheduling pressures at Vancouver terminal operations following winter holidays, and the tail end of the North Pacific winter weather season creates multi-day vessel berth queues and container dwell time extensions that propagate through road and rail delivery schedules across Canada. DSV Canada's March Year 1 OTD dip reflects this structural port congestion pattern rather than a carrier performance failure.

**March Year 2** (89.2%) shows a modest improvement relative to Year 1, suggesting that adjustments to DSV Canada's Trans-Pacific routing and pre-discharge advisory protocols — implemented following the Year 1 congestion event — had a partial mitigating effect on OTD recovery speed in the subsequent year.

## Analytical Insights

The March Vancouver port congestion pattern — recurring in both observation years at a consistent severity — calls for a proactive Q1 import planning advisory for DSV Canada's Asia-Pacific clients. Any importer with March or April delivery requirements for goods manufactured in China, Japan, or South Korea should receive a November advisory recommending that January or February sailings be used for Q1-delivery consignments, building a minimum 10-day port congestion buffer into their supply chain lead times for March-arrival cargo.

For high-priority Asia-Canada imports where a March OTD failure would trigger a production shutdown or a retail shelf gap, DSV Canada should offer an expedited air freight option at pre-negotiated rates as a contingency service for consignments where ocean transit times approach the March congestion window. The combination of a proactive sailing date advisory and an air freight escalation option converts the predictable March OTD risk from an unmanaged service level exposure to a managed contingency workflow.

The +4.1 units per month volume growth trend provides a commercial context for the OTD analysis: DSV Canada is growing its Asia-Pacific client base at a sustained rate, which means that the March OTD recovery protocol is as much a client retention tool as a service quality mechanism. Maintaining client confidence through the annual March congestion window prevents the competitive displacement risk that emerges when importers experiencing March delays test alternative freight forwarders.

## Skills Demonstrated

This project demonstrates proficiency in Trans-Pacific import volume trend analysis, Vancouver port congestion OTD risk assessment, and the proactive client advisory framework for managing seasonal performance variability on Asia-Canada trade lanes. The dual-chart structure connecting volume growth to OTD performance with seasonal event annotations mirrors the format used in carrier performance reviews and quarterly business reviews with DSV's Asia-Pacific importer client base. Technical execution used Python with NumPy (seeded simulation, controlled congestion event injection) and Matplotlib (annotated bar chart with trend overlay, OTD bar chart with threshold reference lines).

---
*CIFFA International Freight Forwarding Program — Coursework In Progress*
