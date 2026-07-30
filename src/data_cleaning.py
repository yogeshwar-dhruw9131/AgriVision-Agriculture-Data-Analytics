"""Data generation and cleaning utilities for AgriVision."""
from __future__ import annotations

import random
from pathlib import Path
from typing import Iterable

import numpy as np
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = PROJECT_ROOT / "data"
DATA_DIR.mkdir(parents=True, exist_ok=True)
DATA_PATH = DATA_DIR / "crop_production.csv"

REQUIRED_COLUMNS = [
    "Year",
    "State",
    "District",
    "Season",
    "Crop",
    "Area_Hectare",
    "Production_Ton",
    "Yield_Ton_Per_Hectare",
    "Rainfall_mm",
    "Temperature_C",
    "Humidity",
    "Soil_Type",
    "Irrigation",
    "Farmer_Count",
    "Market_Price",
    "Production_Cost",
    "Profit",
]

STATES = [
    "Chhattisgarh",
    "Madhya Pradesh",
    "Maharashtra",
    "Punjab",
    "Haryana",
    "Uttar Pradesh",
    "Rajasthan",
    "Gujarat",
    "Bihar",
    "Odisha",
]

DISTRICTS = {
    "Chhattisgarh": ["Raipur", "Bilaspur", "Durg", "Jagdalpur", "Ambikapur"],
    "Madhya Pradesh": ["Bhopal", "Indore", "Gwalior", "Jabalpur", "Ujjain"],
    "Maharashtra": ["Pune", "Nagpur", "Aurangabad", "Nashik", "Kolhapur"],
    "Punjab": ["Ludhiana", "Amritsar", "Patiala", "Jalandhar", "Ferozepur"],
    "Haryana": ["Gurugram", "Faridabad", "Karnal", "Hisar", "Rohtak"],
    "Uttar Pradesh": ["Lucknow", "Kanpur", "Agra", "Varanasi", "Meerut"],
    "Rajasthan": ["Jaipur", "Jodhpur", "Udaipur", "Kota", "Ajmer"],
    "Gujarat": ["Ahmedabad", "Surat", "Vadodara", "Rajkot", "Bhavnagar"],
    "Bihar": ["Patna", "Gaya", "Muzaffarpur", "Bhagalpur", "Darbhanga"],
    "Odisha": ["Bhubaneswar", "Cuttack", "Sambalpur", "Berhampur", "Rourkela"],
}

CROPS = ["Rice", "Wheat", "Maize", "Soybean", "Gram", "Mustard", "Cotton", "Sugarcane", "Millet", "Pulses"]
SEASONS = ["Kharif", "Rabi", "Zaid"]
SOIL_TYPES = ["Black Soil", "Red Soil", "Alluvial Soil", "Sandy Soil", "Clay Soil", "Loamy Soil"]
IRRIGATION_TYPES = ["Canal", "Drip", "Sprinkler", "Rainfed"]

CROP_BASE_YIELD = {
    "Rice": 4.8,
    "Wheat": 3.3,
    "Maize": 4.1,
    "Soybean": 1.7,
    "Gram": 1.2,
    "Mustard": 1.4,
    "Cotton": 2.1,
    "Sugarcane": 69.0,
    "Millet": 1.8,
    "Pulses": 1.0,
}

CROP_MARKET_PRICE = {
    "Rice": 24.5,
    "Wheat": 22.0,
    "Maize": 18.5,
    "Soybean": 44.0,
    "Gram": 70.0,
    "Mustard": 62.0,
    "Cotton": 58.0,
    "Sugarcane": 3.2,
    "Millet": 28.0,
    "Pulses": 75.0,
}


def generate_realistic_dataset(path: str | Path = DATA_PATH, rows: int = 300) -> pd.DataFrame:
    """Create a realistic synthetic agriculture dataset with 300 rows."""
    rng = random.Random(42)
    records: list[dict[str, object]] = []

    for _ in range(rows):
        state = rng.choice(STATES)
        district = rng.choice(DISTRICTS[state])
        crop = rng.choice(CROPS)
        season = rng.choice(SEASONS)
        soil_type = rng.choice(SOIL_TYPES)
        irrigation = rng.choice(IRRIGATION_TYPES)
        year = rng.randint(2015, 2023)
        area = round(rng.uniform(180, 4200), 2)

        rainfall = round(rng.uniform(450, 1400), 2)
        if season == "Kharif":
            rainfall += 120
        elif season == "Rabi":
            rainfall -= 90
        else:
            rainfall += 35

        temperature = round(rng.uniform(20, 34), 2)
        if season == "Kharif":
            temperature += 1.3
        elif season == "Rabi":
            temperature -= 2.0

        humidity = round(rng.uniform(45, 85), 2)
        base_yield = CROP_BASE_YIELD[crop]
        rainfall_factor = (rainfall / 900) * 0.45
        temperature_factor = max(0.0, 1.0 - abs(temperature - 27) * 0.04)
        season_factor = {"Kharif": 1.02, "Rabi": 1.0, "Zaid": 0.96}[season]
        irrigation_factor = {"Canal": 1.04, "Drip": 1.08, "Sprinkler": 1.05, "Rainfed": 0.95}[irrigation]
        soil_factor = {"Black Soil": 1.08, "Red Soil": 1.0, "Alluvial Soil": 1.05, "Sandy Soil": 0.92, "Clay Soil": 0.98, "Loamy Soil": 1.04}[soil_type]
        yield_value = round(max(0.3, base_yield * rainfall_factor * temperature_factor * season_factor * irrigation_factor * soil_factor * (1 + rng.uniform(-0.08, 0.08))), 3)

        production = round(area * yield_value, 2)
        market_price = round(CROP_MARKET_PRICE[crop] * (1 + rng.uniform(-0.1, 0.12)), 2)
        production_cost = round((area * 950) / 1000 + (production * 0.28) + rng.uniform(2500, 18000), 2)
        revenue = round(production * market_price, 2)
        profit = round(max(5000.0, revenue - production_cost), 2)
        farmer_count = int(round(area / 8) + rng.randint(20, 100))

        records.append(
            {
                "Year": year,
                "State": state,
                "District": district,
                "Season": season,
                "Crop": crop,
                "Area_Hectare": round(area, 2),
                "Production_Ton": production,
                "Yield_Ton_Per_Hectare": yield_value,
                "Rainfall_mm": round(rainfall, 2),
                "Temperature_C": round(temperature, 2),
                "Humidity": round(humidity, 2),
                "Soil_Type": soil_type,
                "Irrigation": irrigation,
                "Farmer_Count": farmer_count,
                "Market_Price": market_price,
                "Production_Cost": round(production_cost, 2),
                "Profit": round(profit, 2),
            }
        )

    df = pd.DataFrame(records)
    df.loc[rng.sample(list(range(len(df))), 8), "Rainfall_mm"] = np.nan
    df.loc[rng.sample(list(range(len(df))), 6), "Temperature_C"] = np.nan
    df.loc[rng.sample(list(range(len(df))), 5), "Humidity"] = np.nan
    df.loc[rng.sample(list(range(len(df))), 3), "Irrigation"] = np.nan

    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(path, index=False)
    return df


def clean_dataset(df: pd.DataFrame) -> pd.DataFrame:
    """Clean the agriculture dataset by handling missing values and standardizing fields."""
    df = df.copy()
    df = df.drop_duplicates().reset_index(drop=True)

    missing_cols = [col for col in REQUIRED_COLUMNS if col not in df.columns]
    if missing_cols:
        raise ValueError(f"Missing expected columns: {missing_cols}")

    numeric_columns = [
        "Year",
        "Area_Hectare",
        "Production_Ton",
        "Yield_Ton_Per_Hectare",
        "Rainfall_mm",
        "Temperature_C",
        "Humidity",
        "Farmer_Count",
        "Market_Price",
        "Production_Cost",
        "Profit",
    ]

    for column in numeric_columns:
        df[column] = pd.to_numeric(df[column], errors="coerce")

    df["Year"] = df["Year"].fillna(df["Year"].median()).astype(int)
    df["Area_Hectare"] = df["Area_Hectare"].fillna(df["Area_Hectare"].median())
    df["Production_Ton"] = df["Production_Ton"].fillna(df["Production_Ton"].median())
    df["Yield_Ton_Per_Hectare"] = df["Yield_Ton_Per_Hectare"].fillna(df["Yield_Ton_Per_Hectare"].median())
    df["Rainfall_mm"] = df["Rainfall_mm"].fillna(df["Rainfall_mm"].median())
    df["Temperature_C"] = df["Temperature_C"].fillna(df["Temperature_C"].median())
    df["Humidity"] = df["Humidity"].fillna(df["Humidity"].median())
    df["Farmer_Count"] = df["Farmer_Count"].fillna(df["Farmer_Count"].median()).astype(int)
    df["Market_Price"] = df["Market_Price"].fillna(df["Market_Price"].median())
    df["Production_Cost"] = df["Production_Cost"].fillna(df["Production_Cost"].median())
    df["Profit"] = df["Profit"].fillna(df["Production_Ton"] * df["Market_Price"] - df["Production_Cost"])

    df["Yield_Ton_Per_Hectare"] = df["Yield_Ton_Per_Hectare"].fillna(df["Production_Ton"] / df["Area_Hectare"])
    df["Production_Ton"] = df["Production_Ton"].fillna(df["Yield_Ton_Per_Hectare"] * df["Area_Hectare"])
    df["Profit"] = df["Profit"].fillna(df["Production_Ton"] * df["Market_Price"] - df["Production_Cost"])

    for column in ["State", "District", "Season", "Crop", "Soil_Type", "Irrigation"]:
        df[column] = df[column].astype(str).str.strip()
        df[column] = df[column].replace({"nan": np.nan})

    df["State"] = df["State"].apply(lambda x: x.title() if isinstance(x, str) else x)
    df["District"] = df["District"].apply(lambda x: x.title() if isinstance(x, str) else x)
    df["Season"] = df["Season"].apply(lambda x: x.title() if isinstance(x, str) else x)
    df["Crop"] = df["Crop"].apply(lambda x: x.title() if isinstance(x, str) else x)

    df["Soil_Type"] = df["Soil_Type"].fillna(df["Soil_Type"].mode().iloc[0])
    df["Irrigation"] = df["Irrigation"].fillna(df["Irrigation"].mode().iloc[0])

    for column in numeric_columns:
        if df[column].isna().any():
            raise ValueError(f"Missing values remain in {column}")

    if (df[numeric_columns] < 0).any().any():
        raise ValueError("Negative values detected in numeric columns")

    return df


def load_and_clean_data(path: str | Path = DATA_PATH) -> pd.DataFrame:
    """Generate a fresh dataset, clean it, and return the cleaned data."""
    path = Path(path)
    generate_realistic_dataset(path)

    df = pd.read_csv(path)
    cleaned_df = clean_dataset(df)
    cleaned_df.to_csv(path, index=False)
    return cleaned_df


if __name__ == "__main__":
    load_and_clean_data()
    print(f"Processed and saved dataset to {DATA_PATH}")
