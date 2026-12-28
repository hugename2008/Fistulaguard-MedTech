import numpy as np


def quantize_signal(signal, total_bits=16, fractional_bits=12):
    """
    Convert floating-point samples into signed fixed-point integers.
    Uses saturation to prevent integer overflow.
    """

    if total_bits < 2:
        raise ValueError("total_bits must be at least 2")

    if not 0 <= fractional_bits < total_bits:
        raise ValueError("Invalid fractional_bits")

    scale = 2 ** fractional_bits

    minimum = -(2 ** (total_bits - 1))
    maximum = (2 ** (total_bits - 1)) - 1

    quantized = np.round(
        np.asarray(signal, dtype=float) * scale
    )

    quantized = np.clip(
        quantized,
        minimum,
        maximum
    )

    return quantized.astype(np.int64)


def dequantize_signal(quantized, fractional_bits=12):
    """Convert fixed-point integers back to floating point."""

    scale = 2 ** fractional_bits

    return np.asarray(quantized, dtype=float) / scale


def fixed_point_rms(quantized, fractional_bits=12):
    """
    Calculate RMS using quantized samples.

    Integer accumulation is used to model a hardware-oriented
    fixed-point calculation.
    """

    quantized = np.asarray(quantized, dtype=np.int64)

    if quantized.size == 0:
        raise ValueError("Signal cannot be empty")

    squared = quantized * quantized

    mean_square = np.mean(squared.astype(np.float64))

    rms_integer = np.sqrt(mean_square)

    scale = 2 ** fractional_bits

    return rms_integer / scale
