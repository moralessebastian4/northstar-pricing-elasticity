"""Northstar Energy Drinks pricing and demand elasticity analysis.

This script estimates a simple demand model, calculates point price elasticity
near the historical average price, simulates pricing scenarios, and identifies
the tested price that maximizes predicted contribution profit.
"""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import statsmodels.api as sm


BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "data" / "northstar_energy_drink_sales.csv"
OUTPUT_DIR = BASE_DIR / "outputs"

FEATURES = [
    "price",
    "competitor_price",
    "promotion",
    "ad_spend",
    "temperature_f",
    "weekend",
]


def load_data() -> pd.DataFrame:
    df = pd.read_csv(DATA_PATH)
    df["date"] = pd.to_datetime(df["date"])
    return df


def fit_demand_model(df: pd.DataFrame):
    y = df["units_sold"]
    x = sm.add_constant(df[FEATURES])
    return sm.OLS(y, x).fit()


def predict_units(model, price: float, average_inputs: dict[str, float]) -> float:
    predicted_units = (
        model.params["const"]
        + model.params["price"] * price
        + model.params["competitor_price"] * average_inputs["competitor_price"]
        + model.params["promotion"] * average_inputs["promotion"]
        + model.params["ad_spend"] * average_inputs["ad_spend"]
        + model.params["temperature_f"] * average_inputs["temperature_f"]
        + model.params["weekend"] * average_inputs["weekend"]
    )
    return max(predicted_units, 0)


def build_pricing_scenarios(
    model,
    df: pd.DataFrame,
    test_prices: np.ndarray | None = None,
) -> pd.DataFrame:
    if test_prices is None:
        test_prices = np.arange(2.50, 5.51, 0.10)

    average_inputs = {
        "competitor_price": df["competitor_price"].mean(),
        "promotion": df["promotion"].mean(),
        "ad_spend": df["ad_spend"].mean(),
        "temperature_f": df["temperature_f"].mean(),
        "weekend": df["weekend"].mean(),
    }
    unit_cost = df["unit_cost"].mean()

    rows = []
    for price in test_prices:
        predicted_units = predict_units(model, price, average_inputs)
        predicted_revenue = price * predicted_units
        predicted_profit = (price - unit_cost) * predicted_units
        rows.append(
            {
                "price": round(float(price), 2),
                "predicted_units": predicted_units,
                "predicted_revenue": predicted_revenue,
                "predicted_profit": predicted_profit,
            }
        )

    return pd.DataFrame(rows)


def save_price_vs_demand_chart(df: pd.DataFrame) -> None:
    average_demand = df.groupby("price")["units_sold"].mean()

    plt.rcParams.update({"font.size": 11})
    fig, ax = plt.subplots(figsize=(9, 6))
    ax.plot(average_demand.index, average_demand.values, marker="o", linewidth=2)
    ax.set_xlabel("Price ($)")
    ax.set_ylabel("Average Units Sold")
    ax.set_title("Northstar Energy Drinks: Price vs. Demand")
    ax.grid(alpha=0.3)
    fig.tight_layout()
    fig.savefig(OUTPUT_DIR / "price_vs_demand.png", dpi=300)
    plt.close(fig)


def save_price_vs_profit_chart(pricing_results: pd.DataFrame, optimal_price: float) -> None:
    plt.rcParams.update({"font.size": 11})
    fig, ax = plt.subplots(figsize=(9, 6))
    ax.plot(
        pricing_results["price"],
        pricing_results["predicted_profit"],
        marker="o",
        linewidth=2,
    )
    ax.axvline(
        x=optimal_price,
        linestyle="--",
        color="#7f1d1d",
        label=f"Best tested price: ${optimal_price:.2f}",
    )
    ax.set_xlabel("Price ($)")
    ax.set_ylabel("Predicted Contribution Profit ($)")
    ax.set_title("Northstar Energy Drinks: Price vs. Predicted Contribution Profit")
    ax.legend()
    ax.grid(alpha=0.3)
    fig.tight_layout()
    fig.savefig(OUTPUT_DIR / "price_vs_predicted_profit.png", dpi=300)
    plt.close(fig)


def main() -> dict[str, float | str]:
    OUTPUT_DIR.mkdir(exist_ok=True)

    df = load_data()
    model = fit_demand_model(df)

    price_coefficient = model.params["price"]
    avg_price = df["price"].mean()
    avg_units = df["units_sold"].mean()
    elasticity = price_coefficient * (avg_price / avg_units)
    elasticity_type = (
        "inelastic"
        if abs(elasticity) < 1
        else "elastic"
        if abs(elasticity) > 1
        else "unit elastic"
    )

    pricing_results = build_pricing_scenarios(model, df)
    best_price = pricing_results.loc[pricing_results["predicted_profit"].idxmax()]

    average_inputs = {
        "competitor_price": df["competitor_price"].mean(),
        "promotion": df["promotion"].mean(),
        "ad_spend": df["ad_spend"].mean(),
        "temperature_f": df["temperature_f"].mean(),
        "weekend": df["weekend"].mean(),
    }
    current_predicted_units = predict_units(model, avg_price, average_inputs)
    unit_cost = df["unit_cost"].mean()
    current_profit = (avg_price - unit_cost) * current_predicted_units
    profit_increase = best_price["predicted_profit"] - current_profit
    profit_increase_pct = profit_increase / current_profit * 100

    pricing_results.to_csv(OUTPUT_DIR / "pricing_scenario_results.csv", index=False)
    save_price_vs_demand_chart(df)
    save_price_vs_profit_chart(pricing_results, best_price["price"])

    summary = {
        "observations": len(df),
        "average_price": avg_price,
        "average_units": avg_units,
        "price_coefficient": price_coefficient,
        "elasticity": elasticity,
        "elasticity_type": elasticity_type,
        "optimal_price": best_price["price"],
        "optimal_units": best_price["predicted_units"],
        "optimal_profit": best_price["predicted_profit"],
        "current_profit": current_profit,
        "profit_increase": profit_increase,
        "profit_increase_pct": profit_increase_pct,
        "r_squared": model.rsquared,
    }

    print("Northstar Energy Drinks - Pricing Elasticity Analysis")
    print("=" * 58)
    print(f"Dataset rows: {summary['observations']}")
    print(f"Historical average price: ${summary['average_price']:.2f}")
    print(f"Price coefficient: {summary['price_coefficient']:.2f}")
    print(f"Point price elasticity: {summary['elasticity']:.3f} ({elasticity_type})")
    print(f"Best tested price: ${summary['optimal_price']:.2f}")
    print(f"Predicted units at best tested price: {summary['optimal_units']:.0f}")
    print(f"Predicted contribution profit: ${summary['optimal_profit']:.2f}")
    print(f"Estimated profit lift vs. average price: {summary['profit_increase_pct']:.2f}%")
    print(f"Model R-squared: {summary['r_squared']:.3f}")
    print("\nSaved outputs:")
    print(f"- {OUTPUT_DIR / 'price_vs_demand.png'}")
    print(f"- {OUTPUT_DIR / 'price_vs_predicted_profit.png'}")
    print(f"- {OUTPUT_DIR / 'pricing_scenario_results.csv'}")

    return summary


if __name__ == "__main__":
    main()
