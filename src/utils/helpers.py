"""
Helper functions for Market Researcher.
"""
import json
from datetime import datetime


def format_market_size(size: float) -> str:
    if size >= 1e9:
        return f"${size / 1e9:.1f}B"
    elif size >= 1e6:
        return f"${size / 1e6:.1f}M"
    elif size >= 1e3:
        return f"${size / 1e3:.1f}K"
    return f"${size:.0f}"


def calculate_market_share(revenue: float, total_market: float) -> float:
    if total_market == 0:
        return 0.0
    return round((revenue / total_market) * 100, 2)


def generate_competitor_matrix(competitors: list) -> dict:
    matrix = {"strong_players": [], "emerging": [], "niche": []}
    for c in competitors:
        share = c.get("market_share", 0)
        if share > 20:
            matrix["strong_players"].append(c)
        elif share > 5:
            matrix["emerging"].append(c)
        else:
            matrix["niche"].append(c)
    return matrix


def validate_research_data(data: dict) -> tuple:
    if not data.get("product"):
        return False, "Product/idea is required"
    if not data.get("industry"):
        return False, "Industry is required"
    return True, ""


def export_research(data: dict, filename: str) -> str:
    with open(filename, "w") as f:
        json.dump(data, f, indent=2)
    return filename
