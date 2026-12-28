[English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | **日本語** | [Français](README.fr.md) | [Español](README.es.md)

# 0 点 vs 1 点：同じ LAMS スケール、4 地域パラメータで 2 倍の差

[![Domain](https://img.shields.io/badge/domain-Health-%26-Clinical-2563EB)](https://www.supercalculator.top) [![Sub-category](https://img.shields.io/badge/sub-HC-04-0F172A)](https://www.supercalculator.top) [![Zenodo](https://img.shields.io/badge/Zenodo-DOI_10%2E5281%2Fzenodo%2E25479952-blue)](https://doi.org/10.5281/zenodo.25479952) [![Kaggle](https://img.shields.io/badge/Kaggle-DOI_10%2E34740%2Fkaggle%2Fdsv%2F24674451-20BEFF)](https://doi.org/10.34740/kaggle/dsv/24674451) [![HuggingFace](https://img.shields.io/badge/HuggingFace-DOI_10%2E57967%2Fhf%2F12633-FFD21E)](https://doi.org/10.57967/hf/12633)

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

> 上記の 3 つの登録済み DOI から本リポジトリの引用・ダウンロードができます。

**呼吸・重症 ICU の Los Angeles Motor Scale (LAMS) を 4 組の地域パラメータで実測。顔面下垂が 0 から 1 に変わるだけで、合計スコアが 2 倍に。**

| 項目 | 値 |
| --- | --- |
| コンテンツ種別 | `data_trend_report` (trend) |
| 分野 | Health & Clinical / 医学临床 (`HC`) |
| サブカテゴリ | Respiratory & Critical Care / 呼吸与重症 ICU (`HC-04`) |
| 関連計算ツール | 2 |
| 記事 ID | `TRD-02471` |
| ライセンス | MIT © TRANSCEND DATA LLC |

## 主な結論

> 同じ LAMS スケールでも、顔面下垂パラメータが 0 から 1 に変わるだけで合計は 0 から 1 へ。0〜5 点のレンジで 100% の相対増加です。

### 本レポートで回答するよくある質問

- **なぜ 4 組のパラメータで合計が 0 と 1 の 2 値しか出ないのですか？**
- **0 点と 1 点は臨床的に何を意味しますか？**
- **このデータは地域間の真の有病率差を表せますか？**
- **この結果を再現するには？**

## 数式・パラメータ対応表

### 入力パラメータ

| 計算ツール | 入力キー | 型 | 既定値 | 単位 | 許容単位 |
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

### 出力結果

| 計算ツール | 出力キー | 単位 | 精度 | 主出力 |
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

### 主要数式（src/ の steps から抽出）

| 計算ツール | 数式 |
| --- | --- |
| `los-angeles-motor-scale-lams--hc-2186` | — |
| `f3-lab-05-055--hc-3224` | `Na, Cl, HCO3, Alb, Pi, T, pH, PaCO2, PaO2, FiO2 -> SI` |
| `f3-lab-05-055--hc-3224` | `AG = Na - (Cl + HCO3)` |
| `f3-lab-05-055--hc-3224` | `AG_alb = AG + 2.5 * (40 - Alb[g/L]) / 10` |
| `f3-lab-05-055--hc-3224` | `AG_Pi = AG_alb + 0.25 * (1.1 - Pi[mmol/L])` |

## 関連計算ツール一覧

以下の計算ツールは `src/` に外部依存なしの実装として収録されています。

- **[LAMS ロサンゼルス運動スケール（Los Angeles Motor Scale）計算機](https://www.supercalculator.top/ja/calc/los-angeles-motor-scale-lams--hc-2186)** — `HC-2186` / `los-angeles-motor-scale-lams--hc-2186`
  - 入力パラメータ: facial_droop (score), arm_weakness (score), grip_strength (score)
  - 出力結果: lams_total (score), facial_score (score), arm_score (score), grip_score (score), lvo_flag (flag)
  - 準拠規格: `REF-HC-04` · ソース: `src/los-angeles-motor-scale-lams--hc-2186.js`, `src/los-angeles-motor-scale-lams--hc-2186.py`
- **[血液ガス分析と酸塩基平衡判読：アニオンギャップ（AG）・体温補正係数](https://www.supercalculator.top/ja/calc/f3-lab-05-055--hc-3224)** — `HC-3224` / `f3-lab-05-055--hc-3224`
  - 入力パラメータ: sodium (mmol/L), chloride (mmol/L), bicarbonate (mmol/L), albumin (g/L), phosphate (mmol/L), patient_temperature (°C), ph (1), paco2 (mmHg), pao2 (mmHg), fio2 (1), lactate (mmol/L)
  - 出力結果: anion_gap_corrected (mmol/L), anion_gap_raw (mmol/L), anion_gap_albumin (mmol/L), anion_gap_phosphate (mmol/L), temperature_correction_factor (1), delta_ratio (1), ph_corrected (1), paco2_corrected (mmHg), pao2_corrected (mmHg), pf_ratio (mmHg)
  - 準拠規格: `F3-CLSIC28` · ソース: `src/f3-lab-05-055--hc-3224.js`, `src/f3-lab-05-055--hc-3224.py`

## リポジトリ構成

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

## 完全レポート

- 完全レポート (データ比較レポート): [https://www.supercalculator.top/ja/insights/lams-region-parameter-comparison](https://www.supercalculator.top/ja/insights/lams-region-parameter-comparison)

## クイック実行

```bash
# sample_cases で全計算ツールを連続実行
node src/run_all.js

# 単一計算ツール（Node、CommonJS）
node -e 'const {calculate}=require("./src/los-angeles-motor-scale-lams--hc-2186.js"); console.log(calculate({"facial_droop":0,"arm_weakness":0,"grip_strength":0}, {"facial_droop":"score","arm_weakness":"score","grip_strength":"score"}));'

# 単一計算ツール（Python）
python -c "import runpy; m=runpy.run_path('src/los-angeles-motor-scale-lams--hc-2186.py'); print(m['calculate']({'facial_droop': 0, 'arm_weakness': 0, 'grip_strength': 0}, {'facial_droop': 'score', 'arm_weakness': 'score', 'grip_strength': 'score'}))"
```

## 引用と DOI

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

## ライセンス

MIT © TRANSCEND DATA LLC. LICENSE を参照。
