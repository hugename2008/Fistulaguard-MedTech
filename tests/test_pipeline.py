from signal_processing.synthetic import generate_signal
from signal_processing.filtering import bandpass_filter
from signal_processing.features import extract_features


def test_signal_pipeline():

    sampling_rate = 500

    time, signal = generate_signal(
        duration=5,
        sampling_rate=sampling_rate
    )

    filtered = bandpass_filter(
        signal,
        sampling_rate
    )

    features = extract_features(
        filtered,
        sampling_rate
    )

    assert len(time) == len(signal)
    assert len(filtered) == len(signal)
    assert features["RMS"] >= 0
    assert features["Dominant Frequency (Hz)"] >= 0