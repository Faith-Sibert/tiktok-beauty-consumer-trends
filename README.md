# tiktok-beauty-consumer-trends
exploratory data analysis of TikTok beauty trends, engagement rates, and consumer habits using Python and Tableau.
## Dashboard Preview
![TikTok Beauty Consumer Trends Dashboard](dashboard_preview.png)
# TikTok Beauty Consumer Trends Analysis

An end-to-end data analytics and visualization project exploring simulated TikTok beauty engagement metrics across **1,000 videos**, **4 categories** (*Body Care*, *Haircare*, *Makeup*, *Skincare*), and **5 content formats** (*GRWM*, *Dupes*, *Review*, *Tutorial*, *Routine*).

## Dashboard Preview

![TikTok Beauty Consumer Trends Dashboard](Dashboard/dashboard_preview.png)

## Key Insights
- **Format Performance:** **GRWM** (8.72% avg. engagement) and **Dupes** (8.24% avg. engagement) outperform the overall average (7.24%), beating *Review*, *Tutorial*, and *Routine*.
- **Category Reach:** **Makeup** (199,524 avg. views) and **Body Care** (181,829 avg. views) lead typical reach compared to *Haircare* and *Skincare*.
- **Product Highlights:** High-engagement product types span *Makeup* and *Skincare* staples, with interactive cross-filtering enabled from the format chart to inspect category and product shifts dynamically.

## Repository Structure
- `analyze_tiktok_beauty.py` — Data cleaning, feature/metric engineering, and summary analysis in Python.
- `tiktok_beauty_data_cleaned.csv` — Cleaned dataset (1,000 rows) used for Tableau modeling.
- `Dashboard/tiktok_beauty_dashboard.twbx` — Packaged Tableau workbook with custom worksheets and cross-filtering.
- `Dashboard/dashboard_preview.png` — Exported dashboard preview image.

## Tools & Stack
- **Python** (`pandas`, Xcode / Terminal)
- **Tableau** (reference lines, calculated highlight fields, dual-axis lollipop chart, treemap, custom tooltips, interactive dashboard actions)

## How to View
1. Open `Dashboard/tiktok_beauty_dashboard.twbx` in Tableau Desktop or Tableau Public.
2. Click any content format bar (e.g., **GRWM**) on the dashboard to cross-filter the reach and product views; click again to reset.
