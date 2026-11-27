# Portfolio Project Data — Social Media Ad Campaign Performance Analysis

- **Category:** `data-analysis` (`Data Analytics`)
- **Accent Color:** `emerald`
- **Target Assets Folder:** `public/images/projects/social_media_ad_campaign/`
- **Required Local Images:** `banner.webp`, `slide01.webp` .. `slide15.webp`

## TypeScript Data (`ProjectCaseStudy`)

```typescript
{
  "id": "social-media-ad-campaign-performance-analysis",
  "code": "PRO-88 // DA-17",
  "title": "Social Media Ad Campaign Performance Analysis",
  "category": "data-analysis",
  "categoryLabel": "Data Analytics",
  "year": "2026",
  "status": "Completed",
  "accentColor": "emerald",
  "repoUrl": "https://github.com/weztcy/Social-Media-Ad-Campaign-Performance-Analysis",
  "license": "MIT License",
  "banner": "/images/projects/social_media_ad_campaign/banner.webp",
  "summary": "Audited 400K social ad events across 50 campaigns using Python and Power BI, uncovering budget-CPA disconnects and 93.85% targeting leakage.",
  "projectDescription": "An end-to-end paid social media analytics study auditing 400,000 events, 200 ads, and 50 campaigns across Facebook and Instagram. Built with Python, SciPy, and a dark-mode Power BI Star Schema dashboard to evaluate funnel metrics, CPA efficiency, and targeting alignment.",
  "architectureSummary": "Relational CSV/SQLite sources -> Python profiling, deduplication, and statistical testing -> Star Schema CSVs -> Power BI DAX dashboard and 15-slide executive deck",
  "techStack": [
    "Python",
    "Pandas",
    "NumPy",
    "SciPy",
    "SQLite",
    "Power BI",
    "DAX",
    "Power Query",
    "Canva"
  ],
  "telemetryMatrix": {
    "projectType": "Hybrid Analytics and Power BI",
    "targetPlatform": "Power BI Desktop and Python",
    "primaryDomain": "Paid Social Media Marketing Analytics",
    "architecturePipeline": "Python ETL to Star Schema BI",
    "testingAndAudit": "Verified",
    "projectStatus": "Completed",
    "projectYear": "2026"
  },
  "dataAnalyticsProjectInfo": {
    "projectType": "Funnel Audit, Statistical Analysis & Power BI Dashboard",
    "developmentStatus": "Completed",
    "analysisYear": "2026",
    "dataDomain": "Digital Marketing & Paid Social Advertising",
    "projectCategory": "Data Analytics"
  },
  "dataAnalyticsBusinessContext": "Despite investing 2.54M budget units across 50 social campaigns in 10 countries, marketing leadership lacked unified visibility into funnel conversion efficiency and CPA variance. Without quantitative diagnostics, teams could not distinguish productive creatives from idle budgets or off-target ad delivery.",
  "dataAnalyticsAnalyticalObjectives": [
    {
      "title": "Portfolio Funnel & Efficiency Benchmarking",
      "description": "Quantify end-to-end interaction volume across Impression, Click, Engagement, and Purchase stages along with baseline CTR, CVR, CPC, and CPA.",
      "targetMetric": "11.79% CTR & 5.07% Post-Click CVR"
    },
    {
      "title": "Budget-to-Outcome & CPA Variance Audit",
      "description": "Test whether higher campaign budgets and durations increase purchase conversions or inflate CPA, while isolating campaigns with zero active ads.",
      "targetMetric": "Zero Idle Spend & Balanced CPA"
    },
    {
      "title": "Platform & Creative Format Comparison",
      "description": "Evaluate conversion efficiency differences between Facebook and Instagram across Stories, Carousel, Image, and Video formats.",
      "targetMetric": "Top-Converting Platform x Format Mix"
    },
    {
      "title": "Targeting Alignment & Geographic Diagnostics",
      "description": "Measure full-match audience delivery across gender, age group, and interests, and test conversion differences across 10 target countries.",
      "targetMetric": "Full Target Match Share & Country CVR"
    }
  ],
  "dataAnalyticsDatasetOverview": {
    "dataSource": "Relational CSV files & SQLite database (campaigns, ads, users, ad_events)",
    "dataPeriod": "2025-02-13 to 2025-10-12 (Events: 2025-05-07 to 2025-08-06)",
    "recordsCount": "410,250 Raw / 400,000 Events",
    "variablesCount": "27 Raw Fields / 56 Enriched Star Schema Fields",
    "description": "Four relational tables spanning 50 campaigns, 200 ads, 9,950 deduplicated users across 10 countries, and 400,000 granular user-ad interaction events, supplemented by a 92-day calendar dimension."
  },
  "dataAnalyticsDataPreparation": [
    {
      "step": "01",
      "title": "SQLite-to-CSV Parity & Quality Audit",
      "description": "Verified 100% shape, schema, and value parity between SQLite tables and CSV exports, confirming zero null values and zero orphan foreign keys.",
      "badge": "Parity Verified"
    },
    {
      "step": "02",
      "title": "User Primary Key Deduplication",
      "description": "Resolved 50 5-character hex user_id collisions (100 rows impacting 3,967 events) by retaining first occurrences and flagging collisions for safe 1:* joins.",
      "badge": "Entity Resolution"
    },
    {
      "step": "03",
      "title": "Schedule Window & Idle Budget Flagging",
      "description": "Preserved all 400,000 events with is_within_campaign_window flags (44.37% in-window) and isolated 2 zero-ad campaigns via has_ads for accurate active CPA.",
      "badge": "Temporal Audit"
    },
    {
      "step": "04",
      "title": "Targeting Alignment & Star Schema Modeling",
      "description": "Engineered binary funnel indicators, multi-attribute targeting match flags, and a 92-day dim_date table loaded into Power BI with en-US typing.",
      "badge": "Star Schema"
    }
  ],
  "analyticalMethodology": {
    "summary": "The investigation combines Star Schema BI modeling with formal statistical inference in Python. Campaign-level efficiency was tested using Pearson and Spearman correlations across 48 active campaigns, while segment differences in click and purchase rates were evaluated via Chi-Square tests and Cramers V.",
    "methods": [
      {
        "name": "Funnel & Unit Cost Decomposition",
        "description": "Aggregated 400,000 events into Awareness, Traffic, Engagement, and Conversion stages while isolating active campaign spend for CPA, CPC, and CPM.",
        "badge": "Funnel Analytics"
      },
      {
        "name": "Correlation & Efficiency Ranking",
        "description": "Evaluated Pearson r and Spearman rho relationships across 48 active campaigns linking total_budget, ad_count, duration_days, impressions, purchases, and CPA.",
        "badge": "Correlation Analysis"
      },
      {
        "name": "Chi-Square Independence Testing",
        "description": "Executed contingency tests across platform, creative format, country, time of day, day of week, demographics, and targeting match with Cramers V effect sizes.",
        "badge": "Hypothesis Testing"
      },
      {
        "name": "Interactive Star Schema BI Modeling",
        "description": "Implemented unidirectional 1:* relationships and reusable DAX measures in Power BI Desktop for cross-filtered executive exploration.",
        "badge": "Business Intelligence"
      }
    ]
  },
  "analysisWorkflow": {
    "summary": "A 10-stage analytical pipeline connecting raw relational SQLite/CSV audit, Python feature engineering, statistical testing, Power BI dashboarding, and executive presentation.",
    "steps": [
      {
        "stepNumber": "01",
        "phase": "Business Understanding",
        "title": "Define Portfolio KPIs & Scope",
        "description": "Framed five analytical questions covering funnel conversion, budget efficiency, platform/format mix, targeting leakage, and geographic stability."
      },
      {
        "stepNumber": "02",
        "phase": "Data Understanding",
        "title": "Schema & Parity Verification",
        "description": "Confirmed 100% parity between ad_campaign_db.sqlite and four CSV files totaling 410,250 raw rows across campaigns, ads, users, and events."
      },
      {
        "stepNumber": "03",
        "phase": "Quality Profiling",
        "title": "Anomaly & Integrity Audit",
        "description": "Detected 50 user_id collisions, 222,527 out-of-window events, 2 zero-ad campaigns, and uniform ~2,000-event delivery per ad unit."
      },
      {
        "stepNumber": "04",
        "phase": "Data Cleaning",
        "title": "Deduplication & Read-Only Preservation",
        "description": "Deduplicated users to 9,950 unique records, trimmed string fields, and added collision and campaign-window flags without deleting event rows."
      },
      {
        "stepNumber": "05",
        "phase": "Data Transformation",
        "title": "Star Schema & Feature Engineering",
        "description": "Built dim_date, daily_budget, funnel binary flags, and multi-attribute targeting match columns consumed by Python and Power Query M."
      },
      {
        "stepNumber": "06",
        "phase": "Exploratory Data Analysis",
        "title": "Univariate & Segment Exploration",
        "description": "Profiled weekly stability (~30.7K events/week), platform shares, creative formats, and extreme campaign CPA disparities."
      },
      {
        "stepNumber": "07",
        "phase": "Statistical Analysis",
        "title": "Correlation & Chi-Square Validation",
        "description": "Proved budget-purchase non-correlation (rho = 0.0413), ad-count dominance (r = 0.9350), and significant country purchase variance (p = 0.0074)."
      },
      {
        "stepNumber": "08",
        "phase": "Data Visualization",
        "title": "16:9 Dark-Mode Power BI Dashboard",
        "description": "Engineered a single-page executive dashboard with 6 KPI cards, 3 global slicers, combo charts, scatter diagnostics, and campaign ranking tables."
      },
      {
        "stepNumber": "09",
        "phase": "Insight Generation",
        "title": "Causal Discipline & Action Plan",
        "description": "Separated observational associations from causal claims and formulated five prioritized recommendations with 30/60/90-day guardrails."
      },
      {
        "stepNumber": "10",
        "phase": "Reporting & Presentation",
        "title": "Executive Deck & Documentation",
        "description": "Compiled 10 stage reports, a 15-slide dark-mode PPTX deck, and reproducible Python and DAX references."
      }
    ]
  },
  "dataAnalyticsPresentationSlides": [
    {
      "slideNumber": 1,
      "title": "Cover Slide: Social Media Ad Campaign Performance Analysis",
      "imageUrl": "/images/projects/social_media_ad_campaign/slide01.webp"
    },
    {
      "slideNumber": 2,
      "title": "Executive Summary",
      "imageUrl": "/images/projects/social_media_ad_campaign/slide02.webp"
    },
    {
      "slideNumber": 3,
      "title": "Business Context & Problem Statement",
      "imageUrl": "/images/projects/social_media_ad_campaign/slide03.webp"
    },
    {
      "slideNumber": 4,
      "title": "Business Objectives & Analytical Questions",
      "imageUrl": "/images/projects/social_media_ad_campaign/slide04.webp"
    },
    {
      "slideNumber": 5,
      "title": "Dataset Overview & Scope",
      "imageUrl": "/images/projects/social_media_ad_campaign/slide05.webp"
    },
    {
      "slideNumber": 6,
      "title": "Data Quality & Preparation",
      "imageUrl": "/images/projects/social_media_ad_campaign/slide06.webp"
    },
    {
      "slideNumber": 7,
      "title": "Analytical Methodology & Approach",
      "imageUrl": "/images/projects/social_media_ad_campaign/slide07.webp"
    },
    {
      "slideNumber": 8,
      "title": "Overall Performance Overview",
      "imageUrl": "/images/projects/social_media_ad_campaign/slide08.webp"
    },
    {
      "slideNumber": 9,
      "title": "Key Findings I: Budget Disconnect & Idle Spend",
      "imageUrl": "/images/projects/social_media_ad_campaign/slide09.webp"
    },
    {
      "slideNumber": 10,
      "title": "Key Findings II: Format, Platform & Targeting Leakage",
      "imageUrl": "/images/projects/social_media_ad_campaign/slide10.webp"
    },
    {
      "slideNumber": 11,
      "title": "Key Findings III: Geography & Temporal Stability",
      "imageUrl": "/images/projects/social_media_ad_campaign/slide11.webp"
    },
    {
      "slideNumber": 12,
      "title": "Business Insights & Implications",
      "imageUrl": "/images/projects/social_media_ad_campaign/slide12.webp"
    },
    {
      "slideNumber": 13,
      "title": "Business Recommendations & Action Plan",
      "imageUrl": "/images/projects/social_media_ad_campaign/slide13.webp"
    },
    {
      "slideNumber": 14,
      "title": "Conclusion & Next Steps",
      "imageUrl": "/images/projects/social_media_ad_campaign/slide14.webp"
    },
    {
      "slideNumber": 15,
      "title": "Appendix: Supporting Data & Statistical Tests",
      "imageUrl": "/images/projects/social_media_ad_campaign/slide15.webp"
    }
  ],
  "dataAnalyticsKeyFindings": [
    {
      "metricValue": "0.04",
      "metricLabel": "Budget-Purchase Rho",
      "title": "Budget Allocation Disconnected from Conversions",
      "description": "Campaign total_budget exhibits no significant monotonic correlation with purchases (Spearman rho = 0.0413, p = 0.78) while strongly inflating CPA (rho = 0.6699, p < 0.0001), because delivery scales with ad_count (r = 0.9350).",
      "impactTag": "Budget Efficiency"
    },
    {
      "metricValue": "6.03%",
      "metricLabel": "Idle Budget Share",
      "title": "Capital Frozen in Zero-Delivery Campaigns",
      "description": "Two campaigns (Campaign_16_Winter and Campaign_43_Winter) hold 152,872.18 budget units out of 2,535,923.78 total spend with zero active ads and zero recorded events.",
      "impactTag": "Capital Waste"
    },
    {
      "metricValue": "55.1x",
      "metricLabel": "Campaign CPA Spread",
      "title": "Extreme Acquisition Cost Variance Across Campaigns",
      "description": "Active campaign CPA ranges from 118.18 on Campaign_42_Summer (8 ads, 67 purchases) to 6,511.53 on Campaign_35_Launch (1 ad, 11 purchases).",
      "impactTag": "Cost Optimization"
    },
    {
      "metricValue": "93.85%",
      "metricLabel": "Off-Target Events",
      "title": "Massive Multi-Attribute Targeting Leakage",
      "description": "Only 6.15% of events (24,608) match gender, age group, and interests simultaneously, driven by 22.21% interest alignment and 44.99% age alignment, with no significant CVR lift (p = 0.69).",
      "impactTag": "Targeting Audit"
    },
    {
      "metricValue": "5.34%",
      "metricLabel": "Stories Format CVR",
      "title": "Stories Leads Conversion Volume Across Platforms",
      "description": "Stories generates the highest purchase volume (683) and CVR (5.34%, peaking at 5.52% on Facebook Stories), whereas Instagram Image posts the highest CTR (12.17%) but lowest CVR (4.35%).",
      "impactTag": "Creative Performance"
    },
    {
      "metricValue": "6.39%",
      "metricLabel": "Japan Peak CVR",
      "title": "Statistically Significant Geographic Conversion Differences",
      "description": "Country-level purchase independence is significant (chi2 = 22.49, p = 0.0074), with Japan (6.39%) and Mexico (6.13%) outperforming France (4.14%) while the United States anchors 32.20% of volume (654 purchases).",
      "impactTag": "Market Strategy"
    }
  ],
  "recommendationsAndConclusion": {
    "recommendations": [
      {
        "title": "Reallocate Idle Budget & Cap Extreme-CPA Campaigns",
        "action": "Unfreeze and redistribute the 152,872.18 idle spend from Campaign_16_Winter and Campaign_43_Winter while capping or restructuring campaigns exceeding 5,800 CPA.",
        "priority": "HIGH"
      },
      {
        "title": "Enforce Minimum Creative-to-Budget Ratios",
        "action": "Require at least 5 to 8 active ad variants for mid-to-high-budget campaigns and activate budget-paced delivery to eliminate single-ad bottlenecks.",
        "priority": "HIGH"
      },
      {
        "title": "Tighten Audience Targeting & Exclusion Rules",
        "action": "Audit audience expansion settings to raise interest match (22.21%) and full-match delivery above 6.15%, validating conversion lift through controlled A/B tests.",
        "priority": "MEDIUM"
      },
      {
        "title": "Scale Stories & High-Converting Geographic Markets",
        "action": "Run measured scaling tests in Japan (6.39% CVR), Mexico (6.13% CVR), and the US using Facebook Stories while auditing post-click landing pages for Instagram Image.",
        "priority": "MEDIUM"
      },
      {
        "title": "Instrument Revenue Tracking & Campaign Date Validation",
        "action": "Capture transaction order values, daily spend logs, and strict campaign date enforcement (55.63% of events currently fall outside scheduled dates) to enable ROAS analysis.",
        "priority": "STRATEGIC"
      }
    ],
    "conclusion": "Portfolio optimization hinges on shifting governance from raw budget size to verified creative density, targeting precision, and regional conversion intent. Implementing minimum ad-to-budget ratios, reclaiming 6.03% idle spend, and instrumenting revenue tracking will convert descriptive visibility into measurable ROAS."
  },
  "dataAnalyticsSupportingFiles": [
    {
      "name": "01_profile_data.py",
      "format": "PY"
    },
    {
      "name": "02_clean_and_transform.py",
      "format": "PY"
    },
    {
      "name": "03_eda_and_analysis.py",
      "format": "PY"
    },
    {
      "name": "analysis_summary.json",
      "format": "JSON"
    },
    {
      "name": "dax_and_powerquery_reference.md",
      "format": "MD"
    },
    {
      "name": "SocialMediaAdPerformance.pbip",
      "format": "PBIP"
    },
    {
      "name": "dashboard_power_bi_16x9.png",
      "format": "PNG"
    },
    {
      "name": "Social Media Ad Campaign Performance Analysis.pptx",
      "format": "PPTX"
    },
    {
      "name": "ad_campaign_db.sqlite",
      "format": "SQLITE"
    },
    {
      "name": "01. Business Understanding.md",
      "format": "MD"
    },
    {
      "name": "07. Data Analysis.md",
      "format": "MD"
    },
    {
      "name": "09. Business Insights & Recommendations.md",
      "format": "MD"
    }
  ]
}
```
