# Analytical methodology

## Grain and integration
The core table uses 12 Monday week starts and five destinations. Pandas creates the two source tables and performs a validated one-to-one left join on date and city. All 60 rows match. Required fields, valid satisfaction ranges, positive prices, nonnegative counts and unique keys are checked.

## Metrics
- Purchases and visits: sums over selected core records.
- Purchase-weighted price: sum(price × purchases) / sum(purchases).
- Weekly satisfaction: arithmetic mean of city-week scores, not weighted by passengers.
- Price distribution: city-week averages, not individual transaction prices. Descriptive mean, median, sample standard deviation and IQR use unweighted observations.
- Pearson correlation: paired selected records; at least three nonconstant observations. No causal interpretation.
- Aggregation: group by week or week-start month, sum purchases and weight prices by purchases. Satisfaction uses means of the underlying city-week records. Monthly analysis has at most three points.
- Complaints: sum counts / sum corresponding full-period visits × 1,000. Date filters do not change this panel.
- Seasonality: 2023 monthly visits / 2023 mean monthly visits. Baseline = base-year month × 1.10^(year − 2023); deviation = (scenario/baseline − 1) × 100. YoY compares corresponding months; first-year YoY is unavailable.
- Annual satisfaction: respondent-weighted mean of selected destinations; the independent example demonstrates composition effects.

## Interactivity
Core filters update the selected weekly records. Complaint, monthly city and annual satisfaction scenarios support destination filters, but not the weekly date filter. Historical aggregate tourism is city-independent. Its line chart has a separate year selector. Clicking city ranking bars filters to that destination. Reset restores the default scope and analytical modes. Hover and Plotly export are available in charts; CSV exports use the current core selection or explicitly labeled full source data.

Python is the reference implementation and notebook source. JavaScript provides browser-side filtering and equivalent arithmetic; no model or external AI service is required. Public complaint category data omit withheld counts and rates before export.
