import sys
from pathlib import Path

import numpy as np
import streamlit as st
import matplotlib.pyplot as plt

# Add project root to Python import path
PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from signal_processing.synthetic import generate_signal
from signal_processing.filtering import bandpass_filter
from signal_processing.features import extract_features
from monitoring.baseline import compare_with_baseline
from hardware.fixed_point import (
    quantize_signal,
    dequantize_signal,
    fixed_point_rms
)


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="FistulaGuard",
    page_icon="📊",
    layout="wide"
)

st.title("FistulaGuard")
st.subheader(
    "Experimental AV fistula signal-monitoring prototype"
)

st.warning(
    "Educational demonstration using synthetic signals only. "
    "Not a medical device and not suitable for diagnosis "
    "or treatment decisions."
)


# --------------------------------------------------
# SIDEBAR CONFIGURATION
# --------------------------------------------------

st.sidebar.header("Signal Configuration")

duration = st.sidebar.slider(
    "Signal duration (seconds)",
    min_value=2,
    max_value=10,
    value=5
)

noise = st.sidebar.slider(
    "Demonstration noise level",
    min_value=0.0,
    max_value=0.5,
    value=0.15
)

sampling_rate = 500


# --------------------------------------------------
# SIGNAL GENERATION AND PROCESSING
# --------------------------------------------------

if st.button("Generate demonstration signal"):

    time, raw_signal = generate_signal(
        duration=duration,
        sampling_rate=sampling_rate,
        noise=noise
    )

    filtered_signal = bandpass_filter(
        raw_signal,
        sampling_rate
    )

    features = extract_features(
        filtered_signal,
        sampling_rate
    )


    # --------------------------------------------------
    # SIGNAL VISUALIZATION
    # --------------------------------------------------

    st.subheader("Signal waveform")

    fig, ax = plt.subplots(figsize=(12, 4))

    ax.plot(
        time,
        raw_signal,
        label="Raw signal",
        alpha=0.5
    )

    ax.plot(
        time,
        filtered_signal,
        label="Filtered signal"
    )

    ax.set_xlabel("Time (seconds)")
    ax.set_ylabel("Amplitude")
    ax.set_title("Synthetic Signal Analysis")
    ax.legend()
    ax.grid(True)

    st.pyplot(fig)
    plt.close(fig)


    # --------------------------------------------------
    # FEATURE EXTRACTION
    # --------------------------------------------------

    st.subheader("Extracted Signal Features")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "RMS",
        f"{features['RMS']:.4f}"
    )

    col2.metric(
        "Dominant Frequency",
        f"{features['Dominant Frequency (Hz)']:.2f} Hz"
    )

    col3.metric(
        "Spectral Centroid",
        f"{features['Spectral Centroid (Hz)']:.2f} Hz"
    )

    st.subheader("Feature Details")
    st.json(features)


    # --------------------------------------------------
    # VLSI-INSPIRED FIXED-POINT PROCESSING
    # --------------------------------------------------

    st.divider()
    st.subheader("VLSI-Inspired Fixed-Point Processing")

    st.write(
        "The filtered synthetic signal is converted into "
        "a signed 16-bit fixed-point representation "
        "(Q4.12), then reconstructed for comparison."
    )

    quantized_signal = quantize_signal(
        filtered_signal,
        total_bits=16,
        fractional_bits=12
    )

    reconstructed_signal = dequantize_signal(
        quantized_signal,
        fractional_bits=12
    )

    floating_rms = float(
        np.sqrt(np.mean(filtered_signal ** 2))
    )

    hardware_rms = fixed_point_rms(
        quantized_signal,
        fractional_bits=12
    )

    quantization_error = float(
        np.max(
            np.abs(filtered_signal - reconstructed_signal)
        )
    )

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Floating-Point RMS",
        f"{floating_rms:.6f}"
    )

    col2.metric(
        "Fixed-Point RMS",
        f"{hardware_rms:.6f}"
    )

    col3.metric(
        "Maximum Quantization Error",
        f"{quantization_error:.8f}"
    )

    st.caption(
        "Q4.12 uses 16 total bits, including one sign bit, "
        "with 12 fractional bits."
    )

    fig, ax = plt.subplots(figsize=(12, 3))

    ax.plot(
        time,
        filtered_signal,
        label="Original filtered signal",
        alpha=0.7
    )

    ax.plot(
        time,
        reconstructed_signal,
        label="Reconstructed fixed-point signal",
        linestyle="--"
    )

    ax.set_xlabel("Time (seconds)")
    ax.set_ylabel("Amplitude")
    ax.set_title("Fixed-Point Quantization Comparison")
    ax.legend()
    ax.grid(True)

    st.pyplot(fig)
    plt.close(fig)

    with st.expander("View fixed-point sample values"):
        st.write("First 20 quantized integer samples:")
        st.code(
            str(quantized_signal[:20].tolist())
        )

    st.info(
        "This is a software simulation of fixed-point representation. "
        "The RMS calculation still uses floating-point operations "
        "for averaging and square root; it is not a complete "
        "integer-only hardware implementation."
    )


    # --------------------------------------------------
    # PERSONALIZED BASELINE COMPARISON
    # --------------------------------------------------

    st.divider()
    st.subheader("Personalized Baseline Comparison")

    st.write(
        "Comparing the current synthetic signal against "
        "25 synthetic reference signals."
    )

    baseline_features = {
        "RMS": [],
        "Dominant Frequency (Hz)": [],
        "Spectral Centroid (Hz)": []
    }

    for _ in range(25):

        _, reference_signal = generate_signal(
            duration=duration,
            sampling_rate=sampling_rate,
            noise=noise
        )

        reference_filtered = bandpass_filter(
            reference_signal,
            sampling_rate
        )

        reference_result = extract_features(
            reference_filtered,
            sampling_rate
        )

        for feature in baseline_features:
            baseline_features[feature].append(
                reference_result[feature]
            )

    comparison = compare_with_baseline(
        baseline_features,
        features
    )

    rows = []

    for feature, result in comparison.items():

        deviation = result["deviation"]

        rows.append({
            "Feature": feature,
            "Reference Median": round(
                result["baseline_median"], 4
            ),
            "Current Value": round(
                result["current_value"], 4
            ),
            "Robust Deviation": (
                round(deviation, 3)
                if deviation is not None
                else "Not available"
            )
        })

    st.dataframe(
        rows,
        use_container_width=True,
        hide_index=True
    )

    st.caption(
        "Robust deviation is a numerical comparison against "
        "synthetic reference data. It is not a clinical score "
        "or indication of vascular access health."
    )

    st.info(
        "These measurements demonstrate signal processing only. "
        "They do not indicate whether an AV fistula is healthy "
        "or abnormal."
    )

else:

    st.info(
        "Click the button to generate a synthetic "
        "demonstration signal."
    )
