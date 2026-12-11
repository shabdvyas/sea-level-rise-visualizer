# Sea Level Rise Visualizer

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![Status](https://img.shields.io/badge/Status-Working-brightgreen)

Visualise projected sea-level rise by 2100 under low, medium and high emissions scenarios.

## Features

- IPCC-style projections for 2030, 2050, 2070 and 2100
- Three emissions scenarios (low / medium / high)
- Comparison table plus ASCII bar chart per scenario
- Linear interpolation between anchor years
- Built-in demo with table and medium-scenario chart

## How to Run

```bash
python3 sea_level_rise_visualizer.py
```

Try the built-in demo (no input needed):

```bash
python3 sea_level_rise_visualizer.py --demo
```

## Example Output

```
Year           Low    Medium      High
--------------------------------------
2030          6.0       7.0       8.0 cm
2050         18.0      21.0      24.0 cm
2070         25.2      35.0      45.2 cm
2100         38.0      56.0      77.0 cm
```

## Author

**Shabd Vyas** — Junior AI Engineer

- Portfolio: [shabdvyas.in](https://shabdvyas.in)
- GitHub: [github.com/shabdvyas](https://github.com/shabdvyas)
