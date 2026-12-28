# 5.2 GHz Second-Harmonic Cross-Coupled CMOS VCO

Schematic-level design, LTspice transient/FFT verification, and Python post-processing of a **2.6 GHz differential cross-coupled NMOS LC oscillator** extracting a **~5.0–5.2 GHz second harmonic** at the common-source tail node (push-push topology), inspired by Lam & Razavi (2000).

---

## Key Specifications

| Parameter | Value |
| :--- | :--- |
| **Topology** | Differential Cross-Coupled NMOS LC VCO (Push-Push 2nd Harmonic) |
| **Primary Tank Frequency ($f_0$)** | ~2.5 – 2.6 GHz |
| **Extracted Output Frequency ($2f_0$)** | 4.85 – 5.09 GHz (~4.8% tuning range) |
| **Supply Voltage ($V_{DD}$)** | 2.6 V |
| **Tail Bias Current ($I_{tail}$)** | 15 mA |
| **DC Power Consumption ($P_{DC}$)** | 39 mW |
| **Tail Resonator ($L_3 \parallel C_7$)** | 2 nH $\parallel$ 460 fF ($f_{res} \approx 5.25\text{ GHz}$) |
| **Modeled Tail Source Load** | 500 Ω $\parallel$ 200 fF |
| **Tail-Filter 2nd-Harmonic Gain** | **+2.30 dB** (-34.02 dB Baseline → -31.72 dB Modified) |
| **Tools Used** | LTspice, Python (Pandas, Matplotlib, NumPy) |

---

## Architecture Overview

1. **Differential Core ($M_1, M_2$):** A cross-coupled Level-1 NMOS pair (`W = 200 µm`, `L = 0.4 µm`, `Kp = 2 mA/V²`, `Vto = 0.7 V`) generates negative resistance ($R_{in} = -2/g_m$) to cancel LC tank losses and sustain oscillation at ~2.6 GHz.
2. **LC Tank & Parasitics:** Primary inductors (`L1 = L2 = 7 nH`) include explicit parallel parasitics (`C1 = C2 = 120 fF`), transistor gate-source capacitances (`C5 = C6 = 175 fF`), and tuning capacitance (`C3 = C4 = 80 fF` nominal, swept `60–100 fF`).
3. **Common-Source Second-Harmonic Extraction:** Because $M_1$ and $M_2$ switch alternately at $f_0$, the shared tail node (`V_TAIL`) experiences full-wave rectification, producing a strong $2f_0$ (~5 GHz) current component while cancelling the fundamental.
4. **Parallel LC Tail Filter ($L_3 = 2\text{ nH}, C_7 = 460\text{ fF}$):** Tuned to ~5.2 GHz between `V_TAIL` and the finite-impedance tail bias network (`15 mA || 500 Ω || 200 fF`). At resonance, the filter presents high impedance to the $2f_0$ current—boosting the extracted tail-node second harmonic by **+2.30 dB** (~30% voltage amplitude gain) and isolating the tank from tail-bias noise.

---

## Simulation Results

### 1. Tail-Node FFT: Baseline vs. LC-Filtered
Automated LTspice-to-Python FFT comparison of `V(v_tail)` with a finite-impedance tail load (`500 Ω || 200 fF`):

* **Baseline (No Filter):** `-34.02 dB`
* **Modified (5.2 GHz LC Tail Filter):** `-31.72 dB`
* **Net Gain:** **`+2.30 dB`**

![VCO Tail-Node FFT Comparison](VCO_FFT_Comparison.png)

### 2. Frequency Tuning Curve
Parametric tank capacitance sweep (`.step param Ctune 60f 100f 10f`), achieving **4.85 GHz to 5.09 GHz (~4.8%)** tuning range:

| Tank Capacitance (`Ctune`) | Extracted 2nd Harmonic Frequency |
| :---: | :---: |
| 60 fF | 5.09 GHz |
| 70 fF | 5.05 GHz |
| 80 fF | 5.00 GHz |
| 90 fF | 4.90 GHz |
| 100 fF | 4.85 GHz |

![VCO Tuning Curve](VCO_Tuning_Curve.png)

---

## Reproducing the Plots

```bash
pip install -r requirements.txt
python compare.py
python plot_tuning.py
```

---

## Modeling Scope & Limitations

* **Transistor & Bias Models:** Schematic-level proof of concept using a Level-1 NMOS SPICE model with explicit parasitic capacitors and a linearized tail load (`15 mA || 500 Ω || 200 fF`) rather than a foundry PDK or full MOSFET current mirror.
* **Tuning & Phase Noise:** Frequency tunability is evaluated via parametric capacitance sweeps rather than a physical accumulation-mode MOS varactor model. Phase noise is evaluated analytically rather than via Periodic Steady-State (PSS/PNOISE) simulation.

---

## Reference
* C. Lam and B. Razavi, *"A 2.6-GHz/5.2-GHz Frequency Synthesizer in 0.4-µm CMOS Technology,"* IEEE Journal of Solid-State Circuits, vol. 35, no. 5, pp. 788–794, May 2000.
