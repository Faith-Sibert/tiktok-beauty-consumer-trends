# TikTok Beauty Consumer Trends Analysis

An end-to-end data analytics and visualization project exploring simulated TikTok beauty engagement metrics across **1,000 videos**, **4 categories** (*Body Care*, *Haircare*, *Makeup*, *Skincare*), and **5 content formats** (*GRWM*, *Dupes*, *Review*, *Tutorial*, *Routine*).

## Dashboard Preview

![TikTok Beauty Consumer Trends Dashboard](dashboard_preview.png)

## Key Insights
- **Format Performance:** **GRWM** (8.72% avg. engagement) and **Dupes** (8.24% avg. engagement) outperform the overall average (7.24%), beating *Review*, *Tutorial*, and *Routine*.
- **Category Reach:** **Makeup** (199,524 avg. views) and **Body Care** (181,829 avg. views) lead typical reach compared to *Haircare* and *Skincare*.
- **Product Highlights:** High-engagement product types span *Makeup* and *Skincare* staples, with interactive cross-filtering enabled from the format chart to inspect category and product shifts dynamically.

## Repository Structure
- `tiktok_beauty_dashboard.twb` — Tableau workbook with custom worksheets and cross-filtering.
- `dashboard_preview.png` — Exported dashboard preview image.

## Tools & Stack
- **Python** (`pandas`, Xcode / Terminal)
- **Tableau** (reference lines, calculated highlight fields, dual-axis lollipop chart, treemap, custom tooltips, interactive dashboard actions)

## How to View
1. Open `tiktok_beauty_dashboard.twb` in Tableau Desktop or Tableau Public.
2. Click any content format bar (e.g., **GRWM**) on the dashboard to cross-filter the reach and product views; click again to reset.
