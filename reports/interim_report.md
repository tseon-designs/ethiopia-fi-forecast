# Interim Report: Forecasting Financial Inclusion in Ethiopia (2025–2027)

**Selam Analytics | 10 Academy Week 11 Challenge**
**Date**: January 2025 | **Status**: Interim Submission

---

## Executive Summary

This interim report presents the initial findings from our analysis of Ethiopia's financial inclusion landscape using World Bank Global Findex data (2011–2024) and supplementary macroeconomic indicators. We identify five core insights, document the "Divergence Paradox," and outline our methodology for event-impact modeling and scenario-based forecasting.

---

## 1. Data Summary

### 1.1 Dataset Overview

| Metric | Value |
|--------|-------|
| Total records (enriched) | 35 |
| Observations | 23 |
| Events | 7 |
| Impact Links | 4 |
| Targets | 1 |
| Findex waves covered | 2011, 2014, 2017, 2021, 2024 |
| Enrichment records added | 10 |

### 1.2 Key Indicators Tracked

| Indicator | Latest Value (2024) | Source |
|-----------|-------------------|--------|
| Account Ownership (ACC_OWNERSHIP) | 49% | Findex 2024 (prelim) |
| Mobile Money Account (ACC_MM_ACCOUNT) | 9.45% | Findex 2024 (prelim) |
| Digital Payment Usage (USG_DIGITAL_PAYMENT) | 35% | Findex 2024 (prelim) |
| NFIS-II Target | 60% by 2030 | National Bank of Ethiopia |

### 1.3 Data Enrichment

We added 10 records to the baseline dataset:
- **3 observations**: P2P volume crossover (2025), 4G coverage at 78% (2025), Fayda ID registrations at 12.5M+ (2025).
- **3 events**: Fayda e-KYC mandate (Sept 2024), EthSwitch QR interoperability launch (Nov 2024), Ethio Telecom merchant pay push (2025).
- **4 impact links**: Quantified expected impacts on Access and Usage indicators with lag specifications.

Full enrichment details are documented in `data/processed/data_enrichment_log.md`.

---

## 2. Five Core Insights

### Insight 1: The Divergence Paradox

**Finding**: Despite an estimated 64M+ mobile money accounts (dominated by Telebirr's 70M+ registrations), Findex account ownership grew only **+3 percentage points** from 46% (2021) to 49% (2024).

**Explanation**:
- **Account duplication**: Users hold multiple accounts across Telebirr, M-Pesa, and bank apps.
- **Dormancy**: Many registrations are inactive — users signed up during promotional campaigns but do not transact regularly.
- **Rural literacy barriers**: Low digital literacy in rural areas limits active adoption despite registration.
- **KYC friction**: Pre-Fayda KYC requirements created onboarding bottlenecks for the unbanked.

![Findex Trajectory](figures/eda_findex_trajectory.png)

### Insight 2: The P2P vs. ATM Crossover

**Finding**: In 2025, person-to-person (P2P) digital transfer volume surpassed ATM cash withdrawals for the first time.

**Implication**: Usage is deepening among existing account holders faster than new Access is expanding. This signals that the _intensive margin_ (how much existing users transact digitally) is growing more rapidly than the _extensive margin_ (how many new users join).

### Insight 3: Persistent Gender Gap

**Finding**: The gender gap in account ownership has narrowed from 8pp (2011) to 12pp (2024), but remains structurally persistent.

| Year | Male | Female | Gap |
|------|------|--------|-----|
| 2011 | 18% | 10% | 8pp |
| 2014 | 28% | 17% | 11pp |
| 2017 | 41% | 29% | 12pp |
| 2021 | 52% | 40% | 12pp |
| 2024 | 55% | 43% | 12pp |

**Note**: While both male and female ownership have grown substantially, the gap has actually _widened_ since 2011, suggesting that mobile money adoption has disproportionately benefited male populations.

![Gender Gap](figures/eda_gender_gap.png)

### Insight 4: The Mobile Money Inflection Point

**Finding**: Mobile money ownership jumped from 0.3% (2017) to 4.7% (2021) to 9.45% (2024), driven by:
1. **NBE Directive FIS/01/2020**: Opened the market to non-bank operators.
2. **Telebirr launch** (May 2021): Leveraged Ethio Telecom's 70M+ subscriber base.
3. **M-Pesa entry** (Aug 2023): Introduced competition and expanded agent networks.

### Insight 5: Infrastructure Enablers Are Aligning

**Finding**: Three critical infrastructure developments converged in 2024-2025:
1. **4G coverage** reaching 78% of the population.
2. **Fayda Digital ID** e-KYC mandate reducing onboarding friction.
3. **EthSwitch QR interoperability** eliminating platform lock-in.

This convergence creates favorable conditions for accelerated inclusion growth in 2025-2027.

---

## 3. Event Timeline

![Event Timeline](figures/eda_event_timeline.png)

Key market events overlaid on inclusion indicators reveal a clear pattern: policy changes and product launches in year _t_ produce measurable Findex impacts in years _t+1_ to _t+3_, consistent with an S-curve adoption model with lag.

---

## 4. Data Limitations

| Limitation | Impact | Mitigation |
|-----------|--------|------------|
| Findex survey conducted every ~3 years | Missing inter-wave data points | Interpolation + event-based enrichment |
| 2024 Findex data is preliminary | Values may be revised | Conservative confidence intervals |
| No sub-national granularity | Cannot capture urban/rural differences | Aggregate analysis with qualitative context |
| Impact magnitudes are analyst estimates | Subject to bias | Cross-validation against regional comparators (Kenya, Tanzania) |
| P2P crossover is qualitative | Cannot quantify exact volumes | Directional evidence sufficient for modeling |

---

## 5. Methodology Preview

### 5.1 Event Impact Modeling (Phase 3)
We will build an **Event-Indicator Association Matrix** linking policy events to their expected impact on inclusion indicators using S-curve lag decay functions.

### 5.2 Forecasting Approach (Phase 4)
Three scenarios (Base, Optimistic, Pessimistic) using:
- **Baseline**: OLS trend regression on Findex trajectory.
- **Event-Augmented**: Baseline + cumulative event impacts.
- **Confidence Intervals**: 95% prediction intervals (plus/minus 1.96 * SE).

---

## 6. Next Steps

1. Complete event-impact association matrix construction.
2. Run scenario-based forecasts for 2025, 2026, and 2027.
3. Build interactive Streamlit dashboard.
4. Compile final report with policy recommendations.

---

*Prepared by Selam Analytics for 10 Academy Week 11 Challenge*
