# Auto-exported from items_workspaces/HC-2186.json -> implementation.python_code
# Calculator HC-2186 | slug los-angeles-motor-scale-lams--hc-2186 | https://www.supercalculator.top/calc/los-angeles-motor-scale-lams--hc-2186
# Standard ref: REF-HC-04
# Pure function, zero external dependencies. Returns { outputs, steps, status, triggered_threshold_index }.

import math


def calculate(inputs: dict, units: dict) -> dict:
    src = inputs or {}
    u = units or {}
    steps = []

    def to_num(v, d):
        if v is None or v == '':
            return d
        try:
            n = float(v)
        except (TypeError, ValueError):
            return d
        if math.isnan(n) or math.isinf(n):
            return d
        return n

    def clamp(v, lo, hi):
        return min(hi, max(lo, v))

    def fmt(v):
        fv = float(v)
        if fv.is_integer():
            return str(int(fv))
        return str(fv)

    raw_f = to_num(src.get('facial_droop', 0), 0)
    raw_a = to_num(src.get('arm_weakness', 0), 0)
    raw_g = to_num(src.get('grip_strength', 0), 0)

    facial = int(clamp(round(raw_f), 0, 1))
    arm = int(clamp(round(raw_a), 0, 2))
    grip = int(clamp(round(raw_g), 0, 2))

    steps.append({
        'step_no': 1,
        'key': 'facial_droop',
        'formula': 'F = clamp(round(facial_droop), 0, 1)',
        'substituted': 'F = clamp(round(' + fmt(raw_f) + '), 0, 1)',
        'value': facial,
        'unit': 'score'
    })
    steps.append({
        'step_no': 2,
        'key': 'arm_weakness',
        'formula': 'A = clamp(round(arm_weakness), 0, 2)',
        'substituted': 'A = clamp(round(' + fmt(raw_a) + '), 0, 2)',
        'value': arm,
        'unit': 'score'
    })
    steps.append({
        'step_no': 3,
        'key': 'grip_strength',
        'formula': 'G = clamp(round(grip_strength), 0, 2)',
        'substituted': 'G = clamp(round(' + fmt(raw_g) + '), 0, 2)',
        'value': grip,
        'unit': 'score'
    })

    total = facial + arm + grip
    steps.append({
        'step_no': 4,
        'key': 'lams_total',
        'formula': 'LAMS = F + A + G',
        'substituted': 'LAMS = ' + str(facial) + ' + ' + str(arm) + ' + ' + str(grip) + ' = ' + str(total),
        'value': total,
        'unit': 'score'
    })

    lvo_flag = 1 if total >= 4 else 0
    steps.append({
        'step_no': 5,
        'key': 'lvo_flag',
        'formula': 'LVO_flag = 1 if LAMS >= 4 else 0',
        'substituted': 'LVO_flag = ' + str(lvo_flag) + ' (LAMS = ' + str(total) + ')',
        'value': lvo_flag,
        'unit': 'flag'
    })

    status = 'safe'
    idx = 0
    if total >= 4:
        status = 'critical'
        idx = 2
    elif total == 3:
        status = 'warning'
        idx = 1

    return {
        'outputs': {
            'lams_total': total,
            'facial_score': facial,
            'arm_score': arm,
            'grip_score': grip,
            'lvo_flag': lvo_flag
        },
        'steps': steps,
        'status': status,
        'triggered_threshold_index': idx
    }


if __name__ == '__main__':
    import json
    print(json.dumps(calculate({'facial_droop': 0, 'arm_weakness': 0, 'grip_strength': 0}, {'facial_droop': 'score', 'arm_weakness': 'score', 'grip_strength': 'score'}), ensure_ascii=False, indent=2))
