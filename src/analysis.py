"""Analytics and KPI calculations for AgriVision."""
from __future__ import annotations

from pathlib import Path

import pandas as pd

try:
    from .data_cleaning import load_and_clean_data
except ImportError:  # pragma: no cover - fallback for direct script execution
    from data_cleaning import load_and_clean_data

PROJECT_ROOT = Path(__file__).resolve().parents[1]
OUTPUTS_DIR = PROJECT_ROOT / "outputs"
OUTPUTS_DIR.mkdir(parents=True, exist_ok=True)
SUMMARY_PATH = OUTPUTS_DIR / "summary.csv"


def calculate_kpis(df: pd.DataFrame) -> dict[str, object]:
    """Calculate key business KPIs from the cleaned dataset."""
    return {
        "Total Production": round(float(df["Production_Ton"].sum()), 2),
        "Total Area": round(float(df["Area_Hectare"].sum()), 2),
        "Average Yield": round(float(df["Yield_Ton_Per_Hectare"].mean()), 3),
        "Average Rainfall": round(float(df["Rainfall_mm"].mean()), 2),
        "Average Temperature": round(float(df["Temperature_C"].mean()), 2),
        "Total Profit": round(float(df["Profit"].sum()), 2),
        "Highest Production Crop": df.groupby("Crop")["Production_Ton"].sum().idxmax(),
        "Highest Production State": df.groupby("State")["Production_Ton"].sum().idxmax(),
        "Best Season": df.groupby("Season")["Yield_Ton_Per_Hectare"].mean().idxmax(),
        "Top District": df.groupby("District")["Production_Ton"].sum().idxmax(),
    }


def get_descriptive_stats(df: pd.DataFrame) -> pd.DataFrame:
    """Return descriptive statistics for the numeric columns."""
    return df[["Area_Hectare", "Production_Ton", "Yield_Ton_Per_Hectare", "Rainfall_mm", "Temperature_C", "Humidity", "Profit"]].describe().T


def state_analysis(df: pd.DataFrame) -> pd.DataFrame:
    """Summarize production by state."""
    return df.groupby("State", as_index=False)["Production_Ton"].sum().sort_values("Production_Ton", ascending=False)


def crop_analysis(df: pd.DataFrame) -> pd.DataFrame:
    """Summarize production by crop."""
    return df.groupby("Crop", as_index=False)["Production_Ton"].sum().sort_values("Production_Ton", ascending=False)


def seasonal_analysis(df: pd.DataFrame) -> pd.DataFrame:
    """Summarize production by season."""
    return df.groupby("Season", as_index=False)["Production_Ton"].sum().sort_values("Production_Ton", ascending=False)


def rainfall_analysis(df: pd.DataFrame) -> pd.DataFrame:
    """Summarize rainfall effect on production."""
    return df[["Rainfall_mm", "Production_Ton", "Yield_Ton_Per_Hectare"]].corr(numeric_only=True)


def temperature_analysis(df: pd.DataFrame) -> pd.DataFrame:
    """Summarize temperature effect on yield."""
    return df[["Temperature_C", "Yield_Ton_Per_Hectare", "Production_Ton"]].corr(numeric_only=True)


def profit_analysis(df: pd.DataFrame) -> pd.DataFrame:
    """Summarize profit by crop."""
    return df.groupby("Crop", as_index=False)["Profit"].sum().sort_values("Profit", ascending=False)


def yield_analysis(df: pd.DataFrame) -> pd.DataFrame:
    """Summarize average yield by state."""
    return df.groupby("State", as_index=False)["Yield_Ton_Per_Hectare"].mean().sort_values("Yield_Ton_Per_Hectare", ascending=False)


def save_summary_csv(kpis: dict[str, object], path: str | Path = SUMMARY_PATH) -> None:
    """Save KPI summary to a CSV file in the outputs folder."""
    summary_df = pd.DataFrame({"Metric": list(kpis.keys()), "Value": list(kpis.values())})
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    summary_df.to_csv(path, index=False)


def generate_analysis_summary(df: pd.DataFrame | None = None, path: str | Path = SUMMARY_PATH) -> dict[str, object]:
    """Generate KPI summary and save it as a CSV file."""
    data = df if df is not None else load_and_clean_data()
    kpis = calculate_kpis(data)
    save_summary_csv(kpis, path)
    return kpis


if __name__ == "__main__":
    df = load_and_clean_data()
    print(generate_analysis_summary(df))
