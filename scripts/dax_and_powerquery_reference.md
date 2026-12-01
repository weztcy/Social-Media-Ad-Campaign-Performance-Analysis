# DAX & Power Query M Reference

Proyek: **Social Media Ad Campaign Performance Analysis**  
Model Sumber: `../dashboard/power_bi/SocialMediaAdPerformance.SemanticModel/model.bim`

## 1. Star Schema Relationships

- `campaigns_clean[campaign_id]` (`1`) ──▶ `ads_clean[campaign_id]` (`*`)
- `ads_clean[ad_id]` (`1`) ──▶ `ad_events_clean[ad_id]` (`*`)
- `users_clean[user_id]` (`1`) ──▶ `ad_events_clean[user_id]` (`*`)
- `dim_date[date]` (`1`) ──▶ `ad_events_clean[event_date]` (`*`)

## 2. Power Query M Pattern

Seluruh CSV bersih di `../dataset/` dimuat dengan `Csv.Document(..., [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv])`, promosi header (`Table.PromoteHeaders`), dan konversi tipe eksplisit menggunakan kultur `"en-US"` agar pemisah desimal titik (`.`) konsisten pada sistem lokal apa pun.

## 3. Core DAX Measures (`ad_events_clean`)

```dax
Total Events = COUNTROWS(ad_events_clean)

Total Impressions = SUM(ad_events_clean[is_impression])

Total Clicks = SUM(ad_events_clean[is_click])

Total Engagements = SUM(ad_events_clean[is_engagement])

Total Purchases = SUM(ad_events_clean[is_purchase])

CTR (%) = DIVIDE([Total Clicks], [Total Impressions], 0)

CVR (Click to Purchase) = DIVIDE([Total Purchases], [Total Clicks], 0)

CVR (Imp to Purchase) = DIVIDE([Total Purchases], [Total Impressions], 0)

Engagement Rate (%) = DIVIDE([Total Engagements], [Total Impressions], 0)

Total Budget = SUM(campaigns_clean[total_budget])

Budget Aktif = CALCULATE(SUM(campaigns_clean[total_budget]), campaigns_clean[has_ads] = TRUE())

Ad Count = DISTINCTCOUNT(ads_clean[ad_id])

Ads (Aktif) = SUM(campaigns_clean[ad_count])

CPC (Aktif) = DIVIDE([Budget Aktif], [Total Clicks], BLANK())

CPA (Aktif) = DIVIDE([Budget Aktif], [Total Purchases], BLANK())

CPA Kampanye = DIVIDE(SUM(campaigns_clean[total_budget]), [Total Purchases], BLANK())

Off-Target Share (%) =
DIVIDE(
    CALCULATE(COUNTROWS(ad_events_clean), ad_events_clean[targeting_full_match] = FALSE()),
    [Total Events],
    0
)

Full Match Share (%) =
DIVIDE(
    CALCULATE(COUNTROWS(ad_events_clean), ad_events_clean[targeting_full_match] = TRUE()),
    [Total Events],
    0
)
```

## 4. Calculated Column (`ad_events_clean`)

```dax
Status Target Audiens =
IF(ad_events_clean[targeting_full_match], "Sesuai Target Penuh", "Di Luar Target Penuh")
```
