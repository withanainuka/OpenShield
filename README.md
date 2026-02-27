# OpenShield

OpenShield is a Python-based radiation intensity simulator and shielding optimizer.
It models inverse-square distance decay and exponential attenuation through shielding.

## Features
- Inverse-square radiation intensity model
- Shielding attenuation using `exp(-mu * x)`
- Minimum thickness solver to meet a safe intensity threshold
- Material comparison (lead, concrete, water)
- 2D intensity heatmap visualization

## How to Run
1. Install dependencies:
   - `pip install matplotlib`
2. Run:
   - `python main.py`

## Notes
- Material attenuation coefficients (mu) are demo presets.
- Future work: energy-dependent mu values, better optimization (binary search), 2D grid heatmap with imshow, unit handling, and validation against references.