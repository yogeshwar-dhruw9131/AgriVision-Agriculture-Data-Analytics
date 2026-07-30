"""Visualization utilities for AgriVision charts."""
from __future__ import annotations

from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

try:
    from .data_cleaning import load_and_clean_data
except ImportError:  # pragma: no cover - fallback for direct script execution
    from data_cleaning import load_and_clean_data

PROJECT_ROOT = Path(__file__).resolve().parents[1]
CHARTS_DIR = PROJECT_ROOT / "charts"
CHARTS_DIR.mkdir(parents=True, exist_ok=True)

sns.set_theme(style="whitegrid")


def save_figure(fig: plt.Figure, filename: str) -> None:
    """Save a Matplotlib figure to the charts directory."""
    path = CHARTS_DIR / filename
    fig.savefig(path, dpi=300, bbox_inches="tight")
    plt.close(fig)


def plot_yearly_production(df: pd.DataFrame) -> None:
    yearly = df.groupby("Year")["Production_Ton"].sum().reset_index()
    fig, ax = plt.subplots(figsize=(10, 6))
    sns.lineplot(data=yearly, x="Year", y="Production_Ton", marker="o", ax=ax)
    ax.set_title("Year-wise Production Trend", fontsize=14, fontweight="bold")
    ax.set_xlabel("Year")
    ax.set_ylabel("Total Production (Ton)")
    ax.grid(True, linestyle="--", alpha=0.4)
    save_figure(fig, "yearly_production.png")


def plot_crop_analysis(df: pd.DataFrame) -> None:
    crop_data = df.groupby("Crop")["Production_Ton"].sum().sort_values(ascending=False)
    fig, ax = plt.subplots(figsize=(10, 6))
    crop_data.plot(kind="bar", color=sns.color_palette("viridis", len(crop_data)), ax=ax)
    ax.set_title("Crop-wise Production", fontsize=14, fontweight="bold")
    ax.set_xlabel("Crop")
    ax.set_ylabel("Production (Ton)")
    ax.grid(axis="y", linestyle="--", alpha=0.4)
    save_figure(fig, "crop_analysis.png")


def plot_state_analysis(df: pd.DataFrame) -> None:
    state_data = df.groupby("State")["Production_Ton"].sum().sort_values(ascending=False)
    fig, ax = plt.subplots(figsize=(10, 6))
    state_data.plot(kind="barh", color=sns.color_palette("mako", len(state_data)), ax=ax)
    ax.set_title("State-wise Production", fontsize=14, fontweight="bold")
    ax.set_xlabel("Production (Ton)")
    ax.set_ylabel("State")
    ax.grid(axis="x", linestyle="--", alpha=0.4)
    save_figure(fig, "state_analysis.png")


def plot_rainfall_vs_production(df: pd.DataFrame) -> None:
    fig, ax = plt.subplots(figsize=(10, 6))
    sns.scatterplot(data=df, x="Rainfall_mm", y="Production_Ton", hue="Season", s=70, alpha=0.8, ax=ax)
    ax.set_title("Rainfall vs Production", fontsize=14, fontweight="bold")
    ax.set_xlabel("Rainfall (mm)")
    ax.set_ylabel("Production (Ton)")
    ax.grid(True, linestyle="--", alpha=0.4)
    save_figure(fig, "rainfall_vs_production.png")


def plot_temperature_vs_yield(df: pd.DataFrame) -> None:
    fig, ax = plt.subplots(figsize=(10, 6))
    sns.scatterplot(data=df, x="Temperature_C", y="Yield_Ton_Per_Hectare", hue="Season", s=70, alpha=0.8, ax=ax)
    ax.set_title("Temperature vs Yield", fontsize=14, fontweight="bold")
    ax.set_xlabel("Temperature (°C)")
    ax.set_ylabel("Yield (Ton/Hectare)")
    ax.grid(True, linestyle="--", alpha=0.4)
    save_figure(fig, "temperature_vs_yield.png")


def plot_soil_distribution(df: pd.DataFrame) -> None:
    soil_counts = df["Soil_Type"].value_counts()
    fig, ax = plt.subplots(figsize=(8, 8))
    ax.pie(soil_counts.values, labels=soil_counts.index, autopct="%1.1f%%", startangle=90, wedgeprops={"edgecolor": "white"})
    ax.set_title("Soil Type Distribution", fontsize=14, fontweight="bold")
    save_figure(fig, "soil_distribution.png")


def plot_top_districts(df: pd.DataFrame) -> None:
    district_data = df.groupby("District")["Production_Ton"].sum().sort_values(ascending=False).head(10)
    fig, ax = plt.subplots(figsize=(10, 6))
    district_data.plot(kind="bar", color=sns.color_palette("Set2", len(district_data)), ax=ax)
    ax.set_title("Top 10 Districts by Production", fontsize=14, fontweight="bold")
    ax.set_xlabel("District")
    ax.set_ylabel("Production (Ton)")
    ax.grid(axis="y", linestyle="--", alpha=0.4)
    save_figure(fig, "top_districts.png")


def plot_season_analysis(df: pd.DataFrame) -> None:
    season_data = df.groupby("Season")["Production_Ton"].sum().sort_values(ascending=False)
    fig, ax = plt.subplots(figsize=(8, 5))
    season_data.plot(kind="bar", color=["#4C72B0", "#55A868", "#C44E52"], ax=ax)
    ax.set_title("Seasonal Production", fontsize=14, fontweight="bold")
    ax.set_xlabel("Season")
    ax.set_ylabel("Production (Ton)")
    ax.grid(axis="y", linestyle="--", alpha=0.4)
    save_figure(fig, "season_analysis.png")


def plot_profit_by_crop(df: pd.DataFrame) -> None:
    profit_data = df.groupby("Crop")["Profit"].sum().sort_values(ascending=False)
    fig, ax = plt.subplots(figsize=(10, 6))
    profit_data.plot(kind="bar", color=sns.color_palette("rocket", len(profit_data)), ax=ax)
    ax.set_title("Profit by Crop", fontsize=14, fontweight="bold")
    ax.set_xlabel("Crop")
    ax.set_ylabel("Profit")
    ax.grid(axis="y", linestyle="--", alpha=0.4)
    save_figure(fig, "profit_by_crop.png")


def plot_yield_by_state(df: pd.DataFrame) -> None:
    yield_data = df.groupby("State")["Yield_Ton_Per_Hectare"].mean().sort_values(ascending=False)
    fig, ax = plt.subplots(figsize=(10, 6))
    yield_data.plot(kind="bar", color=sns.color_palette("deep", len(yield_data)), ax=ax)
    ax.set_title("Yield by State", fontsize=14, fontweight="bold")
    ax.set_xlabel("State")
    ax.set_ylabel("Average Yield (Ton/Hectare)")
    ax.grid(axis="y", linestyle="--", alpha=0.4)
    save_figure(fig, "yield_by_state.png")


def plot_correlation_heatmap(df: pd.DataFrame) -> None:
    numeric_cols = ["Area_Hectare", "Production_Ton", "Yield_Ton_Per_Hectare", "Rainfall_mm", "Temperature_C", "Humidity", "Market_Price", "Production_Cost", "Profit"]
    corr = df[numeric_cols].corr()
    fig, ax = plt.subplots(figsize=(10, 8))
    sns.heatmap(corr, annot=True, fmt=".2f", cmap="coolwarm", linewidths=0.5, ax=ax)
    ax.set_title("Correlation Heatmap", fontsize=14, fontweight="bold")
    save_figure(fig, "correlation_heatmap.png")


def plot_yield_distribution(df: pd.DataFrame) -> None:
    fig, ax = plt.subplots(figsize=(10, 6))
    sns.histplot(df["Yield_Ton_Per_Hectare"], bins=20, kde=True, ax=ax)
    ax.set_title("Yield Distribution", fontsize=14, fontweight="bold")
    ax.set_xlabel("Yield (Ton/Hectare)")
    ax.set_ylabel("Frequency")
    save_figure(fig, "yield_distribution.png")


def plot_profit_boxplot(df: pd.DataFrame) -> None:
    fig, ax = plt.subplots(figsize=(10, 6))
    sns.boxplot(data=df, x="Season", y="Profit", palette="Set3", ax=ax)
    ax.set_title("Profit Distribution by Season", fontsize=14, fontweight="bold")
    ax.set_xlabel("Season")
    ax.set_ylabel("Profit")
    save_figure(fig, "profit_boxplot.png")


def generate_all_visualizations(df: pd.DataFrame | None = None) -> None:
    """Generate all requested charts and save them to the charts directory."""
    data = df if df is not None else load_and_clean_data()
    plot_yearly_production(data)
    plot_crop_analysis(data)
    plot_state_analysis(data)
    plot_rainfall_vs_production(data)
    plot_temperature_vs_yield(data)
    plot_soil_distribution(data)
    plot_top_districts(data)
    plot_season_analysis(data)
    plot_profit_by_crop(data)
    plot_yield_by_state(data)
    plot_correlation_heatmap(data)
    plot_yield_distribution(data)
    plot_profit_boxplot(data)


if __name__ == "__main__":
    generate_all_visualizations(load_and_clean_data())
    print(f"Charts saved to {CHARTS_DIR}")
