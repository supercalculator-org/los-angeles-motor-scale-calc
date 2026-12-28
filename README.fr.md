[English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md) | **Français** | [Español](README.es.md)

# 0 vs 1 : la même échelle LAMS, 4 jeux de paramètres régionaux, un écart de 2×

[![Domain](https://img.shields.io/badge/domain-Health-%26-Clinical-2563EB)](https://www.supercalculator.top) [![Sub-category](https://img.shields.io/badge/sub-HC-04-0F172A)](https://www.supercalculator.top) [![Zenodo](https://img.shields.io/badge/Zenodo-DOI_10%2E5281%2Fzenodo%2E25479952-blue)](https://doi.org/10.5281/zenodo.25479952) [![Kaggle](https://img.shields.io/badge/Kaggle-DOI_10%2E34740%2Fkaggle%2Fdsv%2F24674451-20BEFF)](https://doi.org/10.34740/kaggle/dsv/24674451) [![HuggingFace](https://img.shields.io/badge/HuggingFace-DOI_10%2E57967%2Fhf%2F12633-FFD21E)](https://doi.org/10.57967/hf/12633)

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

> Citez ou téléchargez ce dépôt via les trois DOI enregistrés ci-dessus.

**Le Los Angeles Motor Scale (LAMS) des soins intensifs respiratoires, testé sur 4 jeux de paramètres régionaux : un simple passage de 0 à 1 sur la ptose faciale double le total.**

| Champ | Valeur |
| --- | --- |
| Type de contenu | `data_trend_report` (trend) |
| Domaine | Health & Clinical / 医学临床 (`HC`) |
| Sous-catégorie | Respiratory & Critical Care / 呼吸与重症 ICU (`HC-04`) |
| Calculateurs associés | 2 |
| ID de l’article | `TRD-02471` |
| Licence | MIT © TRANSCEND DATA LLC |

## Points clés

> Même échelle LAMS, un seul paramètre de ptose faciale passant de 0 à 1, et le total saute de 0 à 1 — soit une hausse relative de 100 % sur une plage de 0 à 5.

### Questions traitées dans le rapport complet

- **Pourquoi les 4 jeux de paramètres ne donnent-ils que des totaux de 0 et 1 ?**
- **Que signifient 0 et 1 sur le plan clinique ?**
- **Ces chiffres peuvent-ils représenter de vraies différences régionales de prévalence ?**
- **Comment reproduire ces résultats ?**

## Matrice des formules et paramètres

### Entrées

| Calculateur | Clé d’entrée | Type | Valeur par défaut | Unité | Unités autorisées |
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

### Sorties

| Calculateur | Clé de sortie | Unité | Précision | Sortie principale |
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

### Formules principales (extraites des étapes src/)

| Calculateur | Formule |
| --- | --- |
| `los-angeles-motor-scale-lams--hc-2186` | — |
| `f3-lab-05-055--hc-3224` | `Na, Cl, HCO3, Alb, Pi, T, pH, PaCO2, PaO2, FiO2 -> SI` |
| `f3-lab-05-055--hc-3224` | `AG = Na - (Cl + HCO3)` |
| `f3-lab-05-055--hc-3224` | `AG_alb = AG + 2.5 * (40 - Alb[g/L]) / 10` |
| `f3-lab-05-055--hc-3224` | `AG_Pi = AG_alb + 0.25 * (1.1 - Pi[mmol/L])` |

## Calculateurs associés

Chaque calculateur ci-dessous est une implémentation réelle sans dépendance externe dans `src/`.

- **[Calculateur Los Angeles Motor Scale (LAMS)](https://www.supercalculator.top/fr/calc/los-angeles-motor-scale-lams--hc-2186)** — `HC-2186` / `los-angeles-motor-scale-lams--hc-2186`
  - Entrées: facial_droop (score), arm_weakness (score), grip_strength (score)
  - Sorties: lams_total (score), facial_score (score), arm_score (score), grip_score (score), lvo_flag (flag)
  - Référence normative: `REF-HC-04` · Source: `src/los-angeles-motor-scale-lams--hc-2186.js`, `src/los-angeles-motor-scale-lams--hc-2186.py`
- **[Interprétation des gaz du sang et de l'équilibre acido-basique : trou anionique (AG) et correction thermique](https://www.supercalculator.top/fr/calc/f3-lab-05-055--hc-3224)** — `HC-3224` / `f3-lab-05-055--hc-3224`
  - Entrées: sodium (mmol/L), chloride (mmol/L), bicarbonate (mmol/L), albumin (g/L), phosphate (mmol/L), patient_temperature (°C), ph (1), paco2 (mmHg), pao2 (mmHg), fio2 (1), lactate (mmol/L)
  - Sorties: anion_gap_corrected (mmol/L), anion_gap_raw (mmol/L), anion_gap_albumin (mmol/L), anion_gap_phosphate (mmol/L), temperature_correction_factor (1), delta_ratio (1), ph_corrected (1), paco2_corrected (mmHg), pao2_corrected (mmHg), pf_ratio (mmHg)
  - Référence normative: `F3-CLSIC28` · Source: `src/f3-lab-05-055--hc-3224.js`, `src/f3-lab-05-055--hc-3224.py`

## Structure du dépôt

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

## Rapport complet

- Rapport complet (rapport de comparaison de données): [https://www.supercalculator.top/fr/insights/lams-region-parameter-comparison](https://www.supercalculator.top/fr/insights/lams-region-parameter-comparison)

## Démarrage rapide

```bash
# Exécuter tous les calculateurs avec leurs sample_cases
node src/run_all.js

# Un calculateur (Node, CommonJS)
node -e 'const {calculate}=require("./src/los-angeles-motor-scale-lams--hc-2186.js"); console.log(calculate({"facial_droop":0,"arm_weakness":0,"grip_strength":0}, {"facial_droop":"score","arm_weakness":"score","grip_strength":"score"}));'

# Un calculateur (Python)
python -c "import runpy; m=runpy.run_path('src/los-angeles-motor-scale-lams--hc-2186.py'); print(m['calculate']({'facial_droop': 0, 'arm_weakness': 0, 'grip_strength': 0}, {'facial_droop': 'score', 'arm_weakness': 'score', 'grip_strength': 'score'}))"
```

## Citation et DOI

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

## Licence

MIT © TRANSCEND DATA LLC. Voir LICENSE.
