from pathlib import Path
import pandas as pd

base_dir = Path(__file__).resolve().parent.parent
csv_path = base_dir / "Data" / "tiktok_beauty_data.csv"

df = pd.read_csv(csv_path)
print("Shape:", df.shape)
print("Missing before cleaning:\n", df.isnull().sum())

# Clean missing comments and engineer engagement metrics
df["comments"] = df["comments"].fillna(0).astype(int)
df["total_interactions"] = df["likes"] + df["comments"] + df["shares"]
df["engagement_rate_pct"] = ((df["total_interactions"] / df["views"]) * 100).round(2)

print("\nAvg by category:\n", df.groupby("category")[["views", "total_interactions", "engagement_rate_pct"]].mean().round(2))
print("\nAvg by format:\n", df.groupby("content_format")[["views", "engagement_rate_pct"]].mean().round(2))

out_path = base_dir / "Data" / "tiktok_beauty_data_cleaned.csv"
df.to_csv(out_path, index=False)
print("\nSaved:", out_path)

