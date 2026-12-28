**English** | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md) | [Français](README.fr.md) | [Español](README.es.md)

# 0 vs 1: The Same LAMS Scale, 4 Regional Parameter Sets, a 2× Spread

[![Domain](https://img.shields.io/badge/domain-Health-%26-Clinical-2563EB)](https://www.supercalculator.top) [![Sub-category](https://img.shields.io/badge/sub-HC-04-0F172A)](https://www.supercalculator.top) [![Zenodo](https://img.shields.io/badge/Zenodo-DOI_10%2E5281%2Fzenodo%2E25479952-blue)](https://doi.org/10.5281/zenodo.25479952) [![Kaggle](https://img.shields.io/badge/Kaggle-DOI_10%2E34740%2Fkaggle%2Fdsv%2F24674451-20BEFF)](https://doi.org/10.34740/kaggle/dsv/24674451) [![HuggingFace](https://img.shields.io/badge/HuggingFace-DOI_10%2E57967%2Fhf%2F12633-FFD21E)](https://doi.org/10.57967/hf/12633)

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

> Cite or download this repository using the three registered DOIs above.

**The Los Angeles Motor Scale (LAMS) for respiratory and critical care ICU, run across 4 regional parameter sets — a single facial-droop step from 0 to 1 doubles the total.**

| Field | Value |
| --- | --- |
| Content type | `data_trend_report` (trend) |
| Domain | Health & Clinical / 医学临床 (`HC`) |
| Sub-category | Respiratory & Critical Care / 呼吸与重症 ICU (`HC-04`) |
| Calculators | 2 |
| Article ID | `TRD-02471` |
| License | MIT © TRANSCEND DATA LLC |

## Key takeaways

> Same LAMS instrument, one facial-droop parameter moving from 0 to 1, and the total jumps from 0 to 1 — a 100% relative increase on a 0–5 scale.

### Questions answered in the full report

- **Why do the 4 parameter sets only produce totals of 0 and 1?**
- **What do 0 and 1 mean clinically?**
- **Can these numbers represent real regional prevalence differences?**
- **How can I reproduce these results?**

## Formula & parameter matrix

### Inputs

| Calculator | Input key | Type | Default | Unit | Allowed units |
| --- | --- | --- | ---: | --- | --- |
| `los-angeles-motor-scale-lams--hc-2186` | `facial_droop` | select | 0 | score | score |
| `los-angeles-motor-scale-lams--hc-2186` | `arm_weakness` | select | 0 | score | score |
| `los-angeles-motor-scale-lams--hc-2186` | `grip_strength` | select | 0 | score | score |
| `f3-lab-05-055--hc-3224` | `sodium` | number | 140 | mmol/L | mmol/L |
| `f3-lab-05-055--hc-3224` | `chloride` | number | 104 | mmol/L | mmol/L |
| `f3-lab-05-055--hc-3224` | `bicarbonate` | number | 24 | mmol/L | mmol/L |
| `f3-lab-05-055--hc-3224` | `albumin` | number | 40 | g/L | g/L, g/dL |
| `f3-lab-05-055--hc-3224` | `phosphate` | number | 1.1 | mmol/L | mmol/L, mg/dL |
| `f3-lab-05-055--hc-3224` | `patient_temperature` | number | 37 | °C | °C, °F |
| `f3-lab-05-055--hc-3224` | `ph` | number | 7.4 | 1 | 1 |
| `f3-lab-05-055--hc-3224` | `paco2` | number | 40 | mmHg | mmHg, kPa |
| `f3-lab-05-055--hc-3224` | `pao2` | number | 90 | mmHg | mmHg, kPa |
| `f3-lab-05-055--hc-3224` | `fio2` | number | 0.21 | 1 | 1 |
| `f3-lab-05-055--hc-3224` | `lactate` | number | 1 | mmol/L | mmol/L, mg/dL |

### Outputs

| Calculator | Output key | Unit | Precision | Primary |
| --- | --- | --- | ---: | :---: |
| `los-angeles-motor-scale-lams--hc-2186` | `lams_total` | score | 0 | ✓ |
| `los-angeles-motor-scale-lams--hc-2186` | `facial_score` | score | 0 |  |
| `los-angeles-motor-scale-lams--hc-2186` | `arm_score` | score | 0 |  |
| `los-angeles-motor-scale-lams--hc-2186` | `grip_score` | score | 0 |  |
| `los-angeles-motor-scale-lams--hc-2186` | `lvo_flag` | flag | 0 |  |
| `f3-lab-05-055--hc-3224` | `anion_gap_corrected` | mmol/L | 2 | ✓ |
| `f3-lab-05-055--hc-3224` | `anion_gap_raw` | mmol/L | 2 |  |
| `f3-lab-05-055--hc-3224` | `anion_gap_albumin` | mmol/L | 2 |  |
| `f3-lab-05-055--hc-3224` | `anion_gap_phosphate` | mmol/L | 2 |  |
| `f3-lab-05-055--hc-3224` | `temperature_correction_factor` | 1 | 4 |  |
| `f3-lab-05-055--hc-3224` | `delta_ratio` | 1 | 2 |  |
| `f3-lab-05-055--hc-3224` | `ph_corrected` | 1 | 3 |  |
| `f3-lab-05-055--hc-3224` | `paco2_corrected` | mmHg | 2 |  |
| `f3-lab-05-055--hc-3224` | `pao2_corrected` | mmHg | 2 |  |
| `f3-lab-05-055--hc-3224` | `pf_ratio` | mmHg | 1 |  |

### Core formulas (extracted from src/ steps)

| Calculator | Formula |
| --- | --- |
| `los-angeles-motor-scale-lams--hc-2186` | — |
| `f3-lab-05-055--hc-3224` | `Na, Cl, HCO3, Alb, Pi, T, pH, PaCO2, PaO2, FiO2 -> SI` |
| `f3-lab-05-055--hc-3224` | `AG = Na - (Cl + HCO3)` |
| `f3-lab-05-055--hc-3224` | `AG_alb = AG + 2.5 * (40 - Alb[g/L]) / 10` |
| `f3-lab-05-055--hc-3224` | `AG_Pi = AG_alb + 0.25 * (1.1 - Pi[mmol/L])` |

## Related calculators

Every calculator below is a real, dependency-free implementation in `src/`.

- **[Los Angeles Motor Scale (LAMS) Calculator](https://www.supercalculator.top/calc/los-angeles-motor-scale-lams--hc-2186)** — `HC-2186` / `los-angeles-motor-scale-lams--hc-2186`
  - Inputs: facial_droop (score), arm_weakness (score), grip_strength (score)
  - Outputs: lams_total (score), facial_score (score), arm_score (score), grip_score (score), lvo_flag (flag)
  - Standard ref: `REF-HC-04` · Source: `src/los-angeles-motor-scale-lams--hc-2186.js`, `src/los-angeles-motor-scale-lams--hc-2186.py`
- **[Blood Gas & Acid-Base Interpretation: Anion Gap (AG) with Temperature Correction](https://www.supercalculator.top/calc/f3-lab-05-055--hc-3224)** — `HC-3224` / `f3-lab-05-055--hc-3224`
  - Inputs: sodium (mmol/L), chloride (mmol/L), bicarbonate (mmol/L), albumin (g/L), phosphate (mmol/L), patient_temperature (°C), ph (1), paco2 (mmHg), pao2 (mmHg), fio2 (1), lactate (mmol/L)
  - Outputs: anion_gap_corrected (mmol/L), anion_gap_raw (mmol/L), anion_gap_albumin (mmol/L), anion_gap_phosphate (mmol/L), temperature_correction_factor (1), delta_ratio (1), ph_corrected (1), paco2_corrected (mmHg), pao2_corrected (mmHg), pf_ratio (mmHg)
  - Standard ref: `F3-CLSIC28` · Source: `src/f3-lab-05-055--hc-3224.js`, `src/f3-lab-05-055--hc-3224.py`

## Repository layout

```text
0-vs-1-the-same-lams-scale-4-regional-parameter-sets-a-2-spread/
├── README.md · README.zh-CN.md · README.zh-TW.md
├── README.ja.md · README.fr.md · README.es.md
├── insights.md
├── SKILL.md
├── mcp-config.json
├── preview.html
├── package.json
├── LICENSE
├── src/   (one .js + .py per calculator, plus run_all.js)
├── data/  (sample_cases.json, chart_data.json)
└── assets/ (optional cover.webp)
```

## Full report

- Full report (data comparison report): [https://www.supercalculator.top/insights/lams-region-parameter-comparison](https://www.supercalculator.top/insights/lams-region-parameter-comparison)

## Quick run

```bash
# Run all calculators against their sample_cases
node src/run_all.js

# Single calculator (Node, CommonJS)
node -e 'const {calculate}=require("./src/los-angeles-motor-scale-lams--hc-2186.js"); console.log(calculate({"facial_droop":0,"arm_weakness":0,"grip_strength":0}, {"facial_droop":"score","arm_weakness":"score","grip_strength":"score"}));'

# Single calculator (Python)
python -c "import runpy; m=runpy.run_path('src/los-angeles-motor-scale-lams--hc-2186.py'); print(m['calculate']({'facial_droop': 0, 'arm_weakness': 0, 'grip_strength': 0}, {'facial_droop': 'score', 'arm_weakness': 'score', 'grip_strength': 'score'}))"
```

## Citation & DOI

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

## License

MIT © TRANSCEND DATA LLC. See LICENSE.
