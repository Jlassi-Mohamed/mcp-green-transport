from fastmcp import FastMCP

mcp = FastMCP("green-transport-server")

EMISSION_FACTORS = {
    "car": 0.21,
    "plane": 0.255,
    "train": 0.04,
    "bus": 0.08,
    "bike": 0,
    "walking": 0,
}

HEALTH_FACTORS = {
    "bike": 35.0,
    "walking": 60.0
}

COST_FACTORS = {
    "car": 0.18,
    "plane": 0.12,
    "train": 0.10,
    "bus": 0.08,
    "bike": 0.01,
    "walking": 0.00
}



@mcp.tool()
def calculate_trip_emissions(distance_km: float, transport_mode: str) -> str:
    """
    Calculate the estimated CO2 emissions for a specific trip.
    
    Args:
        distance_km: Length of the trip in kilometers.
        transport_mode: The mode of transport (car, plane, train, bus, bike).
    """
    normalized_mode = transport_mode.lower().strip().replace(" ", "_")
    
    if normalized_mode not in EMISSION_FACTORS:
        available = ", ".join(EMISSION_FACTORS.keys())
        return f"Error: '{transport_mode}' is not a recognized mode. Please use one of: {available}."
    
    emissions = distance_km * EMISSION_FACTORS[normalized_mode]
    return f"A {distance_km}km trip via {transport_mode} emits approximately {emissions:.2f} kg of CO2."

@mcp.tool()
def compare_transport_modes(distance_km: float) -> str:
    """
    Compare the carbon footprint of different transport modes for a specific distance.
    
    Args:
        distance_km: The distance to compare in kilometers.
    """
    results = [f"### Carbon Footprint Comparison ({distance_km} km)"]
    
    # Sort by impact (highest to lowest)
    sorted_modes = sorted(EMISSION_FACTORS.items(), key=lambda x: x[1], reverse=True)
    
    for mode, factor in sorted_modes:
        emissions = distance_km * factor
        display_name = mode.replace('_', ' ').title()
       
        max_factor = EMISSION_FACTORS["car"]
        bar_length = int((factor / max_factor) * 10) if max_factor > 0 else 0
        bar = "█" * bar_length + "░" * (10 - bar_length)
        
        results.append(f"- **{display_name}**: {emissions:.2f} kg CO2  `{bar}`")
    
    return "\n".join(results)

@mcp.tool()
def yearly_commute_impact(distance_km: float, transport_mode: str, days_per_week: int = 5) -> str:
    """
    Analyze the long-term environmental impact of a daily commute over a full year.
    
    Args:
        distance_km: One-way distance of the commute in kilometers.
        transport_mode: The mode of transport used.
        days_per_week: Number of commuting days per week (default is 5).
    """
    normalized_mode = transport_mode.lower().strip().replace(" ", "_")
    
    if normalized_mode not in EMISSION_FACTORS:
        return f"Error: Mode '{transport_mode}' not found. Available: {', '.join(EMISSION_FACTORS.keys())}"
    
    daily_round_trip = distance_km * 2
    annual_distance = daily_round_trip * days_per_week * 52
    annual_emissions = annual_distance * EMISSION_FACTORS[normalized_mode]
    
    trees_needed = annual_emissions / 25
    
    return (
        f"## Annual Commute Impact Report\n\n"
        f"- **Route**: {distance_km} km one-way ({daily_round_trip} km daily)\n"
        f"- **Transport Mode**: {transport_mode}\n"
        f"- **Annual Distance Traveled**: {annual_distance:,.0f} km\n"
        f"- **Total Yearly CO2 Emissions**: **{annual_emissions:.2f} kg**\n\n"
        f"### What does this mean?\n"
        f"- It would take **{trees_needed:.1f} mature trees** one full year to absorb this CO2."
    )

@mcp.tool()
def suggest_green_alternatives(distance_km: float, current_mode: str) -> str:
    """
    Suggest greener alternatives for a trip and calculate potential CO2, cost, and health benefits.
    
    Args:
        distance_km: Length of the trip in kilometers.
        current_mode: The mode of transport currently being used or considered (car, plane, train, bus, bike, walking).
    """
    current_mode = current_mode.lower().strip().replace(" ", "_")
    if current_mode not in EMISSION_FACTORS:
        return f"Error: Mode '{current_mode}' not recognized. Available: {', '.join(EMISSION_FACTORS.keys())}"
    
    current_emissions = distance_km * EMISSION_FACTORS[current_mode]
    current_cost = distance_km * COST_FACTORS.get(current_mode, 0)
    
    results = [f"## 🌿 Green Alternatives for your {distance_km}km Trip\n"]
    results.append(f"Current selection (**{current_mode.replace('_', ' ').title()}**) emits {current_emissions:.2f}kg CO2 and costs approx ${current_cost:.2f}.\n")
    
    alternatives = [m for m, f in EMISSION_FACTORS.items() if f < EMISSION_FACTORS[current_mode]]
    
    if not alternatives:
        return f"Excellent! **{current_mode.replace('_', ' ').title()}** is already one of the greenest options available."
    
    results.append("### Better Options:")
    
    for alt in sorted(alternatives, key=lambda x: EMISSION_FACTORS[x]):
        alt_emissions = distance_km * EMISSION_FACTORS[alt]
        alt_cost = distance_km * COST_FACTORS.get(alt, 0)
        savings = current_emissions - alt_emissions
        money_saved = current_cost - alt_cost
        
        impact_str = f"- **{alt.replace('_', ' ').title()}**: Save {savings:.2f}kg CO2"
        if money_saved > 0:
            impact_str += f" and ${money_saved:.2f}"
            
        if alt in HEALTH_FACTORS:
            calories = distance_km * HEALTH_FACTORS[alt]
            impact_str += f" | 🔥 Burn {calories:.0f} calories"
            
        results.append(impact_str)
        
    return "\n".join(results)
    
if __name__ == "__main__":
    mcp.run()
