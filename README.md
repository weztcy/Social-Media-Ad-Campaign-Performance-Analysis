# Social Media Ad Campaign Performance Analysis

![Project Banner](screenshots/banner.webp)

![Project Type](https://img.shields.io/badge/Project_Type-Hybrid_Analytics-blue)
![Primary Language](https://img.shields.io/badge/Primary_Language-Python_%7C_DAX_%7C_M-blue)
![Analytics Tools](https://img.shields.io/badge/Analytics_Tools-Power_BI_%7C_SciPy-orange)
![Data Processing](https://img.shields.io/badge/Data_Processing-Pandas_%7C_Power_Query-informational)
![Visualization Tools](https://img.shields.io/badge/Visualization_Tools-Power_BI_Charts_%7C_Canva-purple)
![Dashboard Platform](https://img.shields.io/badge/Dashboard_Platform-Power_BI_Desktop-orange)
![Dataset Format](https://img.shields.io/badge/Dataset_Format-CSV_%2F_SQLite-green)
![Project Status](https://img.shields.io/badge/Project_Status-Completed-success)
![Project Year](https://img.shields.io/badge/Project_Year-2026-blue)
![License](https://img.shields.io/badge/License-MIT-yellow)

## Project Overview

This project delivers an end-to-end performance audit and executive analytics solution for a multi-platform paid social media advertising portfolio spanning 50 campaigns, 200 ads, 9,950 unique users, and 400,000 interaction events across Facebook and Instagram. By combining reproducible Python profiling, statistical hypothesis testing, and a Star Schema Power BI dark-mode dashboard, the analysis uncovers budget allocation inefficiencies, creative format conversion patterns, audience targeting leakage, and geographic conversion disparities to guide data-driven media budget optimization.

## Business Understanding

Despite committing a total budget of **2,535,923.78** budget units across 50 campaigns in 10 countries, marketing leadership lacked unified visibility into how campaign spend translates into awareness, traffic, social engagement, and purchase conversions. Early operational indicators suggested uneven cost-per-acquisition (`CPA`) across campaigns and potential misalignment between planned campaign parameters and actual ad delivery.

- **Portfolio Funnel Visibility:** Quantify end-to-end funnel progression (`Impression` → `Click` → `Engagement` → `Purchase`) and baseline efficiency metrics (`CTR`, `CVR`, `Engagement Rate`, `CPC`, `CPA`, `CPM`).
- **Budget Efficiency Audit:** Determine whether higher campaign budgets (`total_budget`) and longer campaign durations (`duration_days`) proportionally increase conversions or inflate `CPA`, and identify idle budgets on campaigns with zero active ads.
- **Platform & Creative Format Evaluation:** Compare Facebook versus Instagram and creative formats (`Stories`, `Carousel`, `Image`, `Video`) across click-through and post-click conversion performance.
- **Targeting Alignment Diagnostics:** Measure the proportion of ad events reaching audiences matching all target criteria (`gender`, `age_group`, and `interests`) versus off-target impressions.
- **Geographic & Temporal Stability:** Assess whether purchase conversion rates vary significantly across the 10 target countries, days of the week, or times of day.

## Dataset & Data Sources

The analytical dataset originates from four relational CSV files and an identically structured SQLite database (`ad_campaign_db.sqlite`), verified for 100% schema and value parity via `scripts/01_profile_data.py`. Following quality assessment and deduplication, cleaned Star Schema tables (`*_clean.csv` and `dim_date.csv`) were produced for Python statistical analysis and Power BI modeling; note that `dataset/ad_events_clean.csv` (>50 MB) is excluded from Git tracking via `.gitignore` and is regenerated locally by running `scripts/02_clean_and_transform.py`.

| Dataset | Source | Period | Rows | Columns | Format |
| :--- | :--- | :--- | ---: | ---: | :--- |
| `campaigns.csv` / `campaigns_clean.csv` | Raw / Cleaned Campaign Master | 2025-02-13 to 2025-10-12 | 50 | 6 / 10 | CSV |
| `ads.csv` / `ads_clean.csv` | Raw / Cleaned Ad Creative Master | 2025-02-13 to 2025-10-12 | 200 | 7 / 11 | CSV |
| `users.csv` / `users_clean.csv` | Raw / Deduplicated User Master | Static Snapshot | 10,000 / 9,950 | 7 / 10 | CSV |
| `ad_events.csv` / `ad_events_clean.csv` | Raw / Enriched Interaction Log | 2025-05-07 to 2025-08-06 | 400,000 | 7 / 26 | CSV |
| `dim_date.csv` | Generated Calendar Dimension | 2025-05-07 to 2025-08-06 | 92 | 9 | CSV |
| `ad_campaign_db.sqlite` | Relational Source Database | 2025-02-13 to 2025-10-12 | 410,250 (4 tables) | — | SQLite |

## Tech Stack

| Category | Technology | Purpose |
| :--- | :--- | :--- |
| **Programming & Profiling** | Python (`pandas`, `numpy`, `sqlite3`) | Automated SQLite-to-CSV parity verification, profiling, deduplication, and Star Schema preparation |
| **Statistical Analysis** | SciPy (`scipy.stats`) | Pearson & Spearman correlation tests, Chi-Square independence tests, and Cramér's V effect size |
| **Business Intelligence** | Power BI Desktop (`PBIP` / `TMDL` / `BIM`) | Interactive 16:9 dark-mode executive dashboard, semantic modeling, and cross-filtering |
| **Data Modeling & Query** | Power Query M & DAX | Culture-invariant CSV ingestion (`en-US`), Star Schema relationships, and dynamic KPI measures |
| **Presentation & Reporting** | Canva & PowerPoint (`.pptx`) | 15-slide executive presentation deck (`1920 × 1080` dark-mode visual storytelling) |

## Analytical Workflow

All ten analytical stages are completed and documented in detail within the `reports/` directory.

| No. | Workflow | Status | Documentation |
| :---: | :--- | :--- | :--- |
| 1 | Business Understanding | Mandatory (Completed) | [01. Business Understanding.md](reports/01.%20Business%20Understanding.md) |
| 2 | Data Understanding & Inspection | Mandatory (Completed) | [02. Data Understanding.md](reports/02.%20Data%20Understanding.md) |
| 3 | Data Profiling & Quality Assessment | Mandatory (Completed) | [03. Data Profiling & Quality Assessment.md](reports/03.%20Data%20Profiling%20%26%20Quality%20Assessment.md) |
| 4 | Data Cleaning | Conditional (Performed) | [04. Data Cleaning.md](reports/04.%20Data%20Cleaning.md) |
| 5 | Data Transformation & Preparation | Conditional (Performed) | [05. Data Transformation.md](reports/05.%20Data%20Transformation.md) |
| 6 | Exploratory Data Analysis (EDA) | Mandatory (Completed) | [06. Exploratory Data Analysis.md](reports/06.%20Exploratory%20Data%20Analysis.md) |
| 7 | Statistical Analysis | Conditional (Performed) | [07. Data Analysis.md](reports/07.%20Data%20Analysis.md) |
| 8 | Data Visualization | Mandatory (Completed) | [08. Data Visualization.md](reports/08.%20Data%20Visualization.md) |
| 9 | Insight Generation & Interpretation | Mandatory (Completed) | [09. Business Insights & Recommendations.md](reports/09.%20Business%20Insights%20%26%20Recommendations.md) |
| 10 | Reporting & Business Recommendation | Mandatory (Completed) | [10. Data Analysis Presentation.md](reports/10.%20Data%20Analysis%20Presentation.md) |

## Data Cleaning

Although all four raw tables achieved 100% completeness with zero null or blank values and zero orphan foreign keys, quality profiling revealed structural anomalies requiring targeted remediation without modifying raw source files.

| Issue ID | Table(s) | Anomaly Identified | Scope Impacted | Resolution Applied |
| :--- | :--- | :--- | :--- | :--- |
| **DQ-01** | `users.csv` | Primary key collisions on 5-character hex `user_id` | 50 IDs / 100 rows (3,967 events; 0.99%) | Deduplicated keeping first occurrence (`9,950` rows) and flagged via `is_user_id_collision` |
| **DQ-02** | `ad_events.csv` vs `campaigns.csv` | Event timestamps falling outside parent `[start_date, end_date]` | 222,527 events (55.63%) | Retained all 400,000 events and added boolean flag `is_within_campaign_window` |
| **DQ-03** | `campaigns.csv` vs `ads.csv` | Budgeted campaigns with 0 associated ads and 0 events | 2 campaigns (`152,872.18` budget; 6.03%) | Separated via `has_ads` flag (`Campaign_16_Winter`, `Campaign_43_Winter`) for accurate active `CPA`/`CPC` |
| **DQ-04** | All CSV tables | Potential whitespace and locale-dependent numeric parsing | All string, date, and float fields | Applied `.str.strip()`, ISO date formatting, and explicit `"en-US"` typing in Power Query |

1. Preserve all raw CSVs and `ad_campaign_db.sqlite` in read-only state and write outputs strictly to `*_clean.csv`.
2. Deduplicate `users.csv` on `user_id` so the Power BI `1:*` relationship operates without many-to-many inflation (sensitivity check confirmed collided IDs exhibit virtually identical `CTR` of `12.44%` vs `11.79%`).
3. Preserve all 400,000 interaction events while exposing `is_within_campaign_window` (`177,473` in-window vs `222,527` out-of-window) for transparent auditability.
4. Separate idle campaigns (`has_ads = False`) from active campaigns (`has_ads = True`, `n = 48`) when calculating effective unit costs (`CPC (Aktif)` and `CPA (Aktif)`).

## Data Transformation & Preparation

Raw records were enriched into a clean Star Schema ready for both Python statistical modeling and Power BI DAX evaluation.

| Table | Derived Features | Transformation Logic | Analytical Purpose |
| :--- | :--- | :--- | :--- |
| `campaigns_clean.csv` | `daily_budget`, `campaign_theme`, `ad_count`, `has_ads` | `total_budget / duration_days`; theme token extraction; ad count join | Compare daily spend intensity and isolate zero-delivery campaigns |
| `ads_clean.csv` | `target_interest_count`, `primary_target_interest`, `is_broad_gender`, `is_broad_age` | Tokenized `target_interests`; flags for `"All"` targeting | Measure targeting breadth across creatives |
| `users_clean.csv` | `is_user_id_collision`, `interest_count`, `primary_interest` | Collision indicator and normalized lowercase interest tokens | Enable safe `1:*` joins and interest segmentation |
| `ad_events_clean.csv` | `event_date`, `event_week_start`, `event_category`, `is_*`, `targeting_*_match` | Temporal extraction, binary funnel flags, multi-attribute target matching | Accelerate DAX aggregations and audit `targeting_full_match` |
| `dim_date.csv` | `date`, `year`, `month_num`, `month_name`, `day_of_week`, `is_weekend`, `week_start` | Contiguous 92-day calendar table (`2025-05-07` to `2025-08-06`) | Standardize weekly and daily time-series slicing |

1. Normalize `ads.target_interests` and `users.interests` tokens to lowercase trimmed strings before computing set intersections.
2. Map all six `event_type` values into four standardized funnel stages (`Awareness`, `Traffic`, `Engagement`, `Conversion`) alongside binary indicator columns (`is_impression` through `is_purchase`).
3. Compute `targeting_full_match` requiring simultaneous matches across gender (`62.56%`), age group (`44.99%`), and at least one shared interest (`22.21%`), yielding `6.15%` full-match events (`24,608`) versus `93.85%` off-target events (`375,392`).
4. Load cleaned tables into Power BI using `Csv.Document(..., [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv])` and `"en-US"` locale conversion.

## Statistical Analysis

Formal hypothesis testing and campaign-level correlation analyses were executed in `scripts/03_eda_and_analysis.py` using `scipy.stats` across all 48 active campaigns (`Pearson` / `Spearman`) and 400,000 event records (`Chi-Square` independence tests and `Cramér's V`).

| Statistical Test | Variables / Pair | Statistic | $p$-value | Effect Size / Interpretation |
| :--- | :--- | ---: | ---: | :--- |
| **Spearman Rank Correlation** ($n = 48$) | `total_budget` vs `purchases` | $\rho = 0.0413$ | $0.7806$ | No monotonic relationship between spend and conversions |
| **Spearman Rank Correlation** ($n = 48$) | `total_budget` vs `CPA` | $\rho = 0.6699$ | $< 0.0001$ | Strong positive correlation; larger budgets drive higher `CPA` |
| **Pearson Correlation** ($n = 48$) | `ad_count` vs `impressions` | $r = 0.9997$ | $< 0.0001$ | Near-deterministic linear control (~2,000 events per ad) |
| **Pearson Correlation** ($n = 48$) | `ad_count` vs `purchases` | $r = 0.9350$ | $< 0.0001$ | Conversion volume tracks creative slot count rather than budget |
| **Chi-Square Independence** | `country` vs `is_purchase` | $\chi^2 = 22.4948$ (df = 9) | $0.0074$ | Statistically significant geographic variation ($V = 0.0081$) |
| **Chi-Square Independence** | `ad_platform` vs `is_purchase` | $\chi^2 = 2.1194$ (df = 1) | $0.1454$ | Not statistically significant ($V = 0.0025$) |
| **Chi-Square Independence** | `ad_type` vs `is_purchase` | $\chi^2 = 4.3175$ (df = 3) | $0.2292$ | Not statistically significant ($V = 0.0036$) |
| **Chi-Square Independence** | `targeting_full_match` vs `is_purchase` | $\chi^2 = 0.1591$ (df = 1) | $0.6900$ | Not statistically significant ($V = 0.0007$) |

```python
# Excerpt from scripts/03_eda_and_analysis.py: Campaign correlation & Chi-Square independence
r_p, p_p = stats.pearsonr(valid[xcol], valid[ycol])
r_s, p_s = stats.spearmanr(valid[xcol], valid[ycol])

ct = pd.crosstab(df[group_col], df[target_col])
chi2, p, dof, _ = stats.chi2_contingency(ct)
cramers_v = float(np.sqrt(chi2 / (ct.to_numpy().sum() * (min(ct.shape) - 1))))
```

## Data Dictionary

Core schema attributes across the cleaned analytical Star Schema tables (`dataset/*_clean.csv` and `dataset/dim_date.csv`):

| Table | Column | Data Type | Description |
| :--- | :--- | :--- | :--- |
| `campaigns_clean` | `campaign_id` | Integer | Unique campaign identifier (1–50, primary key) |
| `campaigns_clean` | `total_budget` / `daily_budget` | Decimal | Total campaign budget and daily budget (`total_budget / duration_days`) |
| `campaigns_clean` | `ad_count` / `has_ads` | Integer / Boolean | Number of active ads under the campaign and active-delivery flag |
| `ads_clean` | `ad_id` | Integer | Unique creative ad identifier (1–200, primary key) |
| `ads_clean` | `ad_platform` / `ad_type` | Text | Delivery platform (`Facebook`, `Instagram`) and format (`Stories`, `Carousel`, `Image`, `Video`) |
| `ads_clean` | `target_gender` / `target_age_group` / `target_interests` | Text | Configured audience targeting criteria (`All` denotes broad targeting) |
| `users_clean` | `user_id` | Text | Deduplicated 5-character hexadecimal user key (`9,950` unique rows) |
| `users_clean` | `country` / `age_group` / `user_gender` | Text | User country (10 markets), standardized age band, and gender |
| `ad_events_clean` | `event_id` / `event_type` / `event_category` | Integer / Text | Interaction ID (1–400,000), raw action, and funnel stage (`Awareness` to `Conversion`) |
| `ad_events_clean` | `targeting_full_match` | Boolean | `True` when user matches gender, age group, and $\ge 1$ target interest simultaneously |
| `dim_date` | `date` / `week_start` / `is_weekend` | Date / Boolean | Calendar date (`2025-05-07` to `2025-08-06`), Monday week-start, and weekend flag |

## Data Pipeline & ETL

The project implements a two-tier analytical pipeline in which Python scripts execute data validation, deduplication, feature engineering, and statistical testing, exporting Star Schema CSVs consumed by Power Query M and DAX inside the Power BI semantic model.

```mermaid
flowchart LR
    A["Raw Sources<br/>CSV + ad_campaign_db.sqlite"] --> B["01_profile_data.py<br/>Parity, Nulls, PK & Window Audit"]
    B --> C["02_clean_and_transform.py<br/>Dedup users, Flags, Targeting Match"]
    C --> D["Cleaned Star Schema<br/>*_clean.csv + dim_date.csv"]
    D --> E["03_eda_and_analysis.py<br/>Funnel KPIs, Correlations, Chi-Square"]
    D --> F["Power BI Desktop (.pbip)<br/>Power Query M + DAX Model"]
    E --> G["analysis_summary.json<br/>Verified Metrics & Insights"]
    F --> H["Executive Dashboard<br/>16:9 Dark-Mode Export"]
    G --> I["15-Slide Presentation<br/>Canva / PPTX Deck"]
```

## Dashboard

The single-page 16:9 dark-mode Power BI executive dashboard (`1920 × 1080` px) provides performance marketing leaders and media buyers with consolidated visibility into portfolio funnel health, budget-to-creative efficiency anomalies, creative format performance, targeting leakage, and country-level conversion rates.

![Power BI Executive Dashboard](dashboard/exports/dashboard_power_bi_16x9.png)

Designed on a `#0B1120` dark canvas with semantic accent colors, the layout places the project title banner and three global dropdown slicers along the top row, followed by six horizontal KPI summary cards. The middle analytical band pairs a weekly Impressions-versus-Purchases combo chart, an Ad Format performance combo chart, and a Campaign Budget-versus-Purchases scatter plot (bubble size encoded by active ad count), while the bottom band integrates platform contribution, targeting alignment donut (`93.85%` off-target), country purchase rankings, a sortable campaign efficiency table, and an executive insights panel.

**Key Performance Indicators (KPIs):**
- **Total Impressions (`339,812` / `340K`):** Total ad views delivered across 48 active campaigns and 200 creative units.
- **CTR (`11.79%`):** Click-through ratio calculated as `Total Clicks (40,079) / Total Impressions (339,812)`.
- **Total Purchases (`2,031`):** Aggregate purchase conversions recorded across the 92-day event window.
- **CVR Click to Purchase (`5.07%`):** Post-click purchase conversion efficiency (`2,031 / 40,079`), alongside `0.60%` impression-to-purchase conversion.
- **Engagement Rate (`5.32%`):** Social interaction ratio combining `Like` (`12,013`), `Comment` (`4,108`), and `Share` (`1,957`) over impressions (`18,078 / 339,812`).
- **CPA Active (`1,173.34`):** Effective cost per acquisition computed exclusively across the 48 active campaigns (`2,383,051.60` active budget / `2,031` purchases; overall portfolio `CPA` including idle spend is `1,248.61`).

**Interactive Features & Slicers:**
- **Platform Iklan Slicer:** Global dropdown filter isolating `Facebook` (`127` ads) and `Instagram` (`73` ads) performance across every chart and KPI card.
- **Format Iklan Slicer:** Creative format selector filtering across `Stories`, `Carousel`, `Image`, and `Video`.
- **Negara Audiens Slicer:** Geographic filter covering all 10 user countries (`United States`, `United Kingdom`, `Canada`, `India`, `Germany`, `Australia`, `Brazil`, `Mexico`, `Japan`, `France`).
- **Cross-Visual Filtering:** Bidirectional Star Schema (`1:*`) interactions enabling drill-down from any country, format, platform, or campaign row into all companion visuals.

**Deliverable & Access Links:**
- **Power BI Project Entry Point:** [SocialMediaAdPerformance.pbip](dashboard/power_bi/SocialMediaAdPerformance.pbip)
- **Semantic Model Definition:** [model.bim](dashboard/power_bi/SocialMediaAdPerformance.SemanticModel/model.bim)
- **Report Definition:** [report.json](dashboard/power_bi/SocialMediaAdPerformance.Report/definition/report.json)
- **DAX & Power Query Reference:** [dax_and_powerquery_reference.md](scripts/dax_and_powerquery_reference.md)

## Data Visualizations

Analytical findings, statistical tests, and strategic recommendations are presented sequentially across 15 dark-mode visual slides (`Slide 01` through `Slide 15`) exported from the accompanying executive presentation deck:

### Slide 01 — Cover Slide: Social Media Ad Campaign Performance Analysis

![Slide 01 — Cover Slide](screenshots/Slide%2001.webp)

The opening cover slide establishes the project identity, analysis period (`2025`), and authorship attribution against a dark-mode data network backdrop. It sets the visual theme carried consistently across the remaining fourteen analytical and executive recommendation slides.

### Slide 02 — Executive Summary

![Slide 02 — Executive Summary](screenshots/Slide%2002.webp)

The executive summary distills the portfolio audit into four high-impact KPI cards covering `400K` analyzed events, `50` campaigns across `200` ads, weak budget-to-result correlation, and measurable targeting leakage. It frames the core strategic takeaway to shift media allocation away from raw campaign budget size toward creative units that demonstrate verified efficiency and audience relevance.

### Slide 03 — Business Context & Problem Statement

![Slide 03 — Business Context & Problem Statement](screenshots/Slide%2003.webp)

This process diagram maps the operational disconnect between total media spend across Facebook and Instagram (`2.54M` budget units), campaign distribution (`50` campaigns and `200` ads), and disproportionate conversion outcomes. It articulates the central management gap: lacking a quantitative framework to separate productive ad spend from idle budgets and leaked impressions.

### Slide 04 — Business Objectives & Analytical Questions

![Slide 04 — Business Objectives & Analytical Questions](screenshots/Slide%2004.webp)

Five numbered inquiry cards formalize the investigative scope of the study: evaluating budget-to-outcome alignment, comparing platform efficiency, benchmarking creative formats, diagnosing targeting leakage, and testing geographic and temporal stability. Together, these questions structure the quantitative pipeline from data profiling through statistical validation.

### Slide 05 — Dataset Overview & Scope

![Slide 05 — Dataset Overview & Scope](screenshots/Slide%2005.webp)

This architectural diagram illustrates how the four relational source entities (`Campaign`, `Ads`, `Audience`, and `Geo + Time`) converge onto the `400,000`-row `Fact Events` interaction log. It explicitly notes the observational nature of the Facebook and Instagram dataset and confirms that findings reflect descriptive associations rather than randomized causal experiments.

### Slide 06 — Data Quality & Preparation

![Slide 06 — Data Quality & Preparation](screenshots/Slide%2006.webp)

Four validation summary cards and a five-step transformation pipeline highlight `100%` key validation coverage, zero post-deduplication duplicates after resolving `50` `user_id` collisions, standardized categorical attributes, and the final Star Schema design. By isolating two zero-ad campaigns and flagging out-of-window events rather than deleting rows, the pipeline preserves full auditability.

### Slide 07 — Analytical Methodology & Approach

![Slide 07 — Analytical Methodology & Approach](screenshots/Slide%2007.webp)

This ten-stage workflow roadmap traces the end-to-end analytical progression from data modeling and quality auditing through KPI definition, exploratory analysis, funnel decomposition, unit-cost evaluation, platform and targeting audits, geographic/temporal checks, and formal statistical testing. It ensures transparent traceability between raw event logs and executive recommendations.

### Slide 08 — Overall Performance Overview

![Slide 08 — Overall Performance Overview](screenshots/Slide%2008.webp)

A horizontal funnel chart paired with three summary metric cards quantifies portfolio conversion volume across `400,000` events: `339,812` Impressions (`84.95%`), `40,079` Clicks (`11.79%` CTR), `18,078` Engagements (`5.32%` Engagement Rate), and `2,031` Purchases (`5.07%` post-click CVR). The bottom right card establishes the active portfolio acquisition cost at `1,173.3` budget units per purchase (`CPC = 59.5`).

### Slide 09 — Key Findings I: Budget Disconnect & Idle Spend

![Slide 09 — Key Findings I: Budget Disconnect & Idle Spend](screenshots/Slide%2009.webp)

This comparative slide exposes a `55.1x` `CPA` disparity across active campaigns, contrasting top-performing `Campaign_42_Summer` (`8` ads, `7,918` budget, `CPA 118.2`) against `Campaign_35_Launch` (`1` ad, `71,627` budget, `CPA 6,511.5`). Callout cards confirm virtually zero correlation between `total_budget` and `Purchases` ($\rho = 0.04$), near-perfect correlation between `ad_count` and `Purchases` ($r = 0.94$), and `6.03%` idle budget (`152,872`) frozen in two campaigns with zero ads.

### Slide 10 — Key Findings II: Format, Platform & Targeting Leakage

![Slide 10 — Key Findings II: Format, Platform & Targeting Leakage](screenshots/Slide%2010.webp)

Two side-by-side analytical panels compare channel delivery and audience alignment across all `400,000` events. Facebook accounts for `65.1%` of purchases (`1,323`; `CVR 5.21%`) and `Stories` leads all formats (`683` purchases; `CVR 5.34%`, peaking at `5.52%` on Facebook Stories), while `93.85%` of events (`375,392`) land outside full target criteria with no statistically significant difference in `CTR` ($p = 0.748$) or `CVR` ($p = 0.690$).

### Slide 11 — Key Findings III: Geography & Temporal Stability

![Slide 11 — Key Findings III: Geography & Temporal Stability](screenshots/Slide%2011.webp)

Geographic and temporal breakdowns demonstrate that country-level purchase conversion varies significantly ($\chi^2 = 22.49$, $p = 0.0074$), with `Japan` (`6.39%` CVR) and `Mexico` (`6.13%` CVR) outperforming `France` (`4.14%`) and `Australia` (`4.23%`), while the `United States` drives `32.2%` of total purchases (`654`). Conversely, daily and weekly event volumes remain remarkably flat (`~4,347.8` events/day; `~30.7K`/week) with no statistically significant differences by `time_of_day` ($p = 0.80$) or `day_of_week` ($p = 0.45$).

### Slide 12 — Business Insights & Implications

![Slide 12 — Business Insights & Implications](screenshots/Slide%2012.webp)

Structured into three pillars—observed facts, causal unknowns, and disciplined execution—this slide prevents over-interpreting observational patterns as guaranteed causal lifts. It emphasizes pairing phased budget reallocations with controlled creative randomization, incrementality testing, and cost/quality guardrails before scaling spend.

### Slide 13 — Business Recommendations & Action Plan

![Slide 13 — Business Recommendations & Action Plan](screenshots/Slide%2013.webp)

Five prioritized action items outline an immediate execution sequence: halting idle spend via pacing alerts, scaling verified low-`CPA` units, enforcing minimum creative-to-budget ratios (`5–8` ads per campaign) while optimizing `Stories` and `Instagram Image` post-click funnels, tightening targeting exclusions, and instrumenting `Revenue`/`AOV` tracking alongside event-window validation.

### Slide 14 — Conclusion & Next Steps

![Slide 14 — Conclusion & Next Steps](screenshots/Slide%2014.webp)

The conclusion reinforces the core governance principle—allocating budget based on proven creative efficiency rather than campaign size—and breaks execution into a 30/60/90-day roadmap. Immediate 30-day pacing alerts and stop-loss rules transition into 60-day creative and targeting experiments, culminating in 90-day holdout and incrementality measurement.

### Slide 15 — Appendix: Supporting Data & Statistical Tests

![Slide 15 — Appendix: Supporting Data & Statistical Tests](screenshots/Slide%2015.webp)

The closing appendix consolidates every campaign-level correlation coefficient ($n = 48$) and Chi-Square independence test result ($p$-values and Cramér's $V$) from `scripts/analysis_summary.json`. Highlight cards summarize the key statistical takeaways: non-significant budget-to-purchase correlation ($\rho = 0.041, p = 0.78$), significant country-level purchase variation ($p = 0.0074$), and non-significant full-match targeting lift ($p = 0.69$).

## Key Findings & Insights

- **Severe Budget-to-Delivery Disconnect:** Campaign budget (`total_budget`) has virtually zero monotonic correlation with conversions (`Spearman rho = 0.0413, p = 0.7806`) yet correlates strongly with higher acquisition costs (`Spearman rho = 0.6699, p < 0.0001`), because each ad unit receives ~2,000 events (`mean = 2,000.0, std = 42.43`) regardless of budget size.
- **Idle Capital Freeze:** Two campaigns (`Campaign_16_Winter` with `71,521.88` and `Campaign_43_Winter` with `81,350.30`) hold **152,872.18** budget units (`6.03%` of portfolio spend) with zero active ads and zero delivered events.
- **55.1x Campaign CPA Spread:** Active campaign `CPA` spans from `118.18` (`Campaign_42_Summer`, `8` ads, `67` purchases) to `6,511.53` (`Campaign_35_Launch`, `1` ad, `11` purchases), driven by low ad-slot counts on high-budget campaigns.
- **Massive Targeting Leakage:** **93.85%** of all events (`375,392` of `400,000`) occur outside full target alignment (`gender` + `age_group` + `interests`), dragged down by `22.21%` interest match and `44.99%` age match, with no statistically significant difference in `CVR` between full-match (`5.30%`) and off-target (`5.05%`, `p = 0.6900`).
- **Format & Channel Nuances:** `Facebook` generates `65.1%` of purchases (`1,323`; `CVR = 5.21%`) proportional to its `63.5%` ad share (`127` ads). `Stories` achieves the highest purchase volume (`683`; `CVR = 5.34%`, peaking at `5.52%` on `Facebook Stories`), whereas `Instagram Image` posts the highest `CTR` (`12.17%`) but lowest `CVR` (`4.35%`).
- **Significant Geographic Conversion Variance:** `Country` is the only segment showing statistically significant `Purchase` independence deviation (`chi2 = 22.49, p = 0.0074`), led by `Japan` (`6.39%` CVR) and `Mexico` (`6.13%` CVR) in efficiency and `United States` (`654` purchases, `32.20%` share) in volume.

| Finding | Evidence / Metric | Interpretation |
| :--- | :--- | :--- |
| **Creative Count Drives Volume** | `ad_count` vs `Purchases` $r = 0.9350$ ($p < 0.0001$); `Impressions` $r = 0.9997$ | Delivery scales with number of active ads (~2,000 events/ad) rather than allocated budget |
| **Higher Spend Inflates CPA** | `total_budget` vs `CPA` $\rho = 0.6699$ ($p < 0.0001$); `55.1x` CPA range | High-budget campaigns with only 1–2 ads waste capital without generating extra impressions |
| **Idle Campaign Budget** | `152,872.18` (`6.03%` of `2,535,923.78`) across `2` campaigns | Unlaunched creatives leave substantial capital unutilized in `Winter` campaigns |
| **Off-Target Impression Share** | `93.85%` off-target (`6.15%` full match); `22.21%` interest match | Audience filters are not restricting off-target delivery, diluting targeting precision |
| **Geographic Conversion Gap** | `Japan` (`6.39%`) & `Mexico` (`6.13%`) vs `France` (`4.14%`) ($p = 0.0074$) | High-intent pockets exist in APAC and LATAM alongside core volume in the US (`654` purchases) |

## Reporting & Business Recommendations

The analytical findings demonstrate that improving acquisition efficiency across this social advertising portfolio requires structural budget-to-creative governance, stricter audience filtering, and foundational revenue instrumentation rather than uncalibrated budget increases. Because transaction values (`Revenue`/`AOV`) are absent from the source logs, financial uplift is framed around verifiable cost-efficiency gains and capital reallocation rather than fabricated dollar ROI projections.

1. **Reallocate Idle Capital & Cap Extreme-CPA Campaigns (Priority: High — Weeks 1–2):** Immediately audit and unfreeze or reallocate the **152,872.18** budget units locked in `Campaign_16_Winter` and `Campaign_43_Winter` (`0` ads), and place spend caps or structural restructuring on extreme-CPA outliers (`Campaign_35_Launch` at `6,511.53`, `Campaign_50_Summer` at `5,909.34`, and `Campaign_36_Q3` at `5,880.20`).
2. **Enforce Minimum Creative-to-Budget Ratios (Priority: High — Weeks 1–3):** Mandate at least `5–8` active ad variants for mid-to-high-budget campaigns and enable budget-paced delivery controls so spend translates proportionally into impression volume rather than inflating `CPA`.
3. **Audit Audience Expansion & Enforce Targeting Filters (Priority: Medium — Weeks 2–4):** Tighten interest (`22.21%` match) and age-band (`44.99%` match) targeting constraints to raise `Full Match Share` above `6.15%`, validating incremental lift through controlled A/B tests.
4. **Scale High-Converting Markets & Stories Creatives (Priority: Medium — Months 1–2):** Prioritize measured scaling tests in `Japan` (`6.39%` CVR), `Mexico` (`6.13%` CVR), and `United States` (`654` purchases) while leaning into `Facebook Stories` (`5.52%` CVR) and auditing post-click landing pages for `Instagram Image` (`12.17%` CTR, `4.35%` CVR).
5. **Upgrade Data Instrumentation & Schedule Governance (Priority: Strategic — Months 1–3):** Capture transaction `revenue` / `order_value`, daily spend logs, and strict campaign date-window enforcement (`55.63%` of events currently fall outside parent `[start_date, end_date]`) to unlock true `ROAS` measurement.

## Analysis Presentation

An executive 15-slide presentation deck (`1920 × 1080` dark-mode format) accompanies this repository to communicate analytical methodology, verified metrics, statistical tests, and prioritized action plans to non-technical stakeholders and marketing leadership.

- **Deck Structure:** Covers Executive Summary, Business Context, Objectives, Dataset Scope, Data Quality & Star Schema Preparation, Methodology, Overall Funnel KPIs, three Key Findings deep dives, Causal Caveats, Prioritized Action Plan, 30/60/90-Day Roadmap, and Statistical Appendix.
- **PowerPoint Deliverable (Available):** [Social Media Ad Campaign Performance Analysis.pptx](presentation/Social%20Media%20Ad%20Campaign%20Performance%20Analysis.pptx)
- **PDF Deliverable Status:** No standalone `.pdf` export file is currently stored in `presentation/`; all 15 exported slide visuals are available in `screenshots/` (`Slide 01.webp` through `Slide 15.webp`) and in the `.pptx` deck above.

## Reproducibility & Execution

Follow the steps below to reproduce the profiling, cleaning, statistical analysis outputs, and interactive Power BI dashboard locally:

1. **Clone the repository and navigate into the project directory:**
   ```bash
   git clone https://github.com/weztcy/Social-Media-Ad-Campaign-Performance-Analysis.git
   cd "Social-Media-Ad-Campaign-Performance-Analysis"
   ```
2. **Create a Python virtual environment and install analytical dependencies:**
   ```bash
   python -m venv .venv
   .\.venv\Scripts\activate
   pip install pandas numpy scipy
   ```
3. **Run data profiling and parity verification against the SQLite database:**
   ```bash
   python scripts/01_profile_data.py
   ```
4. **Generate cleaned Star Schema CSVs (including `dataset/ad_events_clean.csv`):**
   ```bash
   python scripts/02_clean_and_transform.py
   ```
5. **Execute EDA, funnel metrics, correlations, and Chi-Square tests (`scripts/analysis_summary.json`):**
   ```bash
   python scripts/03_eda_and_analysis.py
   ```
6. **Open the interactive Power BI report:** Launch Power BI Desktop and open `dashboard/power_bi/SocialMediaAdPerformance.pbip` (ensure step 4 has been executed first so `dataset/ad_events_clean.csv` is present locally, then click **Refresh**).

## Contributing

Contributions, analytical extensions, and documentation improvements are welcome. Please follow the standard Git workflow below when proposing changes:

1. Fork the repository.
2. Create a feature or analysis branch (`git checkout -b feature/your-feature`).
3. Implement your updates or additional analytical scripts.
4. Validate script execution (`python scripts/01_profile_data.py`, `02_clean_and_transform.py`, `03_eda_and_analysis.py`) and ensure Power BI definitions remain consistent.
5. Commit and push your branch to your fork.
6. Open a pull request with a clear summary of your changes and supporting verification results.

## License

This project is licensed under the MIT License.
See the [LICENSE](LICENSE) file for details.

## Author & Contact

**Yohanes Dimas Pratama**

- GitHub: [github.com/weztcy](https://github.com/weztcy)
- Portfolio: [yohanesdimas.com](https://yohanesdimas.com)
- LinkedIn: [linkedin.com/in/yohanes-dimas](https://www.linkedin.com/in/yohanes-dimas)
