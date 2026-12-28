from scipy.signal import butter, sosfiltfilt


def bandpass_filter(signal, sampling_rate, low=5, high=100):
    """Apply a Butterworth bandpass filter."""
    nyquist = sampling_rate / 2

    if not 0 < low < high < nyquist:
        raise ValueError("Invalid filter frequency limits.")

    sos = butter(
        4,
        [low / nyquist, high / nyquist],
        btype="bandpass",
        output="sos"
    )

    return sosfiltfilt(sos, signal)