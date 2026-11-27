"""Stage 6 & 7: Exploratory Data Analysis, Statistical Testing, and Business KPIs."""
import json
from pathlib import Path
import numpy as np
import pandas as pd
from scipy import stats

ROOT = Path(__file__).resolve().parent.parent
DATASET_DIR = ROOT / "dataset"


def funnel_metrics(df: pd.DataFrame) -> dict:
    imp = int(df["is_impression"].sum())
    clk = int(df["is_click"].sum())
    lk = int(df["is_like"].sum())
    cmt = int(df["is_comment"].sum())
    shr = int(df["is_share"].sum())
    pur = int(df["is_purchase"].sum())
    eng = int(df["is_engagement"].sum())
    tot = int(len(df))
    return {
        "total_events": tot,
        "impressions": imp,
        "clicks": clk,
        "likes": lk,
        "comments": cmt,
        "shares": shr,
        "engagements": eng,
        "purchases": pur,
        "ctr_pct": round(clk / imp * 100, 4) if imp else 0.0,
        "cvr_click_to_purchase_pct": round(pur / clk * 100, 4) if clk else 0.0,
        "cvr_imp_to_purchase_pct": round(pur / imp * 100, 4) if imp else 0.0,
        "engagement_rate_pct": round(eng / imp * 100, 4) if imp else 0.0,
        "unique_users": int(df["user_id"].nunique()),
    }


def group_funnel(df: pd.DataFrame, col: str) -> list:
    rows = []
    for key, grp in df.groupby(col, dropna=False):
        m = funnel_metrics(grp)
        m[col] = str(key)
        rows.append(m)
    return sorted(rows, key=lambda x: x["impressions"], reverse=True)


def chi2_test(df: pd.DataFrame, group_col: str, target_col: str) -> dict:
    # Filter to impressions + target? Or compare click/purchase share across all events / impressions
    ct = pd.crosstab(df[group_col], df[target_col])
    chi2, p, dof, _ = stats.chi2_contingency(ct)
    n = ct.to_numpy().sum()
    min_dim = min(ct.shape) - 1
    cramers_v = float(np.sqrt(chi2 / (n * min_dim))) if min_dim > 0 and n > 0 else 0.0
    return {
        "group_col": group_col,
        "target_col": target_col,
        "chi2": round(float(chi2), 4),
        "dof": int(dof),
        "p_value": round(float(p), 6),
        "cramers_v": round(cramers_v, 6),
    }


def main():
    campaigns = pd.read_csv(DATASET_DIR / "campaigns_clean.csv")
    ads = pd.read_csv(DATASET_DIR / "ads_clean.csv")
    users = pd.read_csv(DATASET_DIR / "users_clean.csv")
    events = pd.read_csv(DATASET_DIR / "ad_events_clean.csv")

    full = events.merge(ads, on="ad_id", how="left").merge(
        campaigns[["campaign_id", "name", "total_budget", "duration_days", "daily_budget", "campaign_theme", "has_ads"]],
        on="campaign_id",
        how="left",
    ).merge(
        users[["user_id", "user_gender", "user_age", "age_group", "country", "location", "primary_interest"]],
        on="user_id",
        how="left",
    )

    overall = funnel_metrics(full)
    total_budget_all = float(campaigns["total_budget"].sum())
    active_campaigns = campaigns[campaigns["has_ads"]]
    total_budget_active = float(active_campaigns["total_budget"].sum())
    inactive_budget = float(campaigns[~campaigns["has_ads"]]["total_budget"].sum())

    overall["total_campaigns"] = int(len(campaigns))
    overall["active_campaigns"] = int(len(active_campaigns))
    overall["inactive_campaigns"] = int((~campaigns["has_ads"]).sum())
    overall["total_ads"] = int(len(ads))
    overall["total_budget_all"] = round(total_budget_all, 2)
    overall["total_budget_active"] = round(total_budget_active, 2)
    overall["inactive_budget"] = round(inactive_budget, 2)
    overall["cpc_active"] = round(total_budget_active / overall["clicks"], 2)
    overall["cpa_active"] = round(total_budget_active / overall["purchases"], 2)
    overall["cpm_active"] = round(total_budget_active / (overall["impressions"] / 1000.0), 2)
    overall["cpc_all"] = round(total_budget_all / overall["clicks"], 2)
    overall["cpa_all"] = round(total_budget_all / overall["purchases"], 2)

    # Breakdowns
    by_platform = group_funnel(full, "ad_platform")
    # Add ad counts per platform
    plat_ads = ads.groupby("ad_platform").size().to_dict()
    for r in by_platform:
        r["ad_count"] = int(plat_ads.get(r["ad_platform"], 0))

    by_ad_type = group_funnel(full, "ad_type")
    type_ads = ads.groupby("ad_type").size().to_dict()
    for r in by_ad_type:
        r["ad_count"] = int(type_ads.get(r["ad_type"], 0))

    # Platform x Ad Type
    plat_type_rows = []
    for (p, t), grp in full.groupby(["ad_platform", "ad_type"]):
        m = funnel_metrics(grp)
        m["ad_platform"] = p
        m["ad_type"] = t
        m["ad_count"] = int(ads[(ads["ad_platform"] == p) & (ads["ad_type"] == t)].shape[0])
        plat_type_rows.append(m)

    by_dow = group_funnel(full, "day_of_week")
    by_tod = group_funnel(full, "time_of_day")
    by_country = group_funnel(full, "country")
    by_age = group_funnel(full, "age_group")
    by_gender = group_funnel(full, "user_gender")
    by_theme = group_funnel(full, "campaign_theme")
    by_window = group_funnel(full, "is_within_campaign_window")
    by_full_match = group_funnel(full, "targeting_full_match")
    by_interest_match = group_funnel(full, "targeting_interest_match")
    by_gender_match = group_funnel(full, "targeting_gender_match")
    by_age_match = group_funnel(full, "targeting_age_match")
    by_collision = group_funnel(full, "is_user_id_collision")

    # Monthly & Daily Trend
    by_month = sorted(group_funnel(full, "event_year_month"), key=lambda x: x["event_year_month"])
    by_week = sorted(group_funnel(full, "event_week_start"), key=lambda x: x["event_week_start"])
    daily_df = (
        full.groupby("event_date")
        .agg(
            total_events=("event_id", "count"),
            impressions=("is_impression", "sum"),
            clicks=("is_click", "sum"),
            purchases=("is_purchase", "sum"),
            engagements=("is_engagement", "sum"),
        )
        .reset_index()
    )
    daily_df["ctr_pct"] = (daily_df["clicks"] / daily_df["impressions"] * 100).round(2)
    daily_stats = {
        "n_days": int(len(daily_df)),
        "avg_daily_events": round(float(daily_df["total_events"].mean()), 2),
        "std_daily_events": round(float(daily_df["total_events"].std()), 2),
        "min_day": daily_df.loc[daily_df["total_events"].idxmin()].to_dict(),
        "max_day": daily_df.loc[daily_df["total_events"].idxmax()].to_dict(),
        "avg_daily_purchases": round(float(daily_df["purchases"].mean()), 2),
    }

    # Campaign-level performance table (all 50 campaigns)
    camp_perf = []
    for _, crow in campaigns.iterrows():
        cid = int(crow["campaign_id"])
        sub = full[full["campaign_id"] == cid]
        m = funnel_metrics(sub) if len(sub) > 0 else {
            "total_events": 0, "impressions": 0, "clicks": 0, "likes": 0, "comments": 0,
            "shares": 0, "engagements": 0, "purchases": 0, "ctr_pct": 0.0,
            "cvr_click_to_purchase_pct": 0.0, "cvr_imp_to_purchase_pct": 0.0,
            "engagement_rate_pct": 0.0, "unique_users": 0,
        }
        b = float(crow["total_budget"])
        m.update({
            "campaign_id": cid,
            "name": crow["name"],
            "campaign_theme": crow["campaign_theme"],
            "start_date": crow["start_date"],
            "end_date": crow["end_date"],
            "duration_days": int(crow["duration_days"]),
            "total_budget": b,
            "daily_budget": float(crow["daily_budget"]),
            "ad_count": int(crow["ad_count"]),
            "has_ads": bool(crow["has_ads"]),
            "cpc": round(b / m["clicks"], 2) if m["clicks"] else None,
            "cpa": round(b / m["purchases"], 2) if m["purchases"] else None,
            "cpm": round(b / (m["impressions"] / 1000.0), 2) if m["impressions"] else None,
        })
        camp_perf.append(m)

    camp_df = pd.DataFrame(camp_perf)
    active_df = camp_df[camp_df["has_ads"]].copy()

    # Correlations at campaign level (active campaigns, n=48)
    corr_results = {}
    for xcol, ycol in [
        ("total_budget", "purchases"),
        ("total_budget", "clicks"),
        ("total_budget", "impressions"),
        ("total_budget", "cpa"),
        ("ad_count", "purchases"),
        ("ad_count", "impressions"),
        ("duration_days", "purchases"),
    ]:
        valid = active_df[[xcol, ycol]].dropna()
        r_p, p_p = stats.pearsonr(valid[xcol], valid[ycol])
        r_s, p_s = stats.spearmanr(valid[xcol], valid[ycol])
        corr_results[f"{xcol}_vs_{ycol}"] = {
            "n": int(len(valid)),
            "pearson_r": round(float(r_p), 4),
            "pearson_p": round(float(p_p), 6),
            "spearman_rho": round(float(r_s), 4),
            "spearman_p": round(float(p_s), 6),
        }

    # Chi-square tests on Click and Purchase proportions (restricted to Impression+Click vs or all events)
    imp_or_click = full[full["event_type"].isin(["Impression", "Click"])]
    imp_or_pur = full[full["event_type"].isin(["Impression", "Purchase"])]
    stat_tests = {
        "click_vs_platform": chi2_test(imp_or_click, "ad_platform", "is_click"),
        "purchase_vs_platform": chi2_test(imp_or_pur, "ad_platform", "is_purchase"),
        "click_vs_ad_type": chi2_test(imp_or_click, "ad_type", "is_click"),
        "purchase_vs_ad_type": chi2_test(imp_or_pur, "ad_type", "is_purchase"),
        "click_vs_time_of_day": chi2_test(imp_or_click, "time_of_day", "is_click"),
        "purchase_vs_time_of_day": chi2_test(imp_or_pur, "time_of_day", "is_purchase"),
        "click_vs_day_of_week": chi2_test(imp_or_click, "day_of_week", "is_click"),
        "purchase_vs_day_of_week": chi2_test(imp_or_pur, "day_of_week", "is_purchase"),
        "click_vs_country": chi2_test(imp_or_click, "country", "is_click"),
        "purchase_vs_country": chi2_test(imp_or_pur, "country", "is_purchase"),
        "click_vs_age_group": chi2_test(imp_or_click, "age_group", "is_click"),
        "purchase_vs_age_group": chi2_test(imp_or_pur, "age_group", "is_purchase"),
        "click_vs_user_gender": chi2_test(imp_or_click, "user_gender", "is_click"),
        "purchase_vs_user_gender": chi2_test(imp_or_pur, "user_gender", "is_purchase"),
        "click_vs_targeting_full_match": chi2_test(imp_or_click, "targeting_full_match", "is_click"),
        "purchase_vs_targeting_full_match": chi2_test(imp_or_pur, "targeting_full_match", "is_purchase"),
    }

    # Top & Bottom 5 campaigns by CPA (among active)
    top5_cpa = active_df.sort_values("cpa", ascending=True).head(5)[
        ["campaign_id", "name", "ad_count", "total_budget", "impressions", "clicks", "purchases", "ctr_pct", "cpa", "cpc"]
    ].to_dict("records")
    bottom5_cpa = active_df.sort_values("cpa", ascending=False).head(5)[
        ["campaign_id", "name", "ad_count", "total_budget", "impressions", "clicks", "purchases", "ctr_pct", "cpa", "cpc"]
    ].to_dict("records")
    top5_purchases = active_df.sort_values("purchases", ascending=False).head(5)[
        ["campaign_id", "name", "ad_count", "total_budget", "impressions", "clicks", "purchases", "ctr_pct", "cpa", "cpc"]
    ].to_dict("records")

    # Ad-level stats
    ad_perf = full.groupby(["ad_id", "campaign_id", "ad_platform", "ad_type"]).agg(
        total_events=("event_id", "count"),
        impressions=("is_impression", "sum"),
        clicks=("is_click", "sum"),
        purchases=("is_purchase", "sum"),
        engagements=("is_engagement", "sum"),
    ).reset_index()
    ad_perf["ctr_pct"] = (ad_perf["clicks"] / ad_perf["impressions"] * 100).round(2)
    ad_perf["cvr_pct"] = (ad_perf["purchases"] / ad_perf["clicks"] * 100).round(2)

    ad_summary_stats = {
        "events_per_ad": ad_perf["total_events"].describe().round(2).to_dict(),
        "purchases_per_ad": ad_perf["purchases"].describe().round(2).to_dict(),
        "ctr_per_ad": ad_perf["ctr_pct"].describe().round(2).to_dict(),
        "top5_ads_by_purchases": ad_perf.sort_values("purchases", ascending=False).head(5).to_dict("records"),
        "bottom5_ads_by_purchases": ad_perf.sort_values("purchases", ascending=True).head(5).to_dict("records"),
    }

    # Primary interest breakdown (by user primary_interest)
    by_user_interest = group_funnel(full, "primary_interest")

    out = {
        "overall": overall,
        "by_platform": by_platform,
        "by_ad_type": by_ad_type,
        "by_platform_ad_type": plat_type_rows,
        "by_day_of_week": by_dow,
        "by_time_of_day": by_tod,
        "by_country": by_country,
        "by_age_group": by_age,
        "by_user_gender": by_gender,
        "by_campaign_theme": by_theme,
        "by_within_window": by_window,
        "by_targeting_full_match": by_full_match,
        "by_targeting_interest_match": by_interest_match,
        "by_targeting_gender_match": by_gender_match,
        "by_targeting_age_match": by_age_match,
        "by_user_id_collision": by_collision,
        "by_month": by_month,
        "by_week": by_week,
        "daily_stats": daily_stats,
        "campaign_correlations": corr_results,
        "statistical_tests": stat_tests,
        "top5_campaigns_by_cpa": top5_cpa,
        "bottom5_campaigns_by_cpa": bottom5_cpa,
        "top5_campaigns_by_purchases": top5_purchases,
        "ad_summary_stats": ad_summary_stats,
        "by_user_primary_interest": by_user_interest,
        "campaign_summary_table": camp_perf,
    }

    out_path = ROOT / "script" / "analysis_summary.json"
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(out, f, indent=2, default=str)
    print("Saved analysis summary to", out_path)
    print("OVERALL:", json.dumps(overall, indent=2))
    print("BY PLATFORM:", json.dumps(by_platform, indent=2))
    print("BY AD TYPE:", json.dumps(by_ad_type, indent=2))
    print("CORRELATIONS:", json.dumps(corr_results, indent=2))
    print("STAT TESTS:", json.dumps(stat_tests, indent=2))


if __name__ == "__main__":
    main()
