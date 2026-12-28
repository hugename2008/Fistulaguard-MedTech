import numpy as np


def compare_with_baseline(baseline, current):
    """
    Compare current signal features with reference features.

    Returns numerical deviations for research demonstration.
    This is not a clinical risk score.
    """

    results = {}

    for feature, reference_values in baseline.items():

        reference = np.asarray(reference_values, dtype=float)

        median = np.median(reference)
        mad = np.median(np.abs(reference - median))

        robust_scale = 1.4826 * mad

        if robust_scale == 0:
            deviation = (
                0.0 if current[feature] == median else None
            )
        else:
            deviation = abs(
                current[feature] - median
            ) / robust_scale

        results[feature] = {
            "baseline_median": float(median),
            "current_value": float(current[feature]),
            "deviation": (
                float(deviation)
                if deviation is not None else None
            )
        }

    return results