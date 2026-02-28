# Imports
import matplotlib.pyplot as plt
import matplotlib.ticker as mtick
import csv

# Functions
def calculate_profit(revenue, ads, cog, employee_cost, shopify_fee, refund_rate):
    shopify_cost = revenue * shopify_fee
    refund_cost =  revenue * refund_rate
    profit = revenue - shopify_cost - ads - cog - refund_cost - employee_cost
    return profit

def calculate_break_even_roas(cog_ratio, shopify_fee, refund_rate, fixed_cost_ratio):
    variable_cost_ratio = cog_ratio + shopify_fee + refund_rate
    denominator = 1 - variable_cost_ratio - fixed_cost_ratio
    
    if denominator <= 0:
        raise ValueError("Cost structure makes break-even ROAS undefined.")
    
    return 1 / denominator

def load_weekly_data(filename):
    revenue = []
    ads = []
    cog = []

    with open(filename, newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            revenue.append(float(row["revenue"]))
            ads.append(float(row["ads"]))
            cog.append(float(row["cog"]))

    return revenue, ads, cog

# Main execution
if __name__ == "__main__":
    
    # Weekly data
    revenue_ex_vat, ads_spend, cog = load_weekly_data("data.csv")

    # Fixed parameters
    employee_cost = 1949
    shopify_fee = 0.02
    refund_rate = 0.05
    days_per_month = 30.4

    # Validations
    if not (0 <= refund_rate <= 1):
        raise ValueError("Refund rate must be between 0 and 1.")

    if not (0 <= shopify_fee <= 1):
        raise ValueError("Shopify fee must be between 0 and 1.")

    # Monthly estimation
    days = len(revenue_ex_vat)

    total_weekly_revenue = sum(revenue_ex_vat)
    total_weekly_ads = sum(ads_spend)
    total_weekly_cog = sum(cog)

    avg_revenue_day = total_weekly_revenue/days
    avg_ads_day =  total_weekly_ads/days
    avg_cog_day = total_weekly_cog/days

    monthly_revenue = avg_revenue_day * days_per_month
    monthly_ads = avg_ads_day * days_per_month
    monthly_cog = avg_cog_day * days_per_month
    
    # Validations
    if monthly_revenue == 0:
        raise ValueError("Revenue cannot be zero.")

    if monthly_ads == 0:
        raise ValueError("Ads spend cannot be zero when calculating ROAS.")

    # Scenario parameters
    pessimistic_refund_rate = 0.08
    optimistic_refund_rate = 0.03
    ads_increase_rate = 0.15
    ads_decrease_rate = 0.10

    # Scenarios
    base_profit = calculate_profit(monthly_revenue, monthly_ads, monthly_cog, employee_cost, shopify_fee, refund_rate)

    pessimistic_profit = calculate_profit(monthly_revenue, monthly_ads * (1 + ads_increase_rate), monthly_cog, employee_cost, shopify_fee, pessimistic_refund_rate)

    optimistic_profit = calculate_profit(monthly_revenue,monthly_ads * (1 - ads_decrease_rate), monthly_cog, employee_cost, shopify_fee, optimistic_refund_rate)

    # Metrics
    gross_margin = (monthly_revenue - monthly_cog)/monthly_revenue
    net_margin = base_profit/monthly_revenue
    roas = monthly_revenue/monthly_ads

    # Break-even ROAS 
    cog_ratio = monthly_cog / monthly_revenue
    employee_ratio = employee_cost/monthly_revenue
    fixed_cost_ratio = employee_ratio
    break_even_roas = calculate_break_even_roas(cog_ratio, shopify_fee, refund_rate,fixed_cost_ratio)

    # Risk assessment (percentage margin of safety)
    margin_ratio = roas / break_even_roas - 1

    if margin_ratio < 0:
        risk_level = "HIGH"
    elif margin_ratio < 0.10:
        risk_level = "MODERATE"
    else:
        risk_level = "LOW"

    # Output
    print("\n=== BASE SCENARIO ===")
    print(f"Monthly Revenue: €{monthly_revenue:,.2f}")
    print(f"Monthly Profit: €{base_profit:,.2f}")
    print(f"Gross Margin: {gross_margin * 100:,.2f}%")
    print(f"Net Margin: {net_margin * 100:,.2f}%")
    print(f"ROAS: {roas:.2f}")
    print(f"Break-even ROAS: {break_even_roas:.2f}")

    print("\n=== SENSITIVITY IMPACT ===")
    print(f"Pessimistic Profit: €{pessimistic_profit:,.2f}")
    print(f"Optimistic Profit: €{optimistic_profit:,.2f}")

    print("\n=== BUSINESS RISK EVALUATION ===")
    print(f"Margin of Safety: {margin_ratio * 100:,.2f}%")
    print(f"RISK LEVEL: {risk_level}")

    print("\n=== STRATEGIC INSIGHT ===")

    if roas < break_even_roas:
        print("The business is not sustainable at current advertising efficiency.")
    else:
        print("The business is sustainable, but profitability is highly dependent on paid media performance.")


    # Visualization
    scenarios = ["Base", "Pessimistic", "Optimistic"]
    profits = [base_profit, pessimistic_profit, optimistic_profit]
    colors = ["blue", "red", "green"]

    plt.figure(figsize=(8, 5))
    bars = plt.bar(scenarios, profits, color=colors)

    # Break-even reference line
    plt.axhline(0, linestyle="--")

    for bar in bars:
        height = bar.get_height()
        plt.text(
            bar.get_x() + bar.get_width() / 2,
            height,
            f"€{height:,.0f}",
            ha="center",
            va="bottom"
        )

    plt.title("Monthly Profit by Scenario")
    plt.xlabel("Scenario")
    plt.ylabel("Profit (€)")
    plt.gca().yaxis.set_major_formatter(
        mtick.StrMethodFormatter('{x:,.0f}')
    )

    plt.tight_layout()
    plt.savefig("profit_scenarios.png")
    plt.show()


