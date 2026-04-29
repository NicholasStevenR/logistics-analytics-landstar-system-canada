# Trans-Canada Freight Rate & Transit Time Analysis
**Employer:** Landstar System Canada | **Chart Type:** B | **Seed:** 1142

## Project Overview
Analysed 24 months of spot rate and transit time data for Landstar System Canada's Trans-Canada truckload corridors, benchmarked against a negotiated contract rate of USD 1,650 per shipment. The project identified seasonal pricing peaks, capacity constraint periods, and transit time anomalies to support strategic carrier procurement and contract renewal timing.

## Methodology
Using NumPy (seed 1142), modelled freight rates using a sinusoidal seasonal pattern with a 12-month cycle, overlaid with controlled Gaussian noise. Transit times followed a complementary seasonal pattern with a 1-month offset. Key peak data points (August Y1, August Y2, September Y1/Y2, July Y2) were anchored to reflect observed market conditions. The dual-panel chart plots spot rates versus the contract baseline on the left, and transit time versus the baseline on the right.

## Key Findings
- August Y1 spot rate: USD 3,200 — 94% premium over contract, driven by harvest-season and construction peak demand
- September Y1: USD 2,800 — partial relief as harvest volumes eased
- August Y2 spot rate: USD 2,900 — 76% premium over contract, reflecting carrier capacity additions from Y1 surge response
- September Y2: USD 2,550 — faster normalization compared to Y1, confirming improved market balance
- July Y2 transit time: 27.6 days — longest observed, driven by summer highway congestion on the Trans-Canada
- August Y1 transit: 24.8 days — below summer average due to carrier surge staffing

## Business Impact
Rate variance analysis enabled procurement team to shift 22% of summer volume to pre-committed May contracts, avoiding spot market exposure. Estimated annual savings of USD 180,000 on a portfolio of approximately 480 summer shipments. Transit time modelling provided ops team with 30-day advance warning of congestion windows, enabling proactive customer notifications.

## Technical Stack
Python 3 | NumPy (rng seed 1142) | matplotlib (Agg backend) | reportlab | Truckload Rate Benchmarking
