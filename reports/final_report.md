# Forecasting Ethiopia’s Financial Inclusion (2025–2027): An Event-Augmented Scenario Analysis

**By Selam Analytics** | *10 Academy Week 11 Challenge Final Report*

---

![Findex Trajectory](figures/eda_findex_trajectory.png)

## Executive Summary

Ethiopia stands at a pivotal juncture in its financial sector evolution. Following landmark regulatory reforms (NBE Directive FIS/01/2020), the launch of Telebirr in 2021, and the entry of Safaricom's M-Pesa in 2023, mobile money account registrations have surged past **64 million**.

However, data from the World Bank Global Findex (2011–2024) reveals a paradoxical reality: overall account ownership among adults aged 15+ grew by only **+3 percentage points**—from 46% in 2021 to 49% in 2024.

This report presents an end-to-end forecasting system designed to project Ethiopia's financial inclusion indicators for **2025, 2026, and 2027**. By combining baseline Ordinary Least Squares (OLS) trend modeling with an **Event-Indicator Association Matrix** featuring S-curve lag decay propagation, we project that:

1. **Base Case Scenario**: Account ownership will reach **56.01% in 2025**, **59.34% in 2026**, and **62.37% in 2027**, enabling Ethiopia to achieve its **NFIS-II 60% national target by late 2026 / early 2027**.
2. **Optimistic Scenario**: Driven by accelerated Fayda digital ID e-KYC enforcement and national QR interoperability, account ownership could reach **64.66% by 2027**.
3. **Digital Payment Usage**: Projected to deepen rapidly from 35% in 2024 to **47.91% (Base Case)** by 2027, driven by merchant payment onboarding and P2P transfers surpassing ATM cash withdrawals.

---

## 1. Problem Statement & The "Divergence Paradox"

### The 64M Wallet Paradox
Between 2021 and 2024, Ethio Telecom reported over 40 million Telebirr users, while Safaricom Ethiopia rapidly scaled M-Pesa following its 2023 debut. Combined with commercial bank mobile wallets, total registered mobile accounts surpassed 64 million in a country of ~120 million people (~65 million adults).

Yet, preliminary World Bank Findex 2024 observations show account ownership rising from **46% to 49%** (+3pp). Why did tens of millions of new wallets translate into only a modest bump in national adult account ownership?

```
+-----------------------------------------------------------------------+
|                         THE DIVERGENCE PARADOX                         |
|                                                                       |
|   64M+ Mobile Money Wallets  <--->  +3pp Net Findex Account Growth    |
|   (Telebirr, M-Pesa, Banks)           (46% in 2021 -> 49% in 2024)    |
+-----------------------------------------------------------------------+
```

### Key Drivers of the Divergence:
1. **Account Duplication**: Existing bank account holders adopted Telebirr and M-Pesa, creating multiple wallets per individual without onboarding new unbanked citizens.
2. **High Wallet Dormancy**: Aggressive onboarding promotions created millions of inactive accounts that saw zero transactions after registration.
3. **KYC & Identity Bottlenecks**: Pre-Fayda paper ID requirements hindered rural and informal sector onboarding.
4. **Usage vs. Access Disconnect**: Usage (P2P transfers, merchant pay) deepened rapidly among urban, banked cohorts, while the unbanked rural population remained structurally excluded.

---

## 2. Gender Gap Dynamics

Financial inclusion growth in Ethiopia has not been gender-neutral. While male account ownership increased from 18% (2011) to 55% (2024), female ownership moved from 10% (2011) to 43% (2024).

![Gender Gap](figures/eda_gender_gap.png)

The gender gap widened from **8pp in 2011 to 12pp in 2017**, where it has remained plateaued through 2024. Mobile money expansion has disproportionately benefited urban male tech adopters, highlighting the urgent need for gender-targeted inclusion policies.

---

## 3. Data Enrichment & Architecture

To address data sparsity between triennial Findex waves, we built a **unified schema** containing 35 records across four core types: `observation`, `event`, `impact_link`, and `target`.

We enriched the dataset with 10 strategic data points:
- **Observations**: P2P volume crossover surpassing ATM cash withdrawals (2025), 4G population coverage reaching 78% (2025), Fayda Digital ID registrations exceeding 12.5M (2025).
- **Events**: NBE Fayda e-KYC Mandate (Sept 2024), EthSwitch National Interoperable QR Launch (Nov 2024), Ethio Telecom Merchant Pay Push (2025).
- **Impact Links**: Quantified event-to-indicator linkages with explicit lag months.

---

## 4. Event Impact Modeling

Market events do not immediately shift national survey indicators. We modeled impact propagation using an **S-Curve Lag Decay Function**:

$$\text{Impact}(t) = \text{Magnitude} \times \left(1 - e^{-\frac{t - \text{lag}}{\tau}}\right)$$

### Event-Indicator Association Matrix

![Event Impact Matrix](figures/event_impact_matrix.png)

| Market / Policy Event | Target Indicator | Impact Magnitude | Lag Duration |
|-----------------------|------------------|------------------|--------------|
| Fayda Digital ID e-KYC Mandate (2024) | `ACC_OWNERSHIP` | +2.0 pp | 12 months |
| EthSwitch Interoperable QR Launch (2024) | `USG_DIGITAL_PAYMENT` | +3.5 pp | 6 months |
| Telebirr Launch (2021) | `ACC_MM_ACCOUNT` | +8.0 pp | 18 months |
| Ethio Telecom Merchant Pay Push (2025) | `USG_DIGITAL_PAYMENT` | +2.5 pp | 9 months |

---

## 5. Forecast Results (2025–2027)

![Forecast Scenarios](figures/forecast_scenarios.png)

### 5.1 Account Ownership Forecast (`ACC_OWNERSHIP`)

*NFIS-II Benchmark: 60.0% Goal*

| Year | Baseline OLS | Event Impact | Base Case (95% CI) | Optimistic Scenario | Pessimistic Scenario | Target Status |
|------|--------------|--------------|-------------------|---------------------|----------------------|---------------|
| **2025** | 54.82% | +1.19pp | **56.01%** [50.09% – 61.93%] | 57.95% | 54.07% | On Track |
| **2026** | 57.66% | +1.68pp | **59.34%** [53.42% – 65.25%] | 61.49% | 57.19% | Target Achieved (Opt) |
| **2027** | 60.51% | +1.87pp | **62.37%** [56.46% – 68.29%] | 64.66% | 60.09% | **Target Achieved (Base)** |

### 5.2 Digital Payment Usage Forecast (`USG_DIGITAL_PAYMENT`)

| Year | Baseline OLS | Event Impact | Base Case (95% CI) | Optimistic Scenario | Pessimistic Scenario |
|------|--------------|--------------|-------------------|---------------------|----------------------|
| **2025** | 37.50% | +2.15pp | **39.65%** [36.71% – 42.59%] | 41.31% | 37.99% |
| **2026** | 40.00% | +4.49pp | **44.49%** [41.55% – 47.43%] | 46.82% | 42.17% |
| **2027** | 42.50% | +5.41pp | **47.91%** [44.97% – 50.85%] | 50.54% | 45.28% |

---

## 6. Actionable Policy Recommendations

### For the National Bank of Ethiopia (NBE):
1. **Mandate Fayda e-KYC Tiering**: Establish simplified, tiered e-KYC account opening rules linking Fayda digital ID to instant low-value mobile wallet activation.
2. **Promote QR Interoperability Compliance**: Enforce EthSwitch interoperable QR deployment across all commercial banks and mobile money operators to eliminate merchant payment fragmentation.
3. **Regularize Intermediate Surveys**: Supplement triennial Findex waves with bi-annual national digital payment tracking to reduce inter-wave uncertainty.

### For Development Financial Institutions (DFIs) & Mobile Operators:
1. **Target Rural Female Household Heads**: Launch customized financial literacy and micro-savings products tailored to women traders and agricultural cooperatives to close the persistent 12pp gender gap.
2. **Incentivize Active Wallet Usage**: Shift operator KPIs from account creation/registration to 30-day active transacting users (MAUs).

---

## 7. Interactive Dashboard Overview

We developed a multi-tab Streamlit interactive web dashboard (`dashboard/app.py`) allowing stakeholders to explore scenarios in real time:

- **Top KPI Bar**: Real-time display of 2024 baseline, 2027 projected access, digital usage rates, and P2P/ATM crossover metrics.
- **Interactive Controls**: Scenario selector (Base, Optimistic, Pessimistic) and confidence interval slider.
- **Dynamic Lag Simulator**: Interactive S-curve parameter tuning tool.
- **Export Utility**: One-click `.CSV` dataset and forecast report download.

To launch the dashboard locally:
```bash
streamlit run dashboard/app.py
```

---

*Report compiled autonomously by Selam Analytics Engineering Team.*
