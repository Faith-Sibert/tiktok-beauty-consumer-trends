# TikTok Beauty Consumer Trends Analysis

An end-to-end data analytics and visualization project exploring simulated TikTok beauty engagement metrics across **1,000 videos**, **4 categories** (*Body Care*, *Haircare*, *Makeup*, *Skincare*), and **5 content formats** (*GRWM*, *Dupes*, *Review*, *Tutorial*, *Routine*).

## Dashboard Preview

![TikTok Beauty Consumer Trends Dashboard](dashboard_preview.png)

## Executive Summary & Key Insights
- **Format Performance:** **GRWM** (8.72% avg. engagement) and **Dupes** (8.24% avg. engagement) outperform the overall average (7.24%), ahead of *Review* (6.47%), *Tutorial* (6.40%), and *Routine* (6.39%).
- **Category Reach:** **Makeup** (199,524 avg. views) and **Body Care** (181,829 avg. views) lead typical reach compared to *Haircare* (155,481) and *Skincare* (163,004).
- **Product Highlights:** Top-performing product types cluster in *Makeup* (*Tinted Moisturizer*, *Tubing Mascara*, *Lip Oil*, *Cream Blush*) and *Skincare* (*Barrier Cream*, *Hydrating Serum*, *Exfoliating Toner*, *Under-Eye Patches*), while *Body Care* and *Haircare* anchor steady secondary engagement.
- **Interactive Exploration:** Cross-filtering connects the format chart to reach and product views so stakeholders can test whether high-engagement formats shift category leaders.

## Methodology & Design Choices
- **Highlight Threshold:** A calculated highlight field flags top-performing formats at **8%+ engagement**, pairing a reference line for the overall average (7.24%) with color contrast so viewers spot outliers immediately.
- **Visual Hierarchy:**
  - *Bar + Reference Line:* Compares format engagement rates against the portfolio baseline.
  - *Dot/Lollipop Reach View:* Contrasts average views across categories without cluttering axis labels.
  - *Treemap:* Encodes engagement rate by size and average views by color to surface high-leverage product/category pairs at a glance.
- **Data Note:** Metrics are based on a simulated 1,000-row beauty dataset built for analytics practice and dashboard prototyping rather than live TikTok API pulls.
- **Schema Reference:** See [DATA_DICTIONARY.md](DATA_DICTIONARY.md) for field types, thresholds, and simulation caveats.

## Repository Structure
- `README.md` — Project overview, analytical takeaways, and dashboard documentation.
- `DATA_DICTIONARY.md` — Field definitions, metric rules, and dataset caveats.
- `dashboard_preview.png` — Exported widescreen preview of the Tableau dashboard.
- `tiktok_beauty_dashboard.twbx` — Packaged Tableau workbook with bundled data extract (recommended).
- `tiktok_beauty_dashboard.twb` — Unpackaged Tableau workbook XML definition (kept for reference).
- `analyze_tiktok_beauty.py` — Python data cleaning and analysis script.
- `tiktok_beauty_data_cleaned.csv` — Cleaned 1,000-row dataset used for modeling and visualization.

## Tools & Stack
- **Data Prep & Analysis:** Python (`pandas`), macOS Terminal / Jupyter workflow
- **BI & Visualization:** Tableau (calculated highlight fields, reference lines, treemap encoding, custom tooltips, dashboard filter actions)
- **Version Control:** GitHub

## How to View & Interact
1. Download `tiktok_beauty_dashboard.twbx` and open it in Tableau Desktop or Tableau Public.
2. Click any content format bar (e.g., **GRWM** or **Dupes**) to cross-filter the category reach and product treemap views; click again to clear.
3. Hover over treemap tiles to inspect category/product pairings alongside engagement and view metrics.

## Next Steps / Completed Milestones
- [x] Export and upload a packaged workbook (`.twbx`) so data extracts travel with the file.
- [x] Add the Python cleaning/EDA script (`analyze_tiktok_beauty.py`), cleaned CSV (`1,000` rows), and `DATA_DICTIONARY.md`.
- [ ] Document additional limitations (timeframe assumptions, creator-tier normalization).
