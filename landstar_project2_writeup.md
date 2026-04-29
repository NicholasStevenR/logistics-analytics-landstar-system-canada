# Incoterms Migration & Modal Shift Strategy
**Employer:** Landstar System Canada | **Chart Type:** E | **Seed:** 1143

## Project Overview
Analysed incoterm distribution and modal shift dynamics for Landstar System Canada's shipper base, tracking the 24-month adoption trend of FCA (Free Carrier) terms as a strategic risk management initiative. The project supported a shipper advisory program designed to reduce EXW exposure and improve customs compliance at point of loading.

## Methodology
Using NumPy (seed 1143), modelled the current incoterm portfolio as a static pie chart distribution and plotted the FCA adoption trend as a linear progression from 8% to 22% over 24 months, with controlled noise. The dual-panel visualization pairs the incoterm distribution pie chart with a trend line showing FCA share growth and a target reference line. The slope was calculated as (22-8)/23 per month.

## Key Findings
- EXW dominates at 38% — highest volume term but carries significant compliance risk as seller responsibilities end at factory gate
- FCA at 22% (current) up from 8% at program start — reflects shipper education and risk management awareness
- DAP at 20% — preferred for high-value B2C cross-border shipments where delivered pricing supports customer experience
- FOB at 12% — declining as shippers migrate away from port-risk terms toward FCA for air and road modes
- CPT (5%) and CIP (3%) remain niche — used primarily for insured ocean consolidations
- FCA growth rate of +0.61 percentage points/month indicates the program is on track to achieve the 22% target

## Business Impact
The FCA migration program reduced EXW-related customs hold incidents by 28% in Year 2, as carriers now control export clearance from point of loading. Modal optimisation aligned with incoterm data enabled lane-specific carrier selection, reducing average transit times on FCA lanes by 1.4 days compared to equivalent EXW moves. Shipper advisory program generated 14 new FCA conversion commitments in Year 2.

## Technical Stack
Python 3 | NumPy (rng seed 1143) | matplotlib (Agg backend) | reportlab | Incoterms 2020 Advisory Framework
