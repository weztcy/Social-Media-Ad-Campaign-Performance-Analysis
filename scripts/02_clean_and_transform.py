"""Stage 4 & 5: Data Cleaning & Transformation for Social Media Ad Campaign Performance Analysis."""
import json
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
DATASET_DIR = ROOT / "dataset"


def main():
    campaigns = pd.read_csv(DATASET_DIR / "campaigns.csv")
    ads = pd.read_csv(DATASET_DIR / "ads.csv")
    users = pd.read_csv(DATASET_DIR / "users.csv")
    ad_events = pd.read_csv(DATASET_DIR / "ad_events.csv")

    # 1. Strip whitespace on all string columns
    for df in (campaigns, ads, users, ad_events):
        for col in df.select_dtypes(include=["object", "string"]).columns:
            df[col] = df[col].astype(str).str.strip()

    # 2. Clean & enrich campaigns
    campaigns["start_date"] = pd.to_datetime(campaigns["start_date"]).dt.strftime("%Y-%m-%d")
    campaigns["end_date"] = pd.to_datetime(campaigns["end_date"]).dt.strftime("%Y-%m-%d")
    campaigns["duration_days"] = campaigns["duration_days"].astype(int)
    campaigns["total_budget"] = campaigns["total_budget"].astype(float).round(2)
    campaigns["daily_budget"] = (campaigns["total_budget"] / campaigns["duration_days"]).round(2)
    campaigns["campaign_theme"] = campaigns["name"].str.split("_").str[-1]

    ad_counts = ads.groupby("campaign_id").size().rename("ad_count")
    campaigns = campaigns.merge(ad_counts, on="campaign_id", how="left")
    campaigns["ad_count"] = campaigns["ad_count"].fillna(0).astype(int)
    campaigns["has_ads"] = campaigns["ad_count"] > 0

    # 3. Clean & enrich ads
    ads["ad_id"] = ads["ad_id"].astype(int)
    ads["campaign_id"] = ads["campaign_id"].astype(int)
    ads["target_interest_list"] = ads["target_interests"].str.split(",").apply(
        lambda xs: [x.strip().lower() for x in xs if x.strip()]
    )
    ads["target_interest_count"] = ads["target_interest_list"].apply(len)
    ads["primary_target_interest"] = ads["target_interest_list"].apply(lambda xs: xs[0] if xs else "unknown")
    ads["is_broad_gender"] = ads["target_gender"] == "All"
    ads["is_broad_age"] = ads["target_age_group"] == "All"

    # 4. Clean & deduplicate users (50 collided user_ids -> keep first occurrence, flag collisions)
    collided_ids = set(users.loc[users["user_id"].duplicated(keep=False), "user_id"])
    users_clean = users.drop_duplicates(subset=["user_id"], keep="first").copy()
    users_clean["is_user_id_collision"] = users_clean["user_id"].isin(collided_ids)
    users_clean["user_age"] = users_clean["user_age"].astype(int)
    users_clean["interest_list"] = users_clean["interests"].str.split(",").apply(
        lambda xs: [x.strip().lower() for x in xs if x.strip()]
    )
    users_clean["interest_count"] = users_clean["interest_list"].apply(len)
    users_clean["primary_interest"] = users_clean["interest_list"].apply(lambda xs: xs[0] if xs else "unknown")

    # 5. Clean & enrich ad_events (preserve all 400,000 rows, add flags & targeting match)
    ad_events["event_id"] = ad_events["event_id"].astype(int)
    ad_events["ad_id"] = ad_events["ad_id"].astype(int)
    ts = pd.to_datetime(ad_events["timestamp"])
    ad_events["event_date"] = ts.dt.strftime("%Y-%m-%d")
    ad_events["event_year_month"] = ts.dt.strftime("%Y-%m")
    ad_events["event_week_start"] = (ts - pd.to_timedelta(ts.dt.dayofweek, unit="D")).dt.strftime("%Y-%m-%d")
    ad_events["event_hour"] = ts.dt.hour.astype(int)
    ad_events["is_weekend"] = ad_events["day_of_week"].isin(["Saturday", "Sunday"])

    cat_map = {
        "Impression": "Awareness",
        "Click": "Traffic",
        "Like": "Engagement",
        "Comment": "Engagement",
        "Share": "Engagement",
        "Purchase": "Conversion",
    }
    ad_events["event_category"] = ad_events["event_type"].map(cat_map)
    for et in ["Impression", "Click", "Like", "Comment", "Share", "Purchase"]:
        ad_events[f"is_{et.lower()}"] = (ad_events["event_type"] == et).astype(int)
    ad_events["is_engagement"] = ad_events["event_type"].isin(["Like", "Comment", "Share"]).astype(int)

    # Merge campaign dates and ad targeting to flag window & targeting alignment
    ad_meta = ads[["ad_id", "campaign_id", "target_gender", "target_age_group", "target_interest_list"]].merge(
        campaigns[["campaign_id", "start_date", "end_date"]], on="campaign_id", how="left"
    )
    ev_ctx = ad_events[["event_id", "ad_id", "user_id", "event_date"]].merge(
        ad_meta, on="ad_id", how="left"
    ).merge(
        users_clean[["user_id", "user_gender", "age_group", "interest_list", "is_user_id_collision"]],
        on="user_id",
        how="left",
    )

    ad_events["is_within_campaign_window"] = (
        (ev_ctx["event_date"] >= ev_ctx["start_date"]) & (ev_ctx["event_date"] <= ev_ctx["end_date"])
    )
    ad_events["is_user_id_collision"] = ev_ctx["is_user_id_collision"].fillna(False)
    ad_events["targeting_gender_match"] = (
        (ev_ctx["target_gender"] == "All") | (ev_ctx["target_gender"] == ev_ctx["user_gender"])
    )
    ad_events["targeting_age_match"] = (
        (ev_ctx["target_age_group"] == "All") | (ev_ctx["target_age_group"] == ev_ctx["age_group"])
    )
    ad_events["targeting_interest_match"] = [
        bool(set(t) & set(u))
        for t, u in zip(ev_ctx["target_interest_list"], ev_ctx["interest_list"])
    ]
    ad_events["targeting_full_match"] = (
        ad_events["targeting_gender_match"]
        & ad_events["targeting_age_match"]
        & ad_events["targeting_interest_match"]
    )

    # Drop list helper columns before CSV export
    ads_out = ads.drop(columns=["target_interest_list"])
    users_out = users_clean.drop(columns=["interest_list"])

    # 6. Build dim_date covering event_date range (2025-05-07 to 2025-08-06)
    dates = pd.date_range(ad_events["event_date"].min(), ad_events["event_date"].max(), freq="D")
    dim_date = pd.DataFrame({
        "date": dates.strftime("%Y-%m-%d"),
        "year": dates.year,
        "month_num": dates.month,
        "month_name": dates.strftime("%b %Y"),
        "day_of_month": dates.day,
        "day_of_week_num": dates.dayofweek + 1,
        "day_of_week": dates.day_name(),
        "is_weekend": dates.dayofweek >= 5,
        "week_start": (dates - pd.to_timedelta(dates.dayofweek, unit="D")).strftime("%Y-%m-%d"),
    })

    # Save cleaned/transformed derivatives separately in dataset/
    campaigns.to_csv(DATASET_DIR / "campaigns_clean.csv", index=False)
    ads_out.to_csv(DATASET_DIR / "ads_clean.csv", index=False)
    users_out.to_csv(DATASET_DIR / "users_clean.csv", index=False)
    ad_events.to_csv(DATASET_DIR / "ad_events_clean.csv", index=False)
    dim_date.to_csv(DATASET_DIR / "dim_date.csv", index=False)

    summary = {
        "campaigns_clean_rows": int(len(campaigns)),
        "ads_clean_rows": int(len(ads_out)),
        "users_raw_rows": int(len(users)),
        "users_clean_rows": int(len(users_out)),
        "users_dedup_removed": int(len(users) - len(users_out)),
        "ad_events_clean_rows": int(len(ad_events)),
        "dim_date_rows": int(len(dim_date)),
        "within_campaign_window_events": int(ad_events["is_within_campaign_window"].sum()),
        "outside_campaign_window_events": int((~ad_events["is_within_campaign_window"]).sum()),
        "targeting_gender_match_pct": round(float(ad_events["targeting_gender_match"].mean() * 100), 2),
        "targeting_age_match_pct": round(float(ad_events["targeting_age_match"].mean() * 100), 2),
        "targeting_interest_match_pct": round(float(ad_events["targeting_interest_match"].mean() * 100), 2),
        "targeting_full_match_pct": round(float(ad_events["targeting_full_match"].mean() * 100), 2),
    }
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
