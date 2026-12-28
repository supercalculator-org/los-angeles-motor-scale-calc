/* eslint-disable */
// Auto-exported from items_workspaces/HC-3224.json -> implementation.js_code
// Calculator HC-3224 | slug f3-lab-05-055--hc-3224 | https://www.supercalculator.top/calc/f3-lab-05-055--hc-3224
// Standard ref: F3-CLSIC28
// Pure function, zero external dependencies. Returns { outputs, steps, status, triggered_threshold_index }.

function calculate(inputs, units) {
  const inp = inputs || {};
  const u = units || {};

  const pick = (obj, key, def) => {
    const v = obj[key];
    if (v === undefined || v === null || v === '') return def;
    const n = typeof v === 'number' ? v : Number(v);
    return isFinite(n) ? n : def;
  };
  const clamp = (x, lo, hi) => Math.min(Math.max(x, lo), hi);
  const fmt = (x) => {
    if (!isFinite(x)) return 'NaN';
    const n = Math.round(x * 1000) / 1000;
    if (Math.abs(n - Math.round(n)) < 1e-12) return String(Math.round(n));
    return String(n);
  };
  const r4 = (x) => Math.round(x * 10000) / 10000;

  let sodium = clamp(pick(inp, 'sodium', 140), 60, 220);
  let chloride = clamp(pick(inp, 'chloride', 104), 30, 200);
  let bicarbonate = clamp(pick(inp, 'bicarbonate', 24), 1, 60);

  let albumin = pick(inp, 'albumin', 40);
  if (u.albumin === 'g/dL') albumin = albumin * 10;
  albumin = clamp(albumin, 10, 70);

  let phosphate = pick(inp, 'phosphate', 1.1);
  if (u.phosphate === 'mg/dL') phosphate = phosphate * 0.3229;
  phosphate = clamp(phosphate, 0.1, 5);

  let tempC = pick(inp, 'patient_temperature', 37);
  if (u.patient_temperature === '°F' || u.patient_temperature === 'F') {
    tempC = (tempC - 32) * 5 / 9;
  }
  tempC = clamp(tempC, 25, 45);

  let ph = clamp(pick(inp, 'ph', 7.4), 6.5, 8.0);

  let paco2 = pick(inp, 'paco2', 40);
  if (u.paco2 === 'kPa') paco2 = paco2 * 7.5006;
  paco2 = clamp(paco2, 5, 200);

  let pao2 = pick(inp, 'pao2', 90);
  if (u.pao2 === 'kPa') pao2 = pao2 * 7.5006;
  pao2 = clamp(pao2, 10, 700);

  let fio2 = pick(inp, 'fio2', 0.21);
  if (fio2 > 1) fio2 = fio2 / 100;
  fio2 = clamp(fio2, 0.21, 1);

  let lactate = pick(inp, 'lactate', 1.0);
  if (u.lactate === 'mg/dL') lactate = lactate * 0.111;
  lactate = clamp(lactate, 0, 30);

  const steps = [];
  const push = (key, formula, substituted, value, unit) => {
    steps.push({
      step_no: steps.length + 1,
      key: key,
      formula: formula,
      substituted: substituted,
      value: r4(value),
      unit: unit
    });
  };

  push(
    'normalization',
    'Na, Cl, HCO3, Alb, Pi, T, pH, PaCO2, PaO2, FiO2 -> SI',
    'Na=' + fmt(sodium) + ' mmol/L; Cl=' + fmt(chloride) + ' mmol/L; HCO3=' + fmt(bicarbonate) + ' mmol/L; Alb=' + fmt(albumin) + ' g/L; Pi=' + fmt(phosphate) + ' mmol/L; T=' + fmt(tempC) + ' C',
    sodium,
    'mmol/L'
  );

  const agRaw = sodium - (chloride + bicarbonate);
  push(
    'anion_gap_raw',
    'AG = Na - (Cl + HCO3)',
    fmt(sodium) + ' - (' + fmt(chloride) + ' + ' + fmt(bicarbonate) + ')',
    agRaw,
    'mmol/L'
  );

  const albDelta = 2.5 * (40 - albumin) / 10;
  const agAlbumin = agRaw + albDelta;
  push(
    'ag_albumin_corrected',
    'AG_alb = AG + 2.5 * (40 - Alb[g/L]) / 10',
    fmt(agRaw) + ' + 2.5 * (' + fmt(40 - albumin) + ') / 10 = ' + fmt(agRaw) + ' + ' + fmt(albDelta),
    agAlbumin,
    'mmol/L'
  );

  const phosDelta = 0.25 * (1.1 - phosphate);
  const agPhosphate = agAlbumin + phosDelta;
  push(
    'ag_phosphate_corrected',
    'AG_Pi = AG_alb + 0.25 * (1.1 - Pi[mmol/L])',
    fmt(agAlbumin) + ' + 0.25 * (' + fmt(1.1 - phosphate) + ') = ' + fmt(agAlbumin) + ' + ' + fmt(phosDelta),
    agPhosphate,
    'mmol/L'
  );

  const kT = 1 + 0.0147 * (tempC - 37);
  push(
    'temperature_correction_factor',
    'kT = 1 + 0.0147 * (T - 37)',
    '1 + 0.0147 * (' + fmt(tempC) + ' - 37) = ' + fmt(kT),
    kT,
    '1'
  );

  const agCorrected = agPhosphate * kT;
  push(
    'anion_gap_corrected',
    'AG_corr = AG_Pi * kT',
    fmt(agPhosphate) + ' * ' + fmt(kT),
    agCorrected,
    'mmol/L'
  );

  const hco3Deficit = 24 - bicarbonate;
  let deltaRatio = 0;
  let deltaRatioValid = false;
  if (hco3Deficit > 0.5) {
    deltaRatio = (agCorrected - 12) / hco3Deficit;
    deltaRatioValid = true;
  }
  push(
    'delta_ratio',
    'DeltaRatio = (AG_corr - 12) / (24 - HCO3)',
    deltaRatioValid ? ('(' + fmt(agCorrected) + ' - 12) / (24 - ' + fmt(bicarbonate) + ')') : 'n/a (HCO3 >= 23.5)',
    deltaRatio,
    '1'
  );

  const phCorrected = ph - 0.0147 * (tempC - 37);
  push(
    'ph_corrected',
    'pH(T) = pH(37C) - 0.0147 * (T - 37)',
    fmt(ph) + ' - 0.0147 * (' + fmt(tempC) + ' - 37)',
    phCorrected,
    '1'
  );

  const paco2Corrected = paco2 * Math.pow(10, 0.019 * (tempC - 37));
  push(
    'paco2_corrected',
    'PaCO2(T) = PaCO2(37C) * 10^(0.019 * (T - 37))',
    fmt(paco2) + ' * 10^(0.019 * ' + fmt(tempC - 37) + ')',
    paco2Corrected,
    'mmHg'
  );

  const pao2Corrected = pao2 * Math.pow(10, 0.031 * (tempC - 37));
  push(
    'pao2_corrected',
    'PaO2(T) = PaO2(37C) * 10^(0.031 * (T - 37))',
    fmt(pao2) + ' * 10^(0.031 * ' + fmt(tempC - 37) + ')',
    pao2Corrected,
    'mmHg'
  );

  const pfRatio = pao2 / fio2;
  push('pf_ratio', 'P/F = PaO2 / FiO2', fmt(pao2) + ' / ' + fmt(fio2), pfRatio, 'mmHg');

  let status = 'safe';
  let triggered = 0;
  const flags = [];
  const markCrit = (m) => { flags.push(m); status = 'critical'; triggered = 2; };
  const markWarn = (m) => { flags.push(m); if (status !== 'critical') { status = 'warning'; triggered = 1; } };

  if (agCorrected > 20) { markCrit('AG_CORR_GT_20'); }
  else if (agCorrected > 12) { markWarn('AG_CORR_12_20'); }
  else if (agCorrected < 3) { markWarn('AG_CORR_LT_3'); }

  if (pfRatio < 200) { markCrit('PF_LT_200'); }
  else if (pfRatio < 300) { markWarn('PF_200_300'); }

  if (phCorrected < 7.2 || phCorrected > 7.6) { markCrit('PH_EXTREME'); }
  else if (phCorrected < 7.35 || phCorrected > 7.45) { markWarn('PH_ABNORMAL'); }

  if (lactate > 4) { markCrit('LACTATE_GT_4'); }
  else if (lactate > 2) { markWarn('LACTATE_2_4'); }

  if (deltaRatioValid && agCorrected > 12 && (deltaRatio < 0.4 || deltaRatio > 2)) {
    markWarn('DELTA_RATIO_DISCORDANT');
  }

  push(
    'status_decision',
    'severity = max(AG_corr grade, P/F grade, pH grade, lactate grade, delta-ratio grade)',
    'flags=' + (flags.length ? flags.join('|') : 'NONE'),
    triggered,
    'level'
  );

  return {
    outputs: {
      anion_gap_corrected: r4(agCorrected),
      anion_gap_raw: r4(agRaw),
      anion_gap_albumin: r4(agAlbumin),
      anion_gap_phosphate: r4(agPhosphate),
      temperature_correction_factor: r4(kT),
      delta_ratio: r4(deltaRatio),
      ph_corrected: r4(phCorrected),
      paco2_corrected: r4(paco2Corrected),
      pao2_corrected: r4(pao2Corrected),
      pf_ratio: r4(pfRatio)
    },
    steps: steps,
    status: status,
    triggered_threshold_index: triggered
  };
}

module.exports = { calculate };
