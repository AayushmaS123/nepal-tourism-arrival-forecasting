"""
Synthetic Nepal Tourist Arrivals Dataset Generator
Period: 2005–2024
Structure: 20 years × 12 months × 15 countries = 3,600 rows

This script generates illustrative synthetic data. The values are simulated,
not official historical tourist-arrival statistics.

Reproducibility:
- A fixed random seed is used.
- Running the script again with the same Python/numpy versions and settings
  produces the same dataset.
"""

from pathlib import Path
import calendar
import numpy as np
import pandas as pd

START_YEAR = 2005
END_YEAR = 2024
RANDOM_SEED = 42

rng = np.random.default_rng(RANDOM_SEED)

COUNTRIES = {
    "India": 1.00,
    "China": 0.72,
    "United States": 0.48,
    "United Kingdom": 0.36,
    "Australia": 0.32,
    "Bangladesh": 0.30,
    "Germany": 0.28,
    "France": 0.25,
    "Japan": 0.23,
    "Sri Lanka": 0.20,
    "South Korea": 0.19,
    "Thailand": 0.18,
    "Malaysia": 0.17,
    "Canada": 0.16,
    "Singapore": 0.14,
}

# Relative monthly tourism seasonality.
# Higher values represent busier tourism months.
MONTH_FACTORS = {
    1: 0.78, 2: 0.86, 3: 1.15, 4: 1.25,
    5: 0.98, 6: 0.62, 7: 0.48, 8: 0.52,
    9: 0.88, 10: 1.38, 11: 1.42, 12: 0.94,
}

def get_season(month):
    """Return the tourism season assigned to a month."""
    if month in [3, 4, 5]:
        return "Spring"
    elif month in [6, 7, 8]:
        return "Monsoon"
    elif month in [9, 10, 11]:
        return "Autumn"
    return "Winter"


def get_quarter(month):
    """Return the calendar quarter for a month."""
    return f"Q{((month - 1) // 3) + 1}"


def get_covid_factor(year, month):
    """
    Simulate a major tourism disruption around 2020–2021,
    followed by a gradual recovery.
    """
    if year < 2020:
        return 1.0

    if year == 2020:
        # Disruption becomes stronger from March onward.
        factors = {
            1: 0.95, 2: 0.85, 3: 0.35, 4: 0.05,
            5: 0.04, 6: 0.04, 7: 0.04, 8: 0.04,
            9: 0.05, 10: 0.06, 11: 0.07, 12: 0.08,
        }
        return factors[month]

    if year == 2021:
        return 0.10 if month <= 6 else 0.18

    if year == 2022:
        return 0.35 if month <= 3 else 0.62

    if year == 2023:
        return 0.82