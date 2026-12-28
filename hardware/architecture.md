# FistulaGuard – VLSI Hardware Architecture

## 1. Project Overview

FistulaGuard is an educational MedTech prototype exploring acoustic signal processing and personalized baseline comparison.

The project combines a Python software prototype with Verilog RTL simulations to explore hardware-oriented fixed-point signal processing.

The current implementation uses synthetic signals only. It is not a clinically validated medical device and must not be used for diagnosis or treatment decisions.

## 2. Hardware Architecture

The proposed processing pipeline consists of:

1. Signal input representation
2. Q4.12 fixed-point conversion
3. Saturation handling
4. RMS mean-square accumulation
5. Software-based signal analysis and baseline comparison

## 3. Implemented RTL Modules

### 3.1 Saturation Module

File: `hardware/rtl/saturation.v`

Function:
- Accepts a signed 24-bit input.
- Converts it to a signed 16-bit output.
- Clamps values outside the 16-bit signed range.

Verification:
- Positive value
- Negative value
- Positive saturation
- Negative saturation
- Maximum boundary
- Minimum boundary

Result: 6/6 tests passed.

### 3.2 Q4.12 Converter

File: `hardware/rtl/q412_converter.v`

Function:
- Accepts a signed 24-bit input with 16 fractional bits.
- Converts the representation to a signed 16-bit output with 12 fractional bits.
- Performs rounding to nearest, with halfway cases rounded away from zero.
- Applies saturation to prevent output overflow.

Verification:
- Positive and negative conversion
- Positive and negative rounding ties
- Values below rounding ties
- Positive and negative output boundaries
- Positive and negative saturation
- Minimum 24-bit input

Result: 11/11 tests passed.

### 3.3 RMS Accumulator

File: `hardware/rtl/rms_accumulator.v`

Function:
- Accepts sixteen signed 16-bit samples.
- Calculates the square of each sample.
- Accumulates the squared values.
- Divides the accumulated sum by sixteen using a right shift.
- Produces a mean-square output and a completion signal.

The accumulator uses 36 bits to provide sufficient width for the sum of sixteen maximum squared 16-bit samples.

Important limitation:

This module calculates the mean square, not the final RMS square root. The square-root hardware stage has not yet been implemented.

Verification:
- Sixteen constant positive samples
- Sixteen zero samples
- Sixteen maximum positive samples

Result: 3/3 tests passed.

## 4. Software and Hardware Integration

The Python prototype includes:
- Synthetic acoustic signal generation
- Signal filtering
- Feature extraction
- Personalized baseline comparison
- Fixed-point quantization and reconstruction
- Streamlit dashboard visualization

The Verilog modules explore hardware implementations of selected fixed-point processing operations.

The current Python RMS reference still uses floating-point operations for averaging and square root. Therefore, the software and RTL implementations are not yet a complete bit-exact hardware/software equivalent.

## 5. Verification Summary

Simulation tool: Icarus Verilog

| RTL module | Tests passed |
|---|---:|
| Saturation | 6/6 |
| Q4.12 converter | 11/11 |
| RMS accumulator | 3/3 |
| Total | 20/20 |

Python verification:
- Fixed-point tests
- Signal-processing pipeline tests

Previously completed Python test result: 6/6 passed.

## 6. Current Implementation Status

Completed:
- Python software prototype
- Synthetic signal-processing pipeline
- Baseline comparison
- Fixed-point Python implementation
- Streamlit dashboard
- Saturation RTL
- Q4.12 converter RTL
- RMS mean-square accumulator RTL
- Verilog testbenches

Not yet completed:
- Dedicated hardware square-root unit
- Full bit-exact hardware/software integration
- FPGA implementation
- ASIC synthesis and physical validation

## 7. Future Scope

- Implement an integer square-root unit.
- Integrate the processing blocks into a top-level RTL module.
- Perform additional simulation and edge-case verification.
- Explore FPGA synthesis and resource utilization.
- Investigate power, performance and area trade-offs.

## 8. Safety and Research Limitations

FistulaGuard is a student research prototype using synthetic signals.

It has not been tested or validated on clinical patient data. It does not establish the presence or absence of any medical condition and is not intended to replace professional medical assessment.
