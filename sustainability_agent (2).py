"""
Sustainability Insights Agent - Starter Script
------------------------------------------------
What this does (in plain steps):
1. Reads a small CRM-style dataset (supplier shipments + client visits + energy use)
2. Calculates a *rough* estimated carbon footprint contribution for each row,
   using simplified public average emission factors (not scientifically precise,
   just enough to make the output meaningful)
3. Builds a clear text prompt summarizing the data
4. Sends that prompt to an LLM (placeholder function - swap in your OnDemand
   agent call here) to generate a plain-English sustainability report +
   recommendations

You don't need deep ML or climate-science knowledge for this - the "agent"
part is just: structured data -> reasoning via LLM -> readable output.
"""

import csv

# ---- Step 1: Very rough, simplified emission factors (kg CO2 per km, per mode) ----
# These are illustrative averages, not precise figures. Good enough for a
# learning project. You can cite typical ranges in your write-up.
TRANSPORT_EMISSION_FACTORS = {
    "truck": 0.10,      # kg CO2 per km (freight truck, rough average)
    "rail": 0.03,       # kg CO2 per km (rail freight, much lower than truck)
    "car": 0.15,        # kg CO2 per km (single car trip)
    "virtual": 0.0,     # no travel emissions for virtual client visits
}

ENERGY_EMISSION_FACTOR = 0.7  # kg CO2 per kWh (rough grid average, varies by country)


def load_data(filepath):
    rows = []
    with open(filepath, newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            rows.append(row)
    return rows


def estimate_emissions(rows):
    """Add a rough estimated kg CO2 footprint to each record."""
    for row in rows:
        shipment_km = float(row["shipment_distance_km"])
        shipment_freq = float(row["shipment_frequency_per_month"])
        shipment_mode = row["transport_mode"]
        visit_km = float(row["client_visit_distance_km"])
        visit_mode = row["visit_mode"]
        energy_kwh = float(row["monthly_energy_kwh"])

        shipment_emissions = (
            shipment_km * shipment_freq * TRANSPORT_EMISSION_FACTORS.get(shipment_mode, 0.1)
        )
        visit_emissions = visit_km * TRANSPORT_EMISSION_FACTORS.get(visit_mode, 0.1)
        energy_emissions = energy_kwh * ENERGY_EMISSION_FACTOR

        row["estimated_shipment_co2_kg"] = round(shipment_emissions, 1)
        row["estimated_visit_co2_kg"] = round(visit_emissions, 1)
        row["estimated_energy_co2_kg"] = round(energy_emissions, 1)
        row["estimated_total_co2_kg"] = round(
            shipment_emissions + visit_emissions + energy_emissions, 1
        )
    return rows


def build_prompt(rows):
    """Turn the calculated data into a clear prompt for the LLM agent."""
    lines = []
    for row in rows:
        lines.append(
            f"- Supplier {row['supplier_name']} ({row['supplier_location']}), "
            f"shipped via {row['transport_mode']} {row['shipment_frequency_per_month']}x/month "
            f"over {row['shipment_distance_km']} km "
            f"(~{row['estimated_shipment_co2_kg']} kg CO2). "
            f"Client {row['client_name']} visited via {row['visit_mode']} "
            f"over {row['client_visit_distance_km']} km (~{row['estimated_visit_co2_kg']} kg CO2). "
            f"Monthly energy use: {row['monthly_energy_kwh']} kWh "
            f"(~{row['estimated_energy_co2_kg']} kg CO2)."
        )

    data_summary = "\n".join(lines)

    prompt = f"""You are a sustainability analyst agent reviewing a small business's
CRM operational data. Below is a record-by-record breakdown of estimated
CO2 contributions from shipments, client visits, and energy use.

{data_summary}

Based on this data, write:
1. A short plain-English summary (3-4 sentences) of where this business's
   biggest sustainability impact areas are.
2. Three specific, practical recommendations to reduce footprint
   (e.g., shifting transport modes, consolidating shipments, reducing
   in-person visits where virtual is viable).

Keep the tone clear and business-friendly, not overly technical.
"""
    return prompt


def call_llm_agent(prompt):
    """
    PLACEHOLDER - replace this with your actual OnDemand agent call.
    For now, this just prints the prompt so you can manually paste it
    into your OnDemand platform or any LLM chat to see the output.
    """
    print("=" * 60)
    print("PROMPT TO SEND TO YOUR AGENT / LLM:")
    print("=" * 60)
    print(prompt)
    print("=" * 60)
    print("(Replace call_llm_agent() with your OnDemand API call to automate this)")


if __name__ == "__main__":
    data = load_data("mock_crm_data.csv")
    data_with_emissions = estimate_emissions(data)
    prompt = build_prompt(data_with_emissions)
    call_llm_agent(prompt)
