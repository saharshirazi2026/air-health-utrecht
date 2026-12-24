# Geospatial Environmental & Public Health Data Analysis – Utrecht
[🚀 Live Interactive Dashboard](https://air-health-utrecht-w4tfjwgl2plwlwqipu92pf.streamlit.app/)

## Project Overview

This project explores the relationships between environmental conditions, socioeconomic factors, and public health indicators in Utrecht, the Netherlands, through Python-based data analysis, geospatial data integration, and dashboard visualization.

The project was developed as part of the MSc Data-Driven Design programme at HU University of Applied Sciences Utrecht.

## Dashboard Features

- Interactive analysis of 106 Utrecht neighbourhoods
- Comparative geospatial maps
- Interactive choropleth visualizations
- Statistical correlation analysis
- Neighbourhood-level health comparisons
- Interactive scatter plots and performance indicators
- Visual storytelling for public health data
- Data-driven insights for the GGD Utrecht public health team

## Research Objective

To investigate the relationships between environmental conditions, socioeconomic factors, and self-reported public health across 106 neighbourhoods in Utrecht.

The analysis focuses on:

- Air pollution (NO₂ concentration)
- Green spaces (trees per hectare)
- Financial difficulties
- Age demographics
- Public health indicators
- Neighbourhood-level differences

## Technical Skills & Technologies

### Programming & Libraries
- Python
- Pandas
- GeoPandas
- Streamlit
- Plotly

### Geospatial Data Analysis
- Geographic Information Systems (GIS)
- Geospatial Data Processing
- GeoJSON
- Spatial Data Visualization
- Interactive Choropleth Mapping
- Coordinate Reference Systems (CRS)

### Data Science & Analytics
- Multi-source Data Integration
- Data Cleaning and Preprocessing
- Exploratory Data Analysis (EDA)
- Statistical Analysis
- Correlation Analysis
- Interactive Dashboard Development
- Data-driven Decision Support

## Methodology

1. Data Collection: Collecting environmental, socioeconomic, public health, and geographical datasets.
2. Data Preprocessing: Cleaning and preparing datasets for analysis.
3. Data Integration: Combining datasets from multiple sources.
4. Geospatial Data Processing: Working with geographical neighbourhood boundaries and spatial datasets.
5. Exploratory Data Analysis: Investigating relationships between environmental and public health indicators.
6. Dashboard Development: Presenting data through visualizations to support data-driven insights.

## Key Findings

The exploratory analysis identified the following correlations with self-reported good health across Utrecht neighbourhoods:

| Indicator | Correlation (r) |
|---|---:|
| Financial difficulties | -0.70 |
| Trees per hectare | -0.39 |
| NO₂ concentration | +0.12 |

Financial difficulties showed the strongest negative association with self-reported good health among the examined indicators.

These findings represent statistical associations and do not establish causal relationships.

## Data Sources

This project integrates multiple publicly available environmental, socioeconomic, health, and geospatial datasets:

- [RIVM / CBS – Neighbourhood Health Survey (2024)](https://data.overheid.nl/dataset/70128-gezondheid-per-wijk-en-buurt--2012-2016-2020-2022-2024--indeling-2024-)
- [RIVM – NO₂ Air Pollution Data (2025)](https://data.overheid.nl/en/dataset/65788-stikstofdioxide--no2--grootschalige-concentratiekaarten-nederland--inspire-as-is-dataset-)
- [Municipality of Utrecht – Tree Register (2020)](https://data.overheid.nl/dataset/utrecht-bomen)
- [CBS – Neighbourhood Boundaries (2024)](https://www.cbs.nl/nl-nl/dossier/nederland-regionaal/geografische-data/wijk-en-buurtkaart-2024)

## Repository Structure

* dashboard.py — Python dashboard application
* buurten_utrecht.geojson — Utrecht neighbourhood boundaries
* dashboard_data.geojson — Geospatial dashboard dataset
* requirements.txt — Python dependencies
* README.md — Project documentation

## Installation & Usage

Clone the repository:

```bash
git clone https://github.com/saharshirazi2026/air-health-utrecht.git
cd air-health-utrecht
```

Install the required dependencies:

```bash
pip install -r requirements.txt
```

Launch the interactive Streamlit dashboard:

```bash
streamlit run dashboard.py
```

## Limitations

The analysis explores potential associations between environmental factors and public health indicators. These relationships do not necessarily imply causation. Data availability, quality, and geographical resolution may influence the results.

## Future Development

* AI-assisted geospatial data analysis
* Machine learning for predictive modelling
* Automated data integration
* Large Language Model (LLM) integration for natural language queries
* Explainable AI for data-driven decision support

## Author

Sahar Shirazi

MSc Data-Driven Design — HU University of Applied Sciences Utrecht

MSc Applied Mathematics
