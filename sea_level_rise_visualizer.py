"""Sea Level Rise Visualizer - compare sea-level projections by 2100.

Shows projected global mean sea-level rise for three emissions scenarios
(low, medium, high) based on IPCC AR6-style central values, as a table
and an ASCII chart. No API, no internet needed.
"""

# scenario -> (label, rise by 2050 cm, rise by 2100 cm, description)
SCENARIOS = {
    "low": ("Low emissions (SSP1-1.9)", 18, 38,
            "Strong climate action, net-zero around 2050."),
    "medium": ("Medium emissions (SSP2-4.5)", 21, 56,
               "Current policies roughly continue."),
    "high": ("High emissions (SSP5-8.5)", 24, 77,
             "Fossil-fuel heavy growth, little action."),
}

YEARS = [2030, 2050, 2070, 2100]


def projection(scenario, year):
    """Linear interpolation between the 2050 and 2100 anchor points,
    starting from ~0 cm in 2020."""
    _, cm2050, cm2100, _ = SCENARIOS[scenario]
    if year <= 2020:
        return 0.0
    if year <= 2050:
        return cm2050 * (year - 2020) / 30.0
    return cm2050 + (cm2100 - cm2050) * (year - 2050) / 50.0


def table():
    print(f"{'Year':<6}" + "".join(f"{s.title():>10}" for s in SCENARIOS))
    print("-" * 38)
    for year in YEARS:
        row = "".join(f"{projection(s, year):>9.1f} " for s in SCENARIOS)
        print(f"{year:<6}{row}cm")


def chart(scenario):
    label, _, _, desc = SCENARIOS[scenario]
    print(f"\n{label} - {desc}")
    peak = projection(scenario, 2100)
    for year in YEARS:
        value = projection(scenario, year)
        bar = "#" * max(1, round(value / peak * 40))
        print(f"{year} | {bar:<40} {value:5.1f} cm")


def demo():
    print("Sea Level Rise Visualizer (demo)")
    print("Projected global mean sea-level rise vs 2020")
    print("-" * 40)
    table()
    chart("medium")
    print("\nNote: values are central estimates; actual rise varies by "
          "region.")


def main():
    print("=== Sea Level Rise Visualizer ===")
    print("Scenarios:")
    for key, (label, _, _, desc) in SCENARIOS.items():
        print(f"  {key}: {label} - {desc}")
    print("\nProjected rise (cm) vs 2020:")
    table()
    choice = input("\nChart which scenario (low/medium/high)? ").strip()
    if choice in SCENARIOS:
        chart(choice)
    else:
        print("Unknown scenario - showing all three.")
        for key in SCENARIOS:
            chart(key)


if __name__ == "__main__":
    import sys
    if "--demo" in sys.argv:
        demo()
    else:
        main()
