# FistulaGuard

**An experimental MedTech and VLSI research prototype**

FistulaGuard explores acoustic signal processing and personalized baseline comparison for hemodialysis arteriovenous (AV) fistula access.

The project combines a Python software prototype with Verilog RTL simulations to explore hardware-oriented fixed-point signal processing.

> **Research limitation:** This prototype currently uses synthetic signals only. It has not been clinically validated and is not a medical device. It must not be used for diagnosis or treatment decisions.

## Team XLR 8

- Sanjeevan K P
- Tharmesh R A
- Santhosh Krishnan L

**Institution:** Chennai Institute of Technology  
**Department:** Electronics Engineering (VLSI Design and Technology)

## Features

### Software prototype
- Synthetic acoustic signal generation
- Digital bandpass filtering
- Signal feature extraction
- Experimental personalized baseline comparison
- Interactive Streamlit dashboard
- Floating-point and fixed-point signal comparison

### VLSI hardware exploration
- Signed fixed-point Q4.12 conversion
- Saturation logic
- RMS mean-square accumulation
- Verilog RTL testbenches
- Simulation using Icarus Verilog

## Project Structure

```text
FistulaGuard/
├── app/
│   └── dashboard.py
├── hardware/
│   ├── architecture.md
│   ├── fixed_point.py
│   ├── rtl/
│   │   ├── saturation.v
│   │   ├── q412_converter.v
│   │   └── rms_accumulator.v
│   └── tb/
│       ├── saturation_tb.v
│       ├── q412_converter_tb.v
│       └── rms_accumulator_tb.v
├── monitoring/
│   └── baseline.py
├── signal_processing/
│   ├── features.py
│   ├── filtering.py
│   └── synthetic.py
├── tests/
│   ├── test_fixed_point.py
│   └── test_pipeline.py
├── README.md
├── requirements.txt
└── pytest.ini
```

## Installation

Clone the repository:

```bash
git clone https://github.com/hugename2008/Fistulaguard-MedTech.git
cd Fistulaguard-MedTech
```

Create and activate a virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the Dashboard

```bash
python -m streamlit run app/dashboard.py
```

## Run Python Tests

```bash
pytest -v
```

## Run Verilog Simulations

Install Icarus Verilog if it is not already installed.

Run the saturation testbench:

```bash
iverilog -g2012 -o hardware/saturation_sim hardware/rtl/saturation.v hardware/tb/saturation_tb.v
vvp hardware/saturation_sim
```

Run the Q4.12 converter testbench:

```bash
iverilog -g2012 -o hardware/q412_sim hardware/rtl/q412_converter.v hardware/tb/q412_converter_tb.v
vvp hardware/q412_sim
```

Run the RMS accumulator testbench:

```bash
iverilog -g2012 -o hardware/rms_sim hardware/rtl/rms_accumulator.v hardware/tb/rms_accumulator_tb.v
vvp hardware/rms_sim
```

## Verification Results

| Component | Tests passed |
|---|---:|
| Python software tests | 6/6 |
| Saturation RTL | 6/6 |
| Q4.12 converter RTL | 11/11 |
| RMS accumulator RTL | 3/3 |
| **Total** | **26/26** |

These results represent software tests and RTL simulation only.

## Hardware Architecture

The RTL modules currently implement:

1. Saturation of signed values to a 16-bit output range.
2. Q4.12 fixed-point conversion with rounding and saturation.
3. Mean-square accumulation over a 16-sample window.

The RMS accumulator currently calculates the mean square. A dedicated square-root hardware unit has not yet been implemented.

See [hardware/architecture.md](hardware/architecture.md) for architecture and implementation details.

## Current Limitations

- Uses synthetic signals rather than clinical patient recordings.
- Has not undergone clinical validation.
- No FPGA implementation or ASIC synthesis has been performed.
- The hardware RMS square-root stage remains future work.
- Python and RTL processing are not yet fully bit-exact equivalents.

## Future Scope

- Implement an integer square-root hardware unit.
- Integrate the RTL modules into a top-level architecture.
- Expand simulation and edge-case verification.
- Explore FPGA synthesis and hardware resource utilization.
- Study power, performance and area trade-offs.

## License

This project is an academic prototype. A formal open-source license has not yet been selected.
