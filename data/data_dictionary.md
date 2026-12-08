# Data dictionary

All data are fixed illustrative scenarios. Dates in the core dataset are week starts; city denotes the Saudi destination. Counts are nonnegative; prices are positive SAR; satisfaction is on the 1–5 scale.

| File | Grain | Fields |
|---|---|---|
| ticket_sales.csv | city-week | date, city, ticket_purchases (count), ticket_price_sar (weekly average) |
| tourism_satisfaction.csv | city-week | date, city, visitors (visits), satisfaction (weekly mean score) |
| joined_dataset.csv | city-week | all fields of the two originals joined on date + city |
| tourist_complaints.csv | city, full 12 weeks | city, complaints (count), visitors (full-period visits), rate (per 1,000 visits) |
| published_complaint_types.csv | AlUla category, full period | complaint_type, complaints, visitors, rate, status; withheld counts/rates are null |
| monthly_destination_arrivals.csv | city-month, independent no-year scenario | city, month, month_number, visitors |
| historical_tourism.csv | month-year, separate all-city aggregate scenario | date, year, month, month_number, visitors, baseline (10% assumed annual growth), year_growth (%), excess (%), seasonal_index (within-year normalized monthly visits; chart uses 2023) |
| annual_satisfaction.csv | city-year, independent 2024–25 example | city, year, satisfaction, respondents |

No individual passenger, seat capacity, itinerary, flight operation, revenue recognition, or unique visitor identifier is supplied. The datasets cannot be used to infer these quantities. Do not combine independent scenarios. The educational complaint category threshold is 10 complaints and 1,000 visits; two source values are intentionally omitted from the public repository.
