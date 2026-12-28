# Auto-exported from items_workspaces/HC-3224.json -> implementation.python_code
# Calculator HC-3224 | slug f3-lab-05-055--hc-3224 | https://www.supercalculator.top/calc/f3-lab-05-055--hc-3224
# Standard ref: F3-CLSIC28
# Pure function, zero external dependencies. Returns { outputs, steps, status, triggered_threshold_index }.

import math


def calculate(inputs: dict, units: dict) -> dict:
    inp = inputs if isinstance(inputs, dict) else {}
    u = units if isinstance(units, dict) else {}

    def pick(key, default):
        v = inp.get(key, default)
        if v is None or v == '':
            return default
        try:
            n = float(v)
        except (TypeError, ValueError):
            return default
        if math.isnan(n) or math.isinf(n):
            return default
        return n

    def unit_of(key, default=''):
        v = u.get(key, default)
        return v if isinstance(v, str) else default

    def clamp(x, lo, hi):
        return min(max(x, lo), hi)

    def fmt(x):
        try:
            n = round(float(x), 3)
        except (TypeError, ValueError):
            return 'NaN'
        if math.isnan(n) or math.isinf(n):
            return 'NaN'
        if abs(n - round(n)) < 1e-12:
            return str(int(round(n)))
        return str(n)

    def r4(x):
        return round(x, 4)

    sodium = clamp(pick('sodium', 140.0), 60.0, 220.0)
    chloride = clamp(pick('chloride', 104.0), 30.0, 200.0)
    bicarbonate = clamp(pick('bicarbonate', 24.0), 1.0, 60.0)

    albumin = pick('albumin', 40.0)
    if unit_of('albumin', 'g/L') == 'g/dL':
        albumin = albumin * 10.0
    albumin = clamp(albumin, 10.0, 70.0)

    phosphate = pick('phosphate', 1.1)
    if unit_of('phosphate', 'mmol/L') == 'mg/dL':
        phosphate = phosphate * 0.3229
    phosphate = clamp(phosphate, 0.1, 5.0)

    temp_c = pick('patient_temperature', 37.0)
    if unit_of('patient_temperature', '°C') in ('°F', 'F'):
        temp_c = (temp_c - 32.0) * 5.0 / 9.0
    temp_c = clamp(temp_c, 25.0, 45.0)

    ph = clamp(pick('ph', 7.4), 6.5, 8.0)

    paco2 = pick('paco2', 40.0)
    if unit_of('paco2', 'mmHg') == 'kPa':
        paco2 = paco2 * 7.5006
    paco2 = clamp(paco2, 5.0, 200.0)

    pao2 = pick('pao2', 90.0)
    if unit_of('pao2', 'mmHg') == 'kPa':
        pao2 = pao2 * 7.5006
    pao2 = clamp(pao2, 10.0, 700.0)

    fio2 = pick('fio2', 0.21)
    if fio2 > 1.0:
        fio2 = fio2 / 100.0
    fio2 = clamp(fio2, 0.21, 1.0)

    lactate = pick('lactate', 1.0)
    if unit_of('lactate', 'mmol/L') == 'mg/dL':
        lactate = lactate * 0.111
    lactate = clamp(lactate, 0.0, 30.0)

    steps = []

    def push(key, formula, substituted, value, unit):
        steps.append({
            'step_no': len(steps) + 1,
            'key': key,
            'formula': formula,
            'substituted': substituted,
            'value': r4(value),
            'unit': unit
        })

    push(
        'normalization',
        'Na, Cl, HCO3, Alb, Pi, T, pH, PaCO2, PaO2, FiO2 -> SI',
        'Na=' + fmt(sodium) + ' mmol/L; Cl=' + fmt(chloride) + ' mmol/L; HCO3=' + fmt(bicarbonate) + ' mmol/L; Alb=' + fmt(albumin) + ' g/L; Pi=' + fmt(phosphate) + ' mmol/L; T=' + fmt(temp_c) + ' C',
        sodium,
        'mmol/L'
    )

    ag_raw = sodium - (chloride + bicarbonate)
    push(
        'anion_gap_raw',
        'AG = Na - (Cl + HCO3)',
        fmt(sodium) + ' - (' + fmt(chloride) + ' + ' + fmt(bicarbonate) + ')',
        ag_raw,
        'mmol/L'
    )

    alb_delta = 2.5 * (40 - albumin) / 10
    ag_albumin = ag_raw + alb_delta
    push(
        'ag_albumin_corrected',
        'AG_alb = AG + 2.5 * (40 - Alb[g/L]) / 10',
        fmt(ag_raw) + ' + 2.5 * (' + fmt(40 - albumin) + ') / 10 = ' + fmt(ag_raw) + ' + ' + fmt(alb_delta),
        ag_albumin,
        'mmol/L'
    )

    phos_delta = 0.25 * (1.1 - phosphate)
    ag_phosphate = ag_albumin + phos_delta
    push(
        'ag_phosphate_corrected',
        'AG_Pi = AG_alb + 0.25 * (1.1 - Pi[mmol/L])',
        fmt(ag_albumin) + ' + 0.25 * (' + fmt(1.1 - phosphate) + ') = ' + fmt(ag_albumin) + ' + ' + fmt(phos_delta),
        ag_phosphate,
        'mmol/L'
    )

    k_t = 1 + 0.0147 * (temp_c - 37)
    push(
        'temperature_correction_factor',
        'kT = 1 + 0.0147 * (T - 37)',
        '1 + 0.0147 * (' + fmt(temp_c) + ' - 37) = ' + fmt(k_t),
        k_t,
        '1'
    )

    ag_corrected = ag_phosphate * k_t
    push(
        'anion_gap_corrected',
        'AG_corr = AG_Pi * kT',
        fmt(ag_phosphate) + ' * ' + fmt(k_t),
        ag_corrected,
        'mmol/L'
    )

    hco3_deficit = 24 - bicarbonate
    delta_ratio = 0.0
    delta_ratio_valid = False
    if hco3_deficit > 0.5:
        delta_ratio = (ag_corrected - 12) / hco3_deficit
        delta_ratio_valid = True
    push(
        'delta_ratio',
        'DeltaRatio = (AG_corr - 12) / (24 - HCO3)',
        ('(' + fmt(ag_corrected) + ' - 12) / (24 - ' + fmt(bicarbonate) + ')') if delta_ratio_valid else 'n/a (HCO3 >= 23.5)',
        delta_ratio,
        '1'
    )

    ph_corrected = ph - 0.0147 * (temp_c - 37)
    push(
        'ph_corrected',
        'pH(T) = pH(37C) - 0.0147 * (T - 37)',
        fmt(ph) + ' - 0.0147 * (' + fmt(temp_c) + ' - 37)',
        ph_corrected,
        '1'
    )

    paco2_corrected = paco2 * math.pow(10, 0.019 * (temp_c - 37))
    push(
        'paco2_corrected',
        'PaCO2(T) = PaCO2(37C) * 10^(0.019 * (T - 37))',
        fmt(paco2) + ' * 10^(0.019 * ' + fmt(temp_c - 37) + ')',
        paco2_corrected,
        'mmHg'
    )

    pao2_corrected = pao2 * math.pow(10, 0.031 * (temp_c - 37))
    push(
        'pao2_corrected',
        'PaO2(T) = PaO2(37C) * 10^(0.031 * (T - 37))',
        fmt(pao2) + ' * 10^(0.031 * ' + fmt(temp_c - 37) + ')',
        pao2_corrected,
        'mmHg'
    )

    pf_ratio = pao2 / fio2
    push('pf_ratio', 'P/F = PaO2 / FiO2', fmt(pao2) + ' / ' + fmt(fio2), pf_ratio, 'mmHg')

    status = 'safe'
    triggered = 0
    flags = []

    def mark_crit(m):
        nonlocal status, triggered
        flags.append(m)
        status = 'critical'
        triggered = 2

    def mark_warn(m):
        nonlocal status, triggered
        flags.append(m)
        if status != 'critical':
            status = 'warning'
            triggered = 1

    if ag_corrected > 20:
        mark_crit('AG_CORR_GT_20')
    elif ag_corrected > 12:
        mark_warn('AG_CORR_12_20')
    elif ag_corrected < 3:
        mark_warn('AG_CORR_LT_3')

    if pf_ratio < 200:
        mark_crit('PF_LT_200')
    elif pf_ratio < 300:
        mark_warn('PF_200_300')

    if ph_corrected < 7.2 or ph_corrected > 7.6:
        mark_crit('PH_EXTREME')
    elif ph_corrected < 7.35 or ph_corrected > 7.45:
        mark_warn('PH_ABNORMAL')

    if lactate > 4:
        mark_crit('LACTATE_GT_4')
    elif lactate > 2:
        mark_warn('LACTATE_2_4')

    if delta_ratio_valid and ag_corrected > 12 and (delta_ratio < 0.4 or delta_ratio > 2):
        mark_warn('DELTA_RATIO_DISCORDANT')

    push(
        'status_decision',
        'severity = max(AG_corr grade, P/F grade, pH grade, lactate grade, delta-ratio grade)',
        'flags=' + ('|'.join(flags) if flags else 'NONE'),
        triggered,
        'level'
    )

    return {
        'outputs': {
            'anion_gap_corrected': r4(ag_corrected),
            'anion_gap_raw': r4(ag_raw),
            'anion_gap_albumin': r4(ag_albumin),
            'anion_gap_phosphate': r4(ag_phosphate),
            'temperature_correction_factor': r4(k_t),
            'delta_ratio': r4(delta_ratio),
            'ph_corrected': r4(ph_corrected),
            'paco2_corrected': r4(paco2_corrected),
            'pao2_corrected': r4(pao2_corrected),
            'pf_ratio': r4(pf_ratio)
        },
        'steps': steps,
        'status': status,
        'triggered_threshold_index': triggered
    }

if __name__ == '__main__':
    import json
    print(json.dumps(calculate({'sodium': 140, 'chloride': 104, 'bicarbonate': 24, 'albumin': 40, 'phosphate': 1.1, 'patient_temperature': 37, 'ph': 7.4, 'paco2': 40, 'pao2': 90, 'fio2': 0.21, 'lactate': 1}, {'sodium': 'mmol/L', 'chloride': 'mmol/L', 'bicarbonate': 'mmol/L', 'albumin': 'g/L', 'phosphate': 'mmol/L', 'patient_temperature': '°C', 'ph': '1', 'paco2': 'mmHg', 'pao2': 'mmHg', 'fio2': '1', 'lactate': 'mmol/L'}), ensure_ascii=False, indent=2))
