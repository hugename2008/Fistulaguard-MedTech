import numpy as np


def generate_signal(duration=5, sampling_rate=500, noise=0.15):
    """Generate a synthetic demonstration signal."""
    t = np.linspace(
        0, duration,
        int(duration * sampling_rate),
        endpoint=False
    )

    signal = (
        0.7 * np.sin(2 * np.pi * 30 * t)
        + 0.3 * np.sin(2 * np.pi * 60 * t)
    )

    signal += noise * np.random.randn(len(t))

    return t, signal