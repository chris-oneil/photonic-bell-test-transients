# Photonic Bell Test setting-dependent detection efficiency simulation

This repository contains the numerical integration code for the paper: **"Uncharacterized In-Situ Polarization-Dependent Efficiency and Dynamic Eberhard Bounds in Photonic Bell Tests"**.

It evaluates the impact of dynamic, setting-dependent detection efficiency variance ($\eta_{\text{var}}$) on the classical CHSH inequality bounds under physical constraints, demonstrating how uncharacterized transient hardware stress (such as EOM driver ringing and subsequent beam walk-off) systematically inflates the classical threshold.

## Theoretical Background

In high-speed photonic Bell tests, perfect square-wave transitions for basis switching do not exist. Cable impedance mismatches and parasitic inductance induce electrical ringing (voltage overshoots) in the electro-optic modulators (EOMs) driving basis selections. Because phase retardation is linearly proportional to the applied voltage, this ringing prevents clean orthogonal rotation, resulting in an uncompensated transient error angle. 

When coupled with transient spatial beam steering (walk-off) at the Superconducting Nanowire Single-Photon Detector (SNSPD) lattice, this direction-dependent translation skews the absorption efficiency gradients. This physical mechanism broadens the acceptance geometry from a symmetric double-angle quarter-wave response ($\cos^2(2\theta)$) to an asymmetric single-angle half-wave response ($\cos^2(\theta)$), establishing a dynamic, setting-dependent sub-ensemble bias.

This simulation models the localized efficiency $\eta(a, \lambda)$ of the composite Polarizing Beam Splitter (PBS) to SNSPD channel as:
$$\eta(a, \lambda) = \text{clip}\left(\eta_{\text{base}} + \eta_{\text{var}} \cos^2(\theta_{\text{basis}} - \lambda), 0.0, 1.0\right)$$

Applying a strict physical probability boundary of $\eta_{\text{base}} + \eta_{\text{var}} \le 1.0$, the code simulates classical particle emissions across the standard CHSH maximum-violation settings to find the maximum classical correlation $S_{\text{max}}$ and the total-variation distance (L1 dispersion $\delta$) from a uniform prior.

## Repository Structure

- `simulation.py`: Core Monte Carlo numerical integration script simulating $1,000,000$ classical particle emissions per basis configuration.
- `generate_schematic.py`: Matplotlib script generating the publication-grade physical schematic (`schematic_combined.pdf` / `schematic_combined.svg`).

## Installation

To run the simulation and generate the figures, ensure you have Python 3.x along with `numpy` and `matplotlib` installed:

```bash
pip install numpy matplotlib
```

## Running the Simulation

Run the core simulation script to reproduce the literature benchmarks and physically constrained limits:

```bash
python simulation.py
```

### Reproducible Scenarios

The simulation script evaluates three distinct physical configurations:

1. **Literature Benchmark ($\eta_{\text{var}} = 0.05$, Double-Angle)**:
   Models static, isolated laboratory SNSPD Polarization-Dependent Efficiency (PDE) bounds.
   * **Expected Bound**: $S_{\text{max}} \approx 2.001$, $\delta \approx 0.020$ (strictly bounded near the classical limit $S=2$).

2. **Maximized Variance Ceiling ($\eta_{\text{var}} = 0.48$, Double-Angle)**:
   Simulates maximum possible setting-dependent variance under double-angle response constraints at macroscopic efficiency $\bar{\eta} = 74\%$.
   * **Expected Bound**: $S_{\text{max}} \approx 2.044$, $\delta \approx 0.185$.

3. **Physically Constrained Single-Angle Limit ($\eta_{\text{var}} = 0.52$, Single-Angle)**:
   Simulates transient EOM-induced spatial beam walk-off leading to a single-angle response under strict physical constraints ($\eta_{\text{base}} + \eta_{\text{var}} = 1.0$).
   * **Expected Bound**: $S_{\text{max}} \approx 2.264$, $\delta \approx 0.199$. This closes $66\%$ of the gap between the classical bound ($S=2.0$) and the experimental observation ($S \approx 2.40$).

## Generating the Schematic

To regenerate the publication-grade multi-panel vector diagrams:

```bash
python generate_schematic.py
```

This generates:
- `eom_ringing_asset.svg`: Transient voltage ringing response plot.
- `snspd_walkoff_asset.svg`: Top-down view of nanowire lattice displaying beam walk-off.
- `schematic_combined.pdf` / `schematic_combined.svg`: Professional, aligned, publication-ready multi-panel figure containing connecting logic.
