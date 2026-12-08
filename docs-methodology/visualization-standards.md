# Visual reporting review

Guidance references supplied in the brief: [Power BI](https://learn.microsoft.com/en-us/power-bi/create-reports/service-dashboards-design-tips), [Tableau](https://help.tableau.com/current/pro/desktop/en-us/dashboards_best_practices.htm), [IBCS](https://www.ibcs.com/IBCS/), [WCAG 2.2](https://www.w3.org/TR/WCAG22/), [IATA WATS](https://www.iata.org/en/services/data/market-data/world-air-transport-statistics/), [ICAO aviation studies](https://www.icao.int/sustainability/databases-and-studies). The brief also references ISO 24896:2026; its full standard was not assessed. These links are references, not claims that the complete standards were inspected or satisfied.

| Check | Status | Evidence / qualification |
|---|---|---|
| Executive KPIs before detailed views | Passed | Overview screenshot |
| Zero-based quantitative bar axes | Passed | Plotly layout; correlation bars use signed -1.15 to 1.15 |
| Consistent city color mapping | Passed | Same Okabe–Ito mapping in city-series views; annual grouped bars encode years, not cities |
| Shared scales / independent scales disclosed | Passed | Common 0–9,000 range; free scale per city; browser state tests |
| Units and scopes | Passed | Chart titles, axis titles and notes |
| No unsupported real-world claims | Passed | Educational disclaimer, scenario labels |
| Responsive layout | Passed (limited) | Chromium 1440px desktop and 390px mobile checks |
| Dark theme | Passed (limited) | Chromium dark overview screenshot |
| Keyboard controls | Implemented; formal test not completed | Native input, select, buttons, focus styles |
| Screen-reader usability, color contrast audit | Not tested | Text summaries and semantic elements are included; full WCAG audit required |
| Formal IBCS / ISO certification | Not applicable | Independent project; no assessment by certifier |
| Safari compatibility | Not tested | No Safari runtime available |
