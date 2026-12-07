# Gold as a Safe-Haven Asset: An Exploratory Data Analysis

## Project Overview

This project investigates the historical relationship between gold and European equity markets, focusing on whether gold exhibits safe-haven characteristics during periods of financial uncertainty.

The study compares gold prices with the EURO STOXX 50 index over the period 2015–2025, using daily financial data.

A particular focus is placed on examining the time-varying relationship between the two assets through rolling correlation analysis.

## Research Questions

1. How did gold and European equities perform between 2015 and 2025?
2. Which asset exhibited greater price fluctuations?
3. How has the correlation between gold and European equities evolved over time?
4. Did gold behave differently during periods of negative equity market returns?

## Dataset

| Variable | Instrument | Source |
|---|---|---|
| Gold prices | COMEX Gold Futures (GC=F) | Yahoo Finance |
| Equity market | EURO STOXX 50 (^STOXX50E) | Yahoo Finance |
| Exchange rate | EUR/USD (EURUSD=X) | Yahoo Finance |

Gold futures prices are converted from USD to EUR to establish a common currency basis.

**Study period:** January 2015 – December 2025

**Frequency:** Daily

## Methodology

The project uses exploratory data analysis and descriptive statistical techniques.

Key analytical methods include:

- Financial data extraction using yfinance
- Data cleaning and preprocessing
- Currency conversion
- Daily and cumulative return calculations
- Descriptive statistics
- Return distribution analysis
- Correlation analysis
- 60-trading-day rolling correlation
- Comparative visualisation

## Technologies

- Python
- Jupyter Notebook
- pandas
- NumPy
- yfinance
- Matplotlib
- Seaborn
- Plotly
- scikit-learn

## Repository Structure

```text
gold-safe-haven-analysis/
│
├── notebooks/
├── data/
│   ├── raw/
│   └── processed/
├── figures/
├── reports/
├── scripts/
├── .github/
│   └── workflows/
├── README.md
├── requirements.txt
└── .gitignore
```

## Limitations

- Gold futures prices are used as a proxy for gold market prices rather than physical spot prices.
- The EURO STOXX 50 price index does not include reinvested dividends.
- Historical relationships do not establish causal relationships or guarantee future performance.
- Rolling correlation measures changing linear association, not safe-haven status by itself.

## Project Status

In progress.

## Academic Context

Developed as a group project for Computer Science with Python, MSc Quantitative Finance and Insurance, University of Turin.

## Disclaimer

This project is intended for educational and academic research purposes only. It does not constitute investment advice.