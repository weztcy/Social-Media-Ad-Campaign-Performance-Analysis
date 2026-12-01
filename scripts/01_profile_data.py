"""Stage 2-3: Data Understanding, Profiling, Parity & Quality Assessment."""
import json
import sqlite3
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
DATASET_DIR = ROOT / "dataset"

def check_sqlite_csv_parity():
    conn = sqlite3.connect(DATASET_DIR / "ad_campaign_db.sqlite")
    parity = {}
    for tbl, csv_name in [
        ("campaigns", "campaigns.csv"),
        ("ads", "ads.csv"),
        ("users", "users.csv"),
        ("ad_events", "ad_events.csv"),
    ]:
        df_csv = pd.read_csv(DATASET_DIR / csv_name)
        df_sql = pd.read_sql_query(f"SELECT * FROM {tbl}", conn)
        same_shape = df_csv.shape == df_sql.shape
        same_cols = list(df_csv.columns) == list(df_sql.columns)
        # Compare sorted or exact values after aligning dtypes
        exact_equal = df_csv.equals(df_sql)
        if not exact_equal and same_shape and same_cols:
            # Check string-normalized equality
            s_csv = df_csv.fillna("__NA__").astype(str)
            s_sql = df_sql.fillna("__NA__").astype(str)
            exact_equal = s_csv.equals(s_sql)
        parity[tbl] = {
            "csv_shape": list(df_csv.shape),
            "sql_shape": list(df_sql.shape),
            "same_cols": same_cols,
            "exact_equal": exact_equal,
        }
    conn.close()
    return parity


def profile_dataframe(df: pd.DataFrame, name: str, pk: str):
    info = {
        "rows": int(len(df)),
        "cols": int(df.shape[1]),
        "exact_duplicate_rows": int(df.duplicated().sum()),
        "pk": pk,
        "pk_unique": int(df[pk].nunique(dropna=False)),
        "pk_duplicates": int(df[pk].duplicated().sum()),
        "columns": {},
    }
    for col in df.columns:
        s = df[col]
        null_cnt = int(s.isna().sum())
        blank_cnt = int((s.astype(str).str.strip() == "").sum()) if s.dtype == object else 0
        col_info = {
            "dtype": str(s.dtype),
            "null_count": null_cnt,
            "null_pct": round(null_cnt / len(df) * 100, 4),
            "blank_count": blank_cnt,
            "nunique": int(s.nunique(dropna=True)),
        }
        if pd.api.types.is_numeric_dtype(s):
            desc = s.describe()
            q1, q3 = float(s.quantile(0.25)), float(s.quantile(0.75))
            iqr = q3 - q1
            low, high = q1 - 1.5 * iqr, q3 + 1.5 * iqr
            outliers = int(((s < low) | (s > high)).sum())
            col_info.update({
                "min": float(desc["min"]),
                "q1": q1,
                "median": float(s.median()),
                "mean": round(float(desc["mean"]), 4),
                "std": round(float(desc["std"]), 4),
                "q3": q3,
                "max": float(desc["max"]),
                "iqr_bounds": [round(low, 4), round(high, 4)],
                "iqr_outlier_count": outliers,
                "iqr_outlier_pct": round(outliers / len(df) * 100, 4),
            })
        else:
            vc = s.value_counts(dropna=False).head(10).to_dict()
            col_info["top_values"] = {str(k): int(v) for k, v in vc.items()}
        info["columns"][col] = col_info
    return info


def main():
    campaigns = pd.read_csv(DATASET_DIR / "campaigns.csv")
    ads = pd.read_csv(DATASET_DIR / "ads.csv")
    users = pd.read_csv(DATASET_DIR / "users.csv")
    ad_events = pd.read_csv(DATASET_DIR / "ad_events.csv")

    report = {
        "parity": check_sqlite_csv_parity(),
        "tables": {
            "campaigns": profile_dataframe(campaigns, "campaigns", "campaign_id"),
            "ads": profile_dataframe(ads, "ads", "ad_id"),
            "users": profile_dataframe(users, "users", "user_id"),
            "ad_events": profile_dataframe(ad_events, "ad_events", "event_id"),
        },
    }

    # Referential integrity & business logic checks
    campaigns["start_dt"] = pd.to_datetime(campaigns["start_date"])
    campaigns["end_dt"] = pd.to_datetime(campaigns["end_date"])
    campaigns["calc_duration"] = (campaigns["end_dt"] - campaigns["start_dt"]).dt.days
    duration_mismatch = int((campaigns["calc_duration"] != campaigns["duration_days"]).sum())

    ads_orphan_camp = int((~ads["campaign_id"].isin(campaigns["campaign_id"])).sum())
    events_orphan_ad = int((~ad_events["ad_id"].isin(ads["ad_id"])).sum())
    events_orphan_user = int((~ad_events["user_id"].isin(users["user_id"])).sum())

    # Check campaigns without ads, ads without events, users without events
    camp_no_ads = int((~campaigns["campaign_id"].isin(ads["campaign_id"])).sum())
    ads_no_events = int((~ads["ad_id"].isin(ad_events["ad_id"])).sum())
    users_no_events = int((~users["user_id"].isin(ad_events["user_id"])).sum())

    # Check user age vs age_group consistency
    def expected_age_group(age):
        if age <= 17:
            return "16-17" if age >= 16 else "<18"
        elif age <= 24:
            return "18-24"
        elif age <= 34:
            return "25-34"
        elif age <= 44:
            return "35-44"
        elif age <= 54:
            return "45-54"
        else:
            return "55+"

    age_groups_actual = users[["user_age", "age_group"]].drop_duplicates()
    age_group_ranges = (
        users.groupby("age_group")["user_age"].agg(["min", "max", "count"]).to_dict("index")
    )

    # Check timestamp vs day_of_week and time_of_day consistency
    ts = pd.to_datetime(ad_events["timestamp"])
    actual_dow = ts.dt.day_name()
    dow_mismatch = int((actual_dow != ad_events["day_of_week"]).sum())
    tod_hours = ts.dt.hour
    tod_ranges = (
        pd.DataFrame({"time_of_day": ad_events["time_of_day"], "hour": tod_hours})
        .groupby("time_of_day")["hour"]
        .agg(["min", "max", "count"])
        .to_dict("index")
    )

    # Check events outside campaign start_date / end_date!
    ev_merged = ad_events[["event_id", "ad_id", "timestamp"]].merge(
        ads[["ad_id", "campaign_id"]], on="ad_id", how="left"
    ).merge(
        campaigns[["campaign_id", "start_date", "end_date"]], on="campaign_id", how="left"
    )
    ev_date = pd.to_datetime(ev_merged["timestamp"]).dt.normalize()
    ev_start = pd.to_datetime(ev_merged["start_date"])
    ev_end = pd.to_datetime(ev_merged["end_date"])
    before_start = int((ev_date < ev_start).sum())
    after_end = int((ev_date > ev_end).sum())

    # Check duplicate user_id + ad_id + timestamp + event_type
    semantic_dup_events = int(
        ad_events.duplicated(subset=["ad_id", "user_id", "timestamp", "event_type"]).sum()
    )
    # Check duplicate campaign names
    dup_camp_names = int(campaigns["name"].duplicated().sum())

    # Check whitespace issues in string columns
    whitespace_issues = {}
    for name, df in [("campaigns", campaigns), ("ads", ads), ("users", users), ("ad_events", ad_events)]:
        for col in df.select_dtypes(include="object").columns:
            s = df[col].dropna().astype(str)
            ws = int((s != s.str.strip()).sum())
            if ws > 0:
                whitespace_issues[f"{name}.{col}"] = ws

    report["integrity_and_consistency"] = {
        "campaigns_duration_mismatch": duration_mismatch,
        "campaigns_nonpositive_budget": int((campaigns["total_budget"] <= 0).sum()),
        "campaigns_duplicate_names": dup_camp_names,
        "ads_orphan_campaign_id": ads_orphan_camp,
        "events_orphan_ad_id": events_orphan_ad,
        "events_orphan_user_id": events_orphan_user,
        "campaigns_with_zero_ads": camp_no_ads,
        "ads_with_zero_events": ads_no_events,
        "users_with_zero_events": users_no_events,
        "users_age_group_ranges": {str(k): {kk: int(vv) for kk, vv in v.items()} for k, v in age_group_ranges.items()},
        "events_day_of_week_mismatch": dow_mismatch,
        "events_time_of_day_hour_ranges": {str(k): {kk: int(vv) for kk, vv in v.items()} for k, v in tod_ranges.items()},
        "events_before_campaign_start": before_start,
        "events_after_campaign_end": after_end,
        "events_semantic_duplicates_ad_user_ts_type": semantic_dup_events,
        "whitespace_issues": whitespace_issues,
        "campaign_date_range": [str(campaigns["start_date"].min()), str(campaigns["end_date"].max())],
        "event_timestamp_range": [str(ad_events["timestamp"].min()), str(ad_events["timestamp"].max())],
    }

    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
