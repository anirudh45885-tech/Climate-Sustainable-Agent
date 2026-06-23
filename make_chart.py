"""
Sustainability Chart Generator
--------------------------------
Reads the same mock CRM data, calculates emissions (same logic as
sustainability_agent.py), and produces a simple bar chart showing total
estimated CO2 by category: Energy, Shipping, Client Visits.

Run this after making sure mock_crm_data.csv is in the same folder.
Requires matplotlib - install with: pip install matplotlib
"""

import csv
import matplotlib.pyplot as plt

TRANSPORT_EMISSION_FACTORS = {
    "truck": 0.10,
    "rail": 0.03,
    "car": 0.15,
    "virtual": 0.0,
}
ENERGY_EMISSION_FACTOR = 0.7


def load_data(filepath):
    with open(filepath, newline="") as f:
        return list(csv.DictReader(f))


def total_emissions_by_category(rows):
    totals = {"Energy": 0.0, "Shipping": 0.0, "Client Visits": 0.0}
    for row in rows:
        shipment_km = float(row["shipment_distance_km"])
        shipment_freq = float(row["shipment_frequency_per_month"])
        shipment_mode = row["transport_mode"]
        visit_km = float(row["client_visit_distance_km"])
        visit_mode = row["visit_mode"]
        energy_kwh = float(row["monthly_energy_kwh"])

        totals["Shipping"] += shipment_km * shipment_freq * TRANSPORT_EMISSION_FACTORS.get(shipment_mode, 0.1)
        totals["Client Visits"] += visit_km * TRANSPORT_EMISSION_FACTORS.get(visit_mode, 0.1)
        totals["Energy"] += energy_kwh * ENERGY_EMISSION_FACTOR

    return totals


def plot_totals(totals):
    categories = list(totals.keys())
    values = [round(v, 1) for v in totals.values()]

    plt.figure(figsize=(7, 5))
    bars = plt.bar(categories, values, color=["#4C9A2A", "#2A6F97", "#A4133C"])
    plt.ylabel("Estimated CO2 (kg)")
    plt.title("Estimated Sustainability Impact by Category")

    for bar, value in zip(bars, values):
        plt.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 20,
                  f"{value} kg", ha="center", fontsize=10)

    plt.tight_layout()
    plt.savefig("emissions_chart.png")
    print("Chart saved as emissions_chart.png")
    plt.show()


if __name__ == "__main__":
    data = load_data("mock_crm_data.csv")
    totals = total_emissions_by_category(data)
    print("Totals by category (kg CO2):", totals)
    plot_totals(totals)
