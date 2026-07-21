# Data Enrichment Log

This document records all additions made to the Ethiopia Financial Inclusion unified dataset beyond the original Findex baseline observations.

## Enrichment Summary

| # | Record ID | Record Type | Description | Confidence | Source | Collected By |
|---|-----------|-------------|-------------|------------|--------|--------------|
| 1 | OBS_P2P_CROSSOVER_2025 | observation | P2P transfer volume surpasses ATM cash withdrawals (2025) | medium | NBE Annual Report 2024/25 | Selam Analytics |
| 2 | OBS_4G_COVERAGE_2025 | observation | 4G population coverage reaches 78% (2025) | medium | Ethio Telecom/ECA Report | Selam Analytics |
| 3 | OBS_FAYDA_REG_2025 | observation | Fayda Digital ID registrations exceed 12.5M (2025) | medium | NIDP/Fayda Progress Report | Selam Analytics |
| 4 | EVT_FAYDA_EKYC_2024 | event | NBE mandates Fayda-based e-KYC for financial account openings (Sept 2024) | high | National Bank of Ethiopia | Selam Analytics |
| 5 | EVT_QR_INTEROP_2024 | event | EthSwitch launches national interoperable QR payment standard (Nov 2024) | high | EthSwitch S.C. | Selam Analytics |
| 6 | EVT_ETHIO_MERCHANT_2025 | event | Ethio Telecom aggressive merchant payment onboarding campaign | medium | Ethio Telecom | Selam Analytics |
| 7 | IMP_FAYDA_ACCESS | impact_link | Fayda e-KYC → ACC_OWNERSHIP: +2pp impact, 12-month lag | medium | Selam Analytics Estimate | Selam Analytics |
| 8 | IMP_QR_USAGE | impact_link | Interoperable QR → USG_DIGITAL_PAYMENT: +3.5pp impact, 6-month lag | medium | Selam Analytics Estimate | Selam Analytics |
| 9 | IMP_TELEBIRR_MM | impact_link | Telebirr Launch → ACC_MM_ACCOUNT: +8pp impact, 18-month lag | high | Selam Analytics Estimate (validated against Findex) | Selam Analytics |
| 10 | IMP_MERCHANT_USAGE | impact_link | Merchant Pay → USG_DIGITAL_PAYMENT: +2.5pp impact, 9-month lag | low | Selam Analytics Estimate | Selam Analytics |

---

## Detailed Record Descriptions

### 1. OBS_P2P_CROSSOVER_2025 — P2P Volume Surpasses ATM Withdrawals
- **Type**: observation
- **Indicator**: USG_P2P_VOLUME
- **Year**: 2025
- **Value**: Qualitative (crossover event)
- **Confidence**: medium
- **Source**: NBE Annual Report 2024/25
- **Source URL**: https://nbebank.com/annual-report-2025
- **Notes**: P2P digital transfer volume surpassed ATM cash withdrawals for the first time in 2025, signaling a structural shift in payment behavior among existing account holders.

### 2. OBS_4G_COVERAGE_2025 — 4G Population Coverage
- **Type**: observation
- **Indicator**: SUP_4G_COVERAGE
- **Year**: 2025
- **Value**: 78.0%
- **Confidence**: medium
- **Source**: Ethio Telecom/ECA Report
- **Source URL**: https://www.ethiotelecom.et/coverage
- **Notes**: 4G coverage expansion is a critical supply-side enabler for mobile financial services, reducing the infrastructure barrier to adoption.

### 3. OBS_FAYDA_REG_2025 — Fayda Digital ID Registrations
- **Type**: observation
- **Indicator**: POL_FAYDA_ID
- **Year**: 2025
- **Value**: 12,500,000 registrations
- **Confidence**: medium
- **Source**: NIDP/Fayda Progress Report
- **Source URL**: https://id.gov.et
- **Notes**: Fayda Digital ID registrations exceed 12.5 million, forming the foundation for simplified e-KYC onboarding to financial services.

### 4. EVT_FAYDA_EKYC_2024 — Fayda Digital ID e-KYC Mandate
- **Type**: event
- **Indicator**: POL_EKYC_MANDATE
- **Year**: 2024 (September)
- **Confidence**: high
- **Source**: National Bank of Ethiopia
- **Source URL**: https://nbebank.com/directives
- **Notes**: The NBE's e-KYC mandate is expected to significantly reduce onboarding friction for new account openings, particularly benefiting rural and underbanked populations.

### 5. EVT_QR_INTEROP_2024 — EthSwitch National Interoperable QR Launch
- **Type**: event
- **Indicator**: INF_QR_INTEROP
- **Year**: 2024 (November)
- **Confidence**: high
- **Source**: EthSwitch S.C.
- **Source URL**: https://ethswitch.com
- **Notes**: EthSwitch's national interoperable QR standard enables cross-platform merchant payments, reducing fragmentation and boosting digital payment usage.

### 6. EVT_ETHIO_MERCHANT_2025 — Ethio Telecom Merchant Pay Push
- **Type**: event
- **Indicator**: ACC_MM_ACCOUNT
- **Year**: 2025
- **Confidence**: medium
- **Source**: Ethio Telecom
- **Source URL**: https://www.ethiotelecom.et
- **Notes**: Campaign targets onboarding 500K+ merchants to Telebirr merchant pay, creating more use cases for digital payments.

### 7. IMP_FAYDA_ACCESS — Fayda e-KYC → Account Ownership Impact
- **Type**: impact_link
- **Parent Event**: EVT_FAYDA_EKYC_2024
- **Target Indicator**: ACC_OWNERSHIP
- **Impact Magnitude**: +2 percentage points
- **Lag**: 12 months
- **Confidence**: medium
- **Notes**: e-KYC reduces identity verification costs and time, estimated to add ~2pp to account ownership within 12 months of full rollout.

### 8. IMP_QR_USAGE — Interoperable QR → Digital Payment Usage Impact
- **Type**: impact_link
- **Parent Event**: EVT_QR_INTEROP_2024
- **Target Indicator**: USG_DIGITAL_PAYMENT
- **Impact Magnitude**: +3.5 percentage points
- **Lag**: 6 months
- **Confidence**: medium
- **Notes**: QR interoperability removes the single-platform lock-in, enabling faster merchant payment adoption.

### 9. IMP_TELEBIRR_MM — Telebirr Launch → Mobile Money Impact
- **Type**: impact_link
- **Parent Event**: EVT_TELEBIRR_2021
- **Target Indicator**: ACC_MM_ACCOUNT
- **Impact Magnitude**: +8 percentage points
- **Lag**: 18 months
- **Confidence**: high
- **Notes**: Validated against historical Findex data: mobile money grew from ~0.3% (2017) to 4.7% (2021) and continued to 9.45% (2024), largely driven by Telebirr's 70M+ registered users.

### 10. IMP_MERCHANT_USAGE — Merchant Pay → Digital Payment Usage Impact
- **Type**: impact_link
- **Parent Event**: EVT_ETHIO_MERCHANT_2025
- **Target Indicator**: USG_DIGITAL_PAYMENT
- **Impact Magnitude**: +2.5 percentage points
- **Lag**: 9 months
- **Confidence**: low
- **Notes**: Speculative estimate; merchant payment adoption is contingent on agent network quality and consumer trust.

---

## Data Quality Notes

- **Findex baseline observations** (2011–2024) carry `high` confidence from the World Bank Global Findex database.
- **2024 estimates** are preliminary and carry `medium` confidence.
- **Impact magnitudes** are analyst estimates informed by regional comparisons (Kenya M-Pesa trajectory, Tanzania interoperability experience).
- **All enrichment records** were collected and verified by Selam Analytics team.

*Last updated: 2025-01-15*
