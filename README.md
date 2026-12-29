# SimpleRISC Assembler & Simulator

![Python](https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white)
![Computer Organisation](https://img.shields.io/badge/Computer-Organisation-blue?style=flat)

A Computer Organisation course project implementing two tools for the SimpleRISC instruction set architecture (ISA) in Python:

1. **Assembler** — translates SimpleRISC assembly source into 32-bit binary machine code, reporting errors for invalid instructions, registers, labels and immediates.
2. **Simulator** — executes the assembled binary, modelling registers, flags and memory, and printing the machine state after each instruction.

Repository-only project; no hosted demo is claimed. `visual.html` is a small register/memory visualiser.

## How it works
```text
assembly source -> Assembler.py -> 32-bit binary -> Simulator.py -> register / memory trace
```
- [`SimpleAssembler/Assembler.py`](SimpleAssembler/Assembler.py) reads assembly from standard input and writes binary (or an error message) to standard output.
- [`SimpleSimulator/Simulator.py`](SimpleSimulator/Simulator.py) reads binary from standard input and writes the execution trace to standard output.
- [`main.py`](main.py) is a convenience runner that pipes a test case through the assembler and then the simulator.

## Project structure
```text
simplerisc-assembler-simulator/
├── SimpleAssembler/Assembler.py  # Assembly -> binary
├── SimpleSimulator/Simulator.py  # Binary execution + trace
├── main.py                       # Run a test case end to end
├── input.txt                     # Minimal sample input (hlt)
├── test_simplerisc.py            # 3 pytest smoke tests
├── tests/                        # Test cases and expected outputs
├── src/                          # Automated graders
├── visual.html                   # Register/memory visualiser
└── readme.txt                    # Original course instructions
```

## Usage
Requires Python 3. No third-party packages are needed.
```bash
git clone https://github.com/adityabkamble/simplerisc-assembler-simulator.git
cd simplerisc-assembler-simulator
python SimpleAssembler/Assembler.py < input.txt > output.bin
python SimpleSimulator/Simulator.py < output.bin > trace.txt
python main.py
```

## Testing
3 pytest smoke tests in `test_simplerisc.py`, plus the supplied test cases/expected outputs in `tests/` and automated graders in `src/`, run in GitHub Actions CI.
```bash
pytest -q
python src/AssemblerGrader.py
python src/SimulatorGrader.py
```

## Notes
This implements the SimpleRISC ISA as specified for the course — it is not a RISC-V or ARM assembler/simulator. Verification is the course test cases/graders plus the smoke tests, not exhaustive formal verification.
