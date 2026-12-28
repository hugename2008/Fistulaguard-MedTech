import numpy as np


def extract_features(signal, sampling_rate):
    """Extract basic signal characteristics."""

    rms = np.sqrt(np.mean(signal ** 2))

    frequencies = np.fft.rfftfreq(
        len(signal),
        d=1 / sampling_rate
    )

    spectrum = np.abs(np.fft.rfft(signal))

    dominant_frequency = frequencies[np.argmax(spectrum)]

    total = np.sum(spectrum)

    spectral_centroid = (
        np.sum(frequencies * spectrum) / total
        if total > 0 else 0
    )

    return {
        "RMS": float(rms),
        "Dominant Frequency (Hz)": float(dominant_frequency),
        "Spectral Centroid (Hz)": float(spectral_centroid)
    }