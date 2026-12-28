/* eslint-disable */
// Auto-exported from items_workspaces/HC-2186.json -> implementation.js_code
// Calculator HC-2186 | slug los-angeles-motor-scale-lams--hc-2186 | https://www.supercalculator.top/calc/los-angeles-motor-scale-lams--hc-2186
// Standard ref: REF-HC-04
// Pure function, zero external dependencies. Returns { outputs, steps, status, triggered_threshold_index }.

function calculate(inputs, units) {
  const src = inputs || {};
  const u = units || {};
  const steps = [];

  const toNum = (v, d) => {
    if (v === undefined || v === null || v === '') return d;
    const n = Number(v);
    return Number.isFinite(n) ? n : d;
  };
  const clamp = (v, lo, hi) => Math.min(hi, Math.max(lo, v));
  const fmt = (v) => (Number.isInteger(v) ? String(v) : String(v));

  const rawF = toNum(src.facial_droop, 0);
  const rawA = toNum(src.arm_weakness, 0);
  const rawG = toNum(src.grip_strength, 0);

  const facial = clamp(Math.round(rawF), 0, 1);
  const arm = clamp(Math.round(rawA), 0, 2);
  const grip = clamp(Math.round(rawG), 0, 2);

  steps.push({
    step_no: 1,
    key: 'facial_droop',
    formula: 'F = clamp(round(facial_droop), 0, 1)',
    substituted: 'F = clamp(round(' + fmt(rawF) + '), 0, 1)',
    value: facial,
    unit: 'score'
  });
  steps.push({
    step_no: 2,
    key: 'arm_weakness',
    formula: 'A = clamp(round(arm_weakness), 0, 2)',
    substituted: 'A = clamp(round(' + fmt(rawA) + '), 0, 2)',
    value: arm,
    unit: 'score'
  });
  steps.push({
    step_no: 3,
    key: 'grip_strength',
    formula: 'G = clamp(round(grip_strength), 0, 2)',
    substituted: 'G = clamp(round(' + fmt(rawG) + '), 0, 2)',
    value: grip,
    unit: 'score'
  });

  const total = facial + arm + grip;
  steps.push({
    step_no: 4,
    key: 'lams_total',
    formula: 'LAMS = F + A + G',
    substituted: 'LAMS = ' + facial + ' + ' + arm + ' + ' + grip + ' = ' + total,
    value: total,
    unit: 'score'
  });

  const lvoFlag = total >= 4 ? 1 : 0;
  steps.push({
    step_no: 5,
    key: 'lvo_flag',
    formula: 'LVO_flag = 1 if LAMS >= 4 else 0',
    substituted: 'LVO_flag = ' + lvoFlag + ' (LAMS = ' + total + ')',
    value: lvoFlag,
    unit: 'flag'
  });

  let status = 'safe';
  let idx = 0;
  if (total >= 4) {
    status = 'critical';
    idx = 2;
  } else if (total === 3) {
    status = 'warning';
    idx = 1;
  }

  return {
    outputs: {
      lams_total: total,
      facial_score: facial,
      arm_score: arm,
      grip_score: grip,
      lvo_flag: lvoFlag
    },
    steps: steps,
    status: status,
    triggered_threshold_index: idx
  };
}

module.exports = { calculate };
