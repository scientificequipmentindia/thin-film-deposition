# Thin-Film Deposition: Lab Protocols, Parameters & Reference Workflows

![Field](https://shields.io)
![License](https://shields.io)
![Maintained By](https://shields.io)

An open-access technical reference repository for researchers, materials scientists, and nanotechnology labs working with solution-processed thin films—including **perovskite photovoltaics, OLEDs, quantum dots, metal-oxide semiconductors, sol-gels, and photoresists**.

Maintained by the applications engineering team at [Navson Technologies](https://navsontech.com/), this repository provides standardized substrate preparation checklists, spin-coating parameter matrices, and ultrasonic spray pyrolysis guidelines to improve film uniformity and batch-to-batch repeatability.

---

## Table of Contents
1. [Standard Substrate Cleaning Protocol](#1-standard-substrate-cleaning-protocol)
2. [Spin Coating: Process Parameters & Hardware Notes](#2-spin-coating-process-parameters--hardware-notes)
3. [Ultrasonic Spray Pyrolysis: Automated Setup & Workflow](#3-ultrasonic-spray-pyrolysis-automated-setup--workflow)
4. [Peer-Reviewed Studies Using These Workflows](#4-peer-reviewed-studies-using-these-workflows)
5. [Contributing](#5-contributing)

---

## 1. Standard Substrate Cleaning Protocol

Surface contamination and poor wettability are the primary causes of pinholes and striations in solution-processed films. Follow this multi-stage cleaning sequence for ITO, FTO, glass, and silicon substrates prior to deposition:

1. **Detergent Wash:** Gently scrub substrates with a lint-free swab in a 2% Hellmanex III (or mild alkaline detergent) deionized (DI) water solution.
2. **Ultrasonic Bath Sequence:** Sonicate sequentially for **10–15 minutes** per solvent in a lab [ultrasonic cleaner](https://navsontech.com/ultra-sonic-cleaner-ntucl6/): 
   * Deionized (DI) water (2× rinse)
   * Acetone (removes organic residues)
   * Isopropyl Alcohol / IPA (removes acetone residue and displaces moisture)
3. **Drying:** Blow dry immediately using high-purity dry nitrogen ($N_2$) gas.
4. **Surface Activation:** Treat substrates in a UV-Ozone cleaner or oxygen plasma system for **10–15 minutes** immediately before coating to maximize surface energy and wettability.

---

## 2. Spin Coating: Process Parameters & Hardware Notes

Film thickness ($h$) during spin coating follows the empirical Meyerhofer relationship:

$$h \propto c \cdot \omega^{-1/2}$$

*(Where $c$ is solution concentration/viscosity and $\omega$ is angular velocity in RPM).*

### Baseline Starting Recipes by Material Class
*Parameters below serve as starting baselines for 5 mm to 150 mm (6") substrates using programmable [research spin coaters](https://navsontech.com/nt12000-10/) with multi-step ramp profiles—such as the compact [NT10000](https://navsontech.com/nt10000/) (glovebox-compatible, 500–10,000 RPM) or the [NT12000 Series](https://navsontech.com/nt12000/) (up to 12,000 RPM with USB run-log export):*

| Material System | Step 1: Spread Phase | Step 2: Thinning Phase | Acceleration | Target Thickness | Key Process Notes |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Photoresist (e.g., AZ 1518 / SU-8)** | 500 RPM (5–10 s) | 3,000–4,000 RPM (30 s) | 1,000–2,000 RPM/s | 1.0 – 5.0 µm | Use dynamic dispense for high-viscosity resists. |
| **Perovskite Precursor (Antisolvent)** | 1,000 RPM (10 s) | 4,000–5,000 RPM (30 s) | 2,000+ RPM/s | 350 – 550 nm | Drip antisolvent 10–15 s before end of Step 2. |
| **PEDOT:PSS (Hole Transport)** | 500 RPM (5 s) | 3,000–4,000 RPM (30 s) | 1,500 RPM/s | 30 – 50 nm | Filter through 0.45 µm PVDF syringe filter prior. |
| **Sol-Gel Metal Oxides ($TiO_2$, $ZnO$)** | 800 RPM (5 s) | 2,500–3,500 RPM (30 s) | 1,000 RPM/s | 40 – 100 nm | Anneal immediately on a precision hotplate. |
| **PMMA / Polymer Dielectrics** | 500 RPM (5 s) | 2,000–6,000 RPM (45 s) | 1,000 RPM/s | 100 nm – 1 µm | Requires chemical-resistant PTFE or polypropylene bowl. |

### Common Defect Troubleshooting
* **Comets / Streaks:** Caused by undissolved particles or premature solvent evaporation. *Fix:* Filter precursor solution and minimize dispense-to-spin delay.
* **Edge Bead Buildup:** Surface tension pulls fluid to substrate corners. *Fix:* Increase final spin speed or perform an edge-bead removal (EBR) solvent rinse.
* **Chuck Marks / Substrate Warping:** Excess vacuum pressure on thin glass or flexible PET. *Fix:* Switch to a vacuum-free or hybrid chuck adapter.

---

## 3. Ultrasonic Spray Pyrolysis: Automated Setup & Workflow

For large-area coatings, conformal coverage over textured surfaces, or continuous metal-oxide deposition, automated [ultrasonic spray pyrolysis systems](https://navsontech.com/spray-pyrolysis-ntpy01/) atomize precursor solutions into uniform micron-sized droplets without high-pressure air shearing:

1. **Chamber & Line Prep:** Seal the vacuum chamber, connect the peristaltic pump inlet to the precursor reservoir, and verify air-cooling and RF cable connections to the ultrasonic nozzle.
2. **Motion & Pitch Calibration:** Configure X-axis speed, X-axis travel length, and Y-axis pitch count to match substrate dimensions and achieve overlapping spray passes.
3. **Thermal & Flow Control:** Set the substrate hotplate temperature, adjust Z-axis nozzle height, and calibrate peristaltic flow volume before initiating the automated YX travel sequence.

---

## 4. Peer-Reviewed Studies Using These Workflows

Researchers utilizing Navson thin-film deposition systems have published peer-reviewed methodologies across biomaterials, surface engineering, and photovoltaics, including:

* **Biomaterials & Mineralization:** *Liquid Crystalline Hydroxyapatite Nanorods Orchestrate Hierarchical Bone-Like Mineralization* — University College London (UCL), published in *Small*.
* **Slippery Liquid-Infused Porous Surfaces (SLIPS):** *Can Microcavitated Slippery Surfaces Outperform Micropillared and Untextured?* — IIT Gandhinagar, published in *Langmuir*.
* **Marine Corrosion Resistance:** *Long-term durability and corrosion resistance of hydrothermally etched slippery AA5083 surfaces under brine water up to 4 months* — IIT Gandhinagar, published in *Surfaces and Interfaces*.

Full citations and application notes are indexed on the [Navson Research Publications](https://navsontech.com/publications/) archive.

---

## 5. Contributing

Pull requests and issues are welcome! If you would like to contribute verified spin curves, solvent compatibility charts, or Python scripts for Meyerhofer film-thickness modeling, please open a PR with clear experimental conditions (solvent, concentration, spin profile, and substrate dimensions).
