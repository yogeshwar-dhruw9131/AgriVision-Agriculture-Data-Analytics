"""Business insight generation for AgriVision."""
from __future__ import annotations

from pathlib import Path

import pandas as pd

try:
    from .analysis import calculate_kpis
    from .data_cleaning import load_and_clean_data
except ImportError:  # pragma: no cover - fallback for direct script execution
    from analysis import calculate_kpis
    from data_cleaning import load_and_clean_data

PROJECT_ROOT = Path(__file__).resolve().parents[1]
OUTPUTS_DIR = PROJECT_ROOT / "outputs"
OUTPUTS_DIR.mkdir(parents=True, exist_ok=True)
INSIGHTS_PATH = OUTPUTS_DIR / "business_insights.txt"


def generate_business_insights(df: pd.DataFrame | None = None, path: str | Path = INSIGHTS_PATH) -> str:
    """Generate and save business insights based on the cleaned dataset."""
    data = df if df is not None else load_and_clean_data()
    kpis = calculate_kpis(data)

    crop_production = data.groupby("Crop")["Production_Ton"].sum().sort_values(ascending=False)
    state_production = data.groupby("State")["Production_Ton"].sum().sort_values(ascending=False)
    district_yield = data.groupby("District")["Yield_Ton_Per_Hectare"].mean().sort_values(ascending=False)
    crop_profit = data.groupby("Crop")["Profit"].sum().sort_values(ascending=False)
    season_performance = data.groupby("Season")["Yield_Ton_Per_Hectare"].mean().sort_values(ascending=False)
    yearly_production = data.groupby("Year")["Production_Ton"].sum()

    if yearly_production.iloc[-1] >= yearly_production.iloc[0]:
        trend_summary = "Production has shown a positive upward trend over the years."
    else:
        trend_summary = "Production has shown a declining trend over the years."

    insights = f"""AgriVision Business Insights
============================

1. Highest Production Crop: {crop_production.idxmax()} ({crop_production.max():,.2f} tons)
2. Highest Production State: {state_production.idxmax()} ({state_production.max():,.2f} tons)
3. Highest Yield District: {district_yield.idxmax()} ({district_yield.max():.3f} ton/ha)
4. Most Profitable Crop: {crop_profit.idxmax()} ({crop_profit.max():,.2f})
5. Best Season: {season_performance.idxmax()} ({season_performance.max():.3f} average yield)
6. Average Rainfall: {kpis['Average Rainfall']:.2f} mm
7. Average Temperature: {kpis['Average Temperature']:.2f} °C
8. Production Trend: {trend_summary}
9. Top Performing District: {data.groupby('District')['Production_Ton'].sum().idxmax()} ({data.groupby('District')['Production_Ton'].sum().max():,.2f} tons)
10. Top Performing Crop: {data.groupby('Crop')['Yield_Ton_Per_Hectare'].mean().idxmax()} ({data.groupby('Crop')['Yield_Ton_Per_Hectare'].mean().max():.3f} ton/ha)

Summary KPIs:
- Total Production: {kpis['Total Production']:,.2f} tons
- Total Area: {kpis['Total Area']:,.2f} hectares
- Average Yield: {kpis['Average Yield']:.3f} ton/ha
- Total Profit: {kpis['Total Profit']:,.2f}
"""

    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(insights, encoding="utf-8")
    return insights


if __name__ == "__main__":
    print(generate_business_insights())
