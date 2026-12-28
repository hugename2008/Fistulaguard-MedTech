# FistulaGuard – Proposed VLSI Hardware Architecture

## 1. Overview

FistulaGuard is an educational software prototype that explores
acoustic signal processing for hemodialysis AV fistula monitoring.

The proposed VLSI architecture describes how the signal-processing
pipeline could be mapped onto FPGA or ASIC hardware.

The current implementation is software-based and uses synthetic
signals. Physical hardware has not yet been implemented or tested.

## 2. System Architecture

The proposed architecture consists of the following stages:

1. Acoustic signal input
2. Signal conditioning and filtering
3. Fixed-point conversion
4. Signal buffering
5. Feature extraction
6. Baseline comparison
7. Output and visualization

### Proposed Block Diagram

```text
       Acoustic Signal Input
                 |
                 v
       Signal Conditioning
                 |
                 v
          Bandpass Filter
                 |
                 v
        Fixed-Point Converter
             (Q4.12)
                 |
                 v
          Signal Buffer
                 |
                 v
         Feature Extraction
          /      |       \
         v       v        v
       RMS   Frequency  Spectral
             Analysis   Features
          \      |       /
                 |
                 v
         Baseline Comparison
                 |
                 v
          Output Interface
```

This diagram represents a proposed architecture, not a
completed physical circuit.

## 3. Fixed-Point Number Representation

The software prototype uses signed 16-bit fixed-point
representation with 12 fractional bits (Q4.12).

| Parameter | Value |
|-----------|-------|
| Total width | 16 bits |
| Fractional bits | 12 |
| Integer/sign bits | 4 |
| Resolution | 1/4096 |
| Approximate range | -8 to +7.99976 |

The conversion is:

Q = round(x * 2^12)

The reconstructed value is:

x_reconstructed = Q / 2^12

Saturation is applied to prevent values from exceeding
the representable signed 16-bit range.

## 4. Proposed Hardware Modules

### 4.1 Input Interface

Receives digitized acoustic samples from an external
data acquisition interface.

A practical implementation would require an appropriate
sensor interface and ADC.

### 4.2 Digital Filter

Removes unwanted frequency components and retains
the selected signal band.

A finite impulse response (FIR) filter is one possible
hardware implementation.

### 4.3 Fixed-Point Processing Unit

Converts signal samples into signed 16-bit Q4.12 values.

The unit uses integer representation and saturation
to control numerical range.

### 4.4 Buffer Unit

Stores a window of samples for subsequent processing.

A circular buffer or block RAM could be used in an FPGA.

### 4.5 Feature Extraction Unit

Proposed features include:

- Root Mean Square (RMS)
- Dominant frequency
- Spectral centroid

The RMS calculation involves squaring, accumulation,
averaging and square-root operations.

### 4.6 Baseline Comparison Unit

Compares extracted features with a stored reference
baseline.

A hardware implementation could use registers or
memory to store reference values.

### 4.7 Output Interface

Transfers computed features to a software dashboard
or another external processing system.

## 5. Hardware Design Considerations

Potential implementation considerations include:

- 16-bit signed datapaths
- Fixed-point arithmetic
- Multiplier and accumulator design
- Register-based pipeline stages
- Memory requirements for sample buffering
- Throughput and processing latency
- FPGA resource utilization
- Numerical precision and quantization error

These are proposed design considerations. They have
not yet been measured on physical hardware.

## 6. Software-to-Hardware Mapping

| Software Component | Proposed Hardware Equivalent |
|--------------------|------------------------------|
| synthetic.py | Test signal source |
| filtering.py | Digital filter |
| fixed_point.py | Fixed-point processing unit |
| features.py | Feature extraction unit |
| baseline.py | Baseline comparison unit |
| dashboard.py | Output and visualization interface |

## 7. Verification Strategy

The current software prototype supports:

- Fixed-point quantization testing
- Signal reconstruction testing
- Saturation testing
- RMS calculation testing
- Signal-processing pipeline testing

The next stage of development could include:

1. RTL design using Verilog or SystemVerilog.
2. Testbench development.
3. RTL simulation.
4. Comparison against Python reference outputs.
5. FPGA synthesis and implementation.
6. Resource and timing analysis.

## 8. Current Implementation Status

| Component | Status |
|-----------|--------|
| Synthetic signal generation | Implemented |
| Digital filtering in Python | Implemented |
| Q4.12 conversion | Implemented |
| Signal reconstruction | Implemented |
| RMS comparison | Implemented |
| Feature extraction | Implemented |
| Baseline comparison | Implemented |
| Verilog RTL | Not implemented |
| FPGA implementation | Not implemented |
| ASIC implementation | Not implemented |

Important: The current RMS implementation uses floating-point
operations for averaging and square root. Therefore, it is
not yet a fully integer-only hardware implementation.

## 9. Conclusion

FistulaGuard demonstrates a software-level signal-processing
prototype alongside a proposed VLSI-oriented architecture.

The use of fixed-point representation provides a starting
point for exploring resource-efficient digital signal
processing in FPGA or ASIC implementations.

Further RTL development, simulation and hardware validation
are required before any physical hardware claims can be made.
