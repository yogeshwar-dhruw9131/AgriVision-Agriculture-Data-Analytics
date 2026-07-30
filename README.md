# AgriVision – Smart Crop Production Analytics Dashboard

AgriVision is a professional agricultural analytics project designed to transform crop production data into actionable business insights. The project combines synthetic yet realistic agricultural datasets with Python-based data cleaning, exploratory analysis, professional visualizations, and an interactive Plotly dashboard.

## Project Overview

This project helps answer critical questions such as:
- Which crop has the highest production?
- Which state produces the highest yield?
- Which season performs best?
- How does rainfall affect crop production?
- How does temperature impact yield?
- Which crop generates the highest profit?
- What are the production trends over the years?

## Objectives

- Build a complete end-to-end data analytics workflow.
- Generate a realistic dataset with 300 rows.
- Clean and validate agricultural data.
- Perform descriptive and business analytics.
- Create high-quality charts and an interactive dashboard.
- Deliver a portfolio-ready project structure.

## Features

- Synthetic agriculture dataset generation with realistic values.
- Data cleaning and validation pipeline.
- KPI calculation for production, area, yield, rainfall, temperature, and profit.
- Automated chart generation for key agricultural insights.
- Business insight generation in text format.
- Interactive dashboard using Plotly.

## Technologies Used

- Python 3.x
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Plotly
- OpenPyXL
- Jupyter Notebook
- VS Code

## Folder Structure

```text
AgriVision/
data/
  crop_production.csv
src/
  analysis.py
  data_cleaning.py
  visualization.py
  insights.py
  dashboard.py
charts/
  yearly_production.png
  crop_analysis.png
  rainfall_vs_production.png
  state_analysis.png
  temperature_vs_yield.png
  soil_distribution.png
  top_districts.png
  season_analysis.png
outputs/
  summary.csv
  business_insights.txt
README.md
requirements.txt
.gitignore
LICENSE
```

## Dataset Information

The dataset includes 300 rows and realistic agricultural fields such as:
- Year
- State
- District
- Season
- Crop
- Area_Hectare
- Production_Ton
- Yield_Ton_Per_Hectare
- Rainfall_mm
- Temperature_C
- Humidity
- Soil_Type
- Irrigation
- Farmer_Count
- Market_Price
- Production_Cost
- Profit

## Installation

1. Clone the repository.
2. Navigate to the project folder.
3. Install dependencies:

```bash
pip install -r requirements.txt
```

## How to Run

Run the scripts in order:

```bash
python src/data_cleaning.py
python src/analysis.py
python src/visualization.py
python src/insights.py
python src/dashboard.py
```

## Outputs

The project generates:
- Cleaned dataset in the data folder.
- KPI summary in the outputs folder.
- Charts in the charts folder.
- Business insights text file in the outputs folder.
- Interactive dashboard HTML in the outputs folder.

## Output Screenshots

- Placeholder: Charts and dashboard outputs will appear in the charts/ and outputs/ directories after running the scripts.

## Future Improvements

- Add real agricultural datasets.
- Deploy the dashboard as a web app.
- Add forecasting models for production trends.
- Include geospatial mapping of crop performance.

## License

This project is licensed under the MIT License.

## Author

Yuvraj Dhruw
