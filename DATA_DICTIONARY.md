# Data Dictionary — TikTok Beauty Consumer Trends Analysis

This document defines the fields, data types, and business rules used in the simulated **1,000-row** TikTok beauty dataset powering the Tableau dashboard (`tiktok_beauty_dashboard.twb`).

## Dataset Overview
- **Grain:** One row per simulated beauty video record.
- **Record Count:** 1,000 rows (simulated prototyping dataset; not a live TikTok API export).
- **Primary Visuals:** Engagement by format (with 8%+ highlight threshold and 7.24% overall average reference line), category reach, and product-type treemap.

## Schema & Field Definitions

| Field Name | Type | Allowed Values / Range | Description |
| :--- | :--- | :--- | :--- |
| `video_id` | String / ID | Unique identifier | Internal identifier for each simulated video entry. |
| `category` | String | `Body Care`, `Haircare`, `Makeup`, `Skincare` | High-level beauty vertical used to group reach and product comparisons. |
| `content_format` | String | `GRWM`, `Dupes`, `Review`, `Tutorial`, `Routine` | Creator video format used for engagement comparisons and cross-filtering. |
| `product_type` | String | e.g., `Tinted Moisturizer`, `Tubing Mascara`, `Lip Oil`, `Cream Blush`, `Barrier Cream`, `Hydrating Serum`, `Exfoliating Toner`, `Under-Eye Patches`, `Body Oil`, `Heat Protectant` | Specific beauty item featured in the video; drives treemap tiles. |
| `views` | Integer | Non-negative count | Total views recorded for the video; drives category reach metrics (e.g., `Makeup` at 199,524 avg., `Body Care` at 181,829 avg.). |
| `engagement_rate` | Float / Percentage | `0.0%`–`100.0%` (typical ~`6%`–`9%` averages) | Engagement relative to views; determines treemap tile size and the `8%+` top-performer highlight flag. |

## Derived / Dashboard Metrics & Rules
- **Overall Average Engagement Reference Line:** `7.24%` across the dataset, used as the baseline in the format comparison view.
- **Top-Performer Highlight Threshold:** Formats averaging **8.00%+** engagement (`GRWM` at `8.72%`, `Dupes` at `8.24%`) are visually emphasized against standard tiers (`Review`, `Tutorial`, `Routine`).
- **Cross-Filtering Behavior:** Selecting a `content_format` filters downstream category reach and `product_type` treemap views; clearing resets to the full 1,000-row scope.

## Caveats & Limitations
- **Simulated Source:** Because rows are synthetic, exact values should not be cited as live TikTok benchmarks.
- **Missing Normalization:** No creator-follower tier, posting-time window, or sound-trend weighting is included yet.
