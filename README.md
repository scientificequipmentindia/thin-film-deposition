# Thin-Film Deposition: Protocols, Parameters & Reference Workflows

![Research](https://shields.io)
![License](https://shields.io)
![Status](https://shields.io)

An open-access technical reference repository for researchers, materials scientists, and nanotechnology labs working with solution-processed thin films—including **perovskite photovoltaics, OLEDs, metal-oxide semiconductors, sol-gels, and photoresists**.

Maintained by the applications engineering team at [Navson Technologies](https://navsontech.com/), this repository provides standardized substrate preparation checklists, spin-coating parameter matrices, and ultrasonic spray pyrolysis guidelines to improve film uniformity and batch-to-batch repeatability.

---

## Table of Contents
1. [Standard Substrate Cleaning Protocol](#1-standard-substrate-cleaning-protocol)
2. [Spin Coating: Process Parameters & Troubleshooting](#2-spin-coating-process-parameters--troubleshooting)
3. [Ultrasonic Spray Pyrolysis: Nozzle & Droplet Reference](#3-ultrasonic-spray-pyrolysis-nozzle--droplet-reference)
4. [Citations & Peer-Reviewed Applications](#4-citations--peer-reviewed-applications)
5. [Contributing](#5-contributing)

---

## 1. Standard Substrate Cleaning Protocol

Surface contamination and poor wettability are the primary causes of pinholes and striations in solution-processed films. Follow this multi-stage cleaning sequence for ITO, FTO, glass, and silicon substrates prior to deposition:

1. **Detergent Wash:** Gently scrub substrates with a lint-free swab in a 2% Hellmanex III (or mild alkaline detergent) deionized (DI) water solution.
2. **Ultrasonic Bath Sequence:** Sonicate sequentially for **10–15 minutes** per solvent in an [ultrasonic cleaner](https://navsontech.com/ultra-sonic-cleaner-ntucl6/):
   * Deionized (DI) water (2x rinse)
   * Acetone (removes organic residues)
   * Isopropyl Alcohol / IPA (removes acetone residue and displaces moisture)
3. **Drying:** Blow dry immediately using high-purity dry nitrogen ($N_2$) gas.
4. **Surface Activation:** Treat substrates in a UV-Ozone cleaner or oxygen plasma system for **10–15 minutes** immediately before coating to maximize surface energy and wettability.

---

## 2. Spin Coating: Process Parameters & Troubleshooting

Film thickness ($h$) during spin coating follows the empirical Meyerhofer relationship:

$$h \propto c \cdot \omega^{-1/2}$$

*(Where $c$ is solution concentration/viscosity and $\omega$ is angular velocity in RPM).*

### Typical Starting Recipes by Material Class
*Parameters below serve as baseline starting points for 1" × 1" to 6" substrates using programmable [research spin coaters](https://navsontech.com) with multi-step ramp control (such as the [NT12000 Series](https://navsontech.com/nt12000)):*

| Material System | Step 1: Spread Phase | Step 2: Thinning Phase | Acceleration | Target Thickness | Key Notes |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Photoresist (e.g., SU-8 / AZ)** | 500 RPM (5–10 s) | 3,000–4,000 RPM (30 s) | 1,000–2,000 RPM/s | 1.0 – 5.0 µm | Use dynamic dispense for high-viscosity resists. |
| **Perovskite Precursor (Antisolvent)** | 1,000 RPM (10 s) | 4,000–5,000 RPM (30 s) | 2,000+ RPM/s | 350 – 550 nm | Drip antisolvent 10–15 s before end of Step 2. |
| **PEDOT:PSS (Hole Transport)** | 500 RPM (5 s) | 3,000–4,000 RPM (30 s) | 1,500 RPM/s | 30 – 50 nm | Filter through 0.45 µm PVDF syringe filter prior. |
| **Sol-Gel Metal Oxides ($TiO_2$, $ZnO$)** | 800 RPM (5 s) | 2,500–3,500 RPM (30 s) | 1,000 RPM/s | 40 – 100 nm | Anneal immediately on a precision hotplate. |
| **PMMA / Polymer Dielectrics** | 500 RPM (5 s) | 2,000–6,000 RPM (45 s) | 1,000 RPM/s | 100 nm – 1 µm | Requires chemical-resistant polypropylene chamber. |

### Common Defect Troubleshooting
* **Comets / Streaks:** Caused by undissolved particles or premature solvent evaporation. *Fix:* Filter precursor solution and lower initial dispense delay.
* **Edge Bead Buildup:** Surface tension pulls fluid to substrate corners. *Fix:* Increase final spin speed or perform an edge-bead removal (EBR) solvent rinse.
* **Chuck Marks / Substrate Warping:** Excess vacuum pressure on thin glass or flexible PET. *Fix:* Switch to a vacuum-free chuck adapter or lower vacuum threshold.

---

## 3. Ultrasonic Spray Pyrolysis: Nozzle & Droplet Reference

For large-area coatings, conformal coverage over textured surfaces, or continuous metal-oxide deposition (e.g., $SnO_2$, $ZnO$, $CuO$), [ultrasonic spray pyrolysis systems](https://navsontech.com/spray-pyrolysis-ntpy01/) atomize precursors into uniform micron-sized droplets without high-pressure air shearing.

| Ultrasonic Frequency | Median Droplet Diameter | Typical Flow Rate | Recommended Applications |
| :--- | :--- | :--- | :--- |
| **60 kHz** | ~40 µm | Up to 5.0 mL/min | Thick protective coatings, transparent conducting oxides (TCOs) |
| **120 kHz** | ~25 µm | Up to 3.0 mL/min | Solar cell buffer layers, gas sensor films, catalytic coatings |
| **180 kHz** | ~14 µm | Up to 3.0 mL/min | Ultra-thin nanofilms, precision MEMS, uniform perovskite layers |

---

## 4. Citations & Peer-Reviewed Applications

Researchers using Navson instrumentation for thin-film fabrication (including PDMS, hydroxyapatite, and nanostructured coatings at institutions such as IIT Gandhinagar) can explore published methodologies on the [Navson Research Publications Index](https://navsontech.com/publications/).

---

## 5. Contributing

Pull requests and issues are welcome! If you would like to contribute verified spin curves, solvent compatibility charts, or Python scripts for film thickness modeling, please open a PR with clear experimental conditions (solvent, concentration, temperature, and substrate size).
