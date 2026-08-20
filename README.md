# Northstar Energy Drinks - Pricing & Demand Elasticity Analysis

An applied microeconomics and pricing analytics case study for a fictional company, Northstar Energy Drinks. The project estimates demand, calculates price elasticity, simulates pricing scenarios, and recommends the tested price that maximizes predicted contribution profit.

> The dataset is synthetic and was created for portfolio and educational purposes. It does not represent real company data.

## Business Question

How sensitive is customer demand to changes in price, and what price should Northstar charge to maximize contribution profit?

## Why It Matters

Pricing decisions require a tradeoff: a higher price can increase margin per unit, but it can also reduce demand. This analysis estimates that tradeoff so management can make a more disciplined pricing decision instead of relying on intuition alone.

## Dataset

The project uses a fictional daily sales dataset for one year of Northstar Energy Drinks performance.

Main variables:

| Variable | Description |
|---|---|
| `price` | Northstar selling price per unit |
| `units_sold` | Daily units sold |
| `competitor_price` | Competitor price per unit |
| `promotion` | Indicator for promotion days |
| `ad_spend` | Daily advertising spend |
| `temperature_f` | Daily temperature in Fahrenheit |
| `weekend` | Weekend indicator |
| `unit_cost` | Variable cost per unit |
| `revenue` | Daily revenue |
| `contribution_profit` | Revenue minus variable cost |

## Methodology

1. Load and inspect the synthetic sales dataset.
2. Visualize average demand at each observed price point.
3. Estimate daily demand using multivariable OLS regression.
4. Interpret the price coefficient while controlling for competitor price, promotions, advertising, temperature, and weekends.
5. Calculate point price elasticity around the historical average price.
6. Simulate prices from `$2.50` to `$5.50`.
7. Estimate predicted units, revenue, and contribution profit for each tested price.
8. Identify the tested price with the highest predicted contribution profit.

## Key Metrics

```text
Point price elasticity =
price coefficient * (average price / average units sold)
```

```text
Predicted contribution profit =
(tested price - unit cost) * predicted units sold
```

## Key Findings

- Historical average price: `$3.21`
- Estimated price coefficient: `-371.75`
- Interpretation: a `$1.00` increase in price is associated with about `372` fewer units sold per day, holding other modeled variables constant.
- Estimated point price elasticity: `-0.828`
- Demand is relatively inelastic near the historical average price.
- Best tested price: `$4.10`
- Predicted units at best tested price: `1,113`
- Predicted contribution profit at best tested price: `$3,283.22`
- Estimated contribution profit lift versus the historical average price: `10.31%`
- Model R-squared: `0.749`

## Visualizations

### Price vs. Demand

![Price vs. Demand](outputs/price_vs_demand.png)

### Price vs. Predicted Contribution Profit

![Price vs. Predicted Contribution Profit](outputs/price_vs_predicted_profit.png)

## Business Recommendation

The model suggests that Northstar should test a higher price near `$4.10` because estimated demand is inelastic around the current average price. In this range, the gain in contribution margin per unit more than offsets the predicted decline in units sold, producing an estimated `10.31%` improvement in daily contribution profit.

Management should not treat this as a guaranteed permanent pricing decision. The recommendation should be validated with a controlled pricing test before rollout, especially because historical regression relationships are not the same as causal proof.

## Tools Used

- Python
- pandas
- NumPy
- statsmodels
- matplotlib

## Repository Structure

```text
northstar-pricing-elasticity/
|-- README.md
|-- analysis.py
|-- data/
|   `-- northstar_energy_drink_sales.csv
|-- outputs/
|   |-- price_vs_demand.png
|   |-- price_vs_predicted_profit.png
|   `-- pricing_scenario_results.csv
|-- requirements.txt
`-- .gitignore
```

## How to Run

Clone the repository:

```bash
git clone https://github.com/moralessebastian4/northstar-pricing-elasticity.git
cd northstar-pricing-elasticity
```

Create a virtual environment and install dependencies:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Run the analysis:

```bash
python analysis.py
```

The script regenerates:

- `outputs/price_vs_demand.png`
- `outputs/price_vs_predicted_profit.png`
- `outputs/pricing_scenario_results.csv`

## Limitations

- The dataset is synthetic and should not be presented as real company data.
- The model uses a linear demand specification.
- Historical associations are not guaranteed causal effects.
- Pricing outside the observed historical range involves extrapolation.
- Real-world pricing decisions should consider experimentation, customer segments, competitor response, distribution constraints, brand effects, and additional cost information.

## Future Improvements

- Run a controlled A/B pricing test design.
- Estimate separate elasticity by customer segment, region, or channel.
- Compare linear demand with log-log or nonlinear demand specifications.
- Add confidence intervals around simulated pricing outcomes.
- Include competitor response scenarios.
