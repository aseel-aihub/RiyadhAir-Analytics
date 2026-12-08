# Riyadh Air — Executive Analytics & Intelligence Dashboard

![Python](https://img.shields.io/badge/Python-analytics-3776AB) ![Plotly](https://img.shields.io/badge/Plotly-interactive-3F4F75) ![GitHub Pages](https://img.shields.io/badge/GitHub%20Pages-ready-24292e)

An independent aviation-inspired business intelligence portfolio project developed as a practical application of SDAIA Academy's **Data Visualization and Storytelling** training. It explores ticket pricing, purchases, tourism, satisfaction and complaints across five Saudi destinations.

**Planned live demo:** [GitHub Pages](https://aseel-aihub.github.io/Riyadh-Air-Analytics/) — deployment has not yet been verified. The included `dashboard.html` works as a standalone offline dashboard.

> Educational scenario only. All data are illustrative; this project is not affiliated with, endorsed by, or an official product of Riyadh Air or SDAIA Academy. Destinations are not a verified route list.

## Dashboard preview

![Executive overview](assets/dashboard-preview.png)

[Pricing preview](assets/pricing-preview.png) · [Tourism preview](assets/tourism-preview.png) · [Dark mode](assets/dark-preview.png) · [Mobile preview](assets/mobile-preview.png)

## Business questions

1. Which city has the highest ticket purchases?
2. Which city has the highest ticket price?
3. Which city has the highest satisfaction?
4. Does ticket price relate to ticket purchases?
5. Does ticket price relate to satisfaction?

## Key features

- Six integrated sections: Executive Overview, Pricing & Demand, Tourism Intelligence, Customer Experience, Advanced Analytics, and Data & Methodology.
- Multi-city and week filters, clickable rankings, dynamic metrics and calculated insights.
- Interactive bar, scatter, histogram, box and line charts; shared/free scales; aggregation comparisons; complaint count/rate switching; seasonal index and baseline comparisons; weighted satisfaction reversal.
- Responsive layout, light/dark modes, hover details, chart image export via Plotly and CSV downloads.
- Standalone HTML and static website with locally bundled Plotly; no backend or API key.

## Findings — full illustrative dataset

| Metric | Result |
|---|---:|
| Ticket purchases | 32,810 |
| Tourist visits | 46,150 |
| Purchase-weighted ticket price | SAR 331.68 |
| Mean city-week satisfaction | 4.36 / 5 |
| Full-period complaints | 433 |
| Complaint rate per 1,000 visits | 9.38 |

Jeddah leads purchases (10,910) and complaint count (132). AlUla has the highest weighted price (SAR 505), mean weekly satisfaction (4.49), and complaint rate (17.27 per 1,000 visits). City-week Pearson correlations are −0.233 for price versus purchases and +0.510 for price versus satisfaction. These are descriptive associations, not causal findings or actual airline performance.

An independent annual satisfaction example illustrates Simpson's paradox: each city improves by 0.1 points, but respondent-weighted overall satisfaction falls from 4.40 to 4.19 as the respondent mix changes. The independent historical tourism example totals 201,200, 222,000 and 252,000 visits in 2023–2025.

## Analytical workflow

Business questions → fixed datasets → validation → one-to-one join (date + city) → aggregation → descriptive analysis → interactive visualization → executive insights.

The 60-row core dataset represents five cities × 12 weeks starting January 6–March 24, 2025. Complaints cover the full 12 weeks. Monthly destination trends (no assigned year), historical aggregate tourism (2023–2025), and annual satisfaction (2024–2025) are separate educational scenarios, not reconcilable records from the same population. Weekly satisfaction is an unweighted mean of city-week means; annual satisfaction uses respondent weights. Visitor counts are visits, not necessarily unique people.

See [data dictionary](data/data_dictionary.md), [methodology](docs-methodology/analytical-methodology.md), [lab coverage](docs-methodology/lab-coverage.md), [limitations](docs-methodology/data-limitations.md), and [verification report](docs-methodology/verification-report.md).

## Technology and local execution

Python, Pandas, NumPy, Plotly Express, HTML, CSS and vanilla JavaScript. The Python builder calculates reference metrics, writes CSV/JSON, and bundles the static interface. The browser recalculates filtered statistics using equivalent formulas. The optional Colab notebook provides 20 interactive training figures in one principal code cell; the production interface uses compact panels and mode selectors instead.

```bash
git clone https://github.com/aseel-aihub/Riyadh-Air-Analytics.git
cd Riyadh-Air-Analytics
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python build_dashboard.py
python -m unittest discover -s tests -v
```

On Windows, activate with `.venv\Scripts\activate`. Open `dashboard.html` in a browser. Alternatively serve the static website locally with `python -m http.server 8000 --directory docs` and open `http://localhost:8000/`. No Python server is required for the published site.

## Publish to GitHub Pages

1. Create a public repository called `Riyadh-Air-Analytics` under `aseel-aihub`.
2. Push this project to `main`.
3. In Settings → Pages, choose Deploy from a branch, `main`, `/docs`, and Save.
4. Verify the public URL, all assets, filters and charts before describing the demo as live.

See [GitHub Pages documentation](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site).

## Design references and learning outcomes

The design draws on [Power BI guidance](https://learn.microsoft.com/en-us/power-bi/create-reports/service-dashboards-design-tips), [Tableau best practices](https://help.tableau.com/current/pro/desktop/en-us/dashboards_best_practices.htm), [IBCS principles](https://www.ibcs.com/IBCS/), [WCAG 2.2](https://www.w3.org/TR/WCAG22/), [IATA WATS](https://www.iata.org/en/services/data/market-data/world-air-transport-statistics/), and [Plotly](https://plotly.com/python/interactive-html-export/). References are design guidance, not data sources, formal certification, or evidence of endorsement. The project demonstrates data preparation, integration, descriptive statistics, correlation, aggregation effects, visualization integrity and executive data storytelling.

## Future improvements

Verified aviation and tourism data, authorized live feeds, validated forecasting and pricing models, additional customer experience measures, full-interface Arabic localization and formal accessibility review. None is claimed as currently implemented.

**Author:** Aseel Alqahtani · Information Systems student · [GitHub](https://github.com/aseel-aihub)

### Chart language

Use **EN / AR** next to the theme control to switch analytical chart labels, legends, tooltips, and related explanations between English and Arabic. English is the default; the preference is stored locally when browser storage is available. Navigation and source datasets remain unchanged.
