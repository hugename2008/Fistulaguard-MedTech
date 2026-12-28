import numpy as np
import pytest

from hardware.fixed_point import (
    quantize_signal,
    dequantize_signal,
    fixed_point_rms
)


def test_quantization_and_reconstruction():
    signal = np.array([0.1, 0.25, -0.5, 0.75])

    quantized = quantize_signal(signal)
    reconstructed = dequantize_signal(quantized)

    assert np.allclose(
        signal,
        reconstructed,
        atol=1 / (2 ** 12)
    )


def test_fixed_point_rms():
    signal = np.array([0.1, 0.2, 0.3, 0.4])

    quantized = quantize_signal(signal)
    result = fixed_point_rms(quantized)

    expected = np.sqrt(np.mean(signal ** 2))

    assert abs(result - expected) < 0.001


def test_empty_signal_rejected():
    with pytest.raises(ValueError):
        fixed_point_rms(np.array([]))


def test_saturation():
    signal = np.array([-20.0, 20.0])

    quantized = quantize_signal(signal)

    assert quantized[0] == -32768
    assert quantized[1] == 32767


def test_invalid_fractional_bits():
    with pytest.raises(ValueError):
        quantize_signal(
            np.array([0.5]),
            total_bits=16,
            fractional_bits=16
        )