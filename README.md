# CO Project — SimpleRISC Assembler & Simulator

![Python](https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white)
![Computer Organisation](https://img.shields.io/badge/Computer-Organisation-blue?style=flat)

A Computer Organisation course project implementing two tools for the SimpleRISC instruction set architecture (ISA) in Python:

1. **Assembler** — translates SimpleRISC assembly source into 32-bit binary machine code, reporting errors for invalid instructions, registers, labels and immediates.
2. **Simulator** — executes the assembled binary, modelling registers, flags and memory, and printing the machine state after each instruction.

The repository also contains the automated graders and test cases used to check both tools, so the implementation can be verified exactly the way it was assessed.

## How it works

```text
assembly source ──► Assembler.py ──► 32-bit binary ──► Simulator.py ──► register / memory trace
```

- [`SimpleAssembler/Assembler.py`](SimpleAssembler/Assembler.py) reads assembly from standard input and writes binary (or an error message) to standard output.
- [`SimpleSimulator/Simulator.py`](SimpleSimulator/Simulator.py) reads binary from standard input and writes the execution trace to standard output.
- [`main.py`](main.py) is a convenience runner that pipes a test case through the assembler and then the simulator.

## Project structure

```text
CO_PROJECT/
├── SimpleAssembler/Assembler.py  # Assembly → binary
├── SimpleSimulator/Simulator.py  # Binary execution + trace
├── main.py                       # Run a test case end to end
├── automatedTesting/             # Test cases and expected outputs
├── src/                          # Automated graders (AssemblerGrader.py, SimulatorGrader.py)
├── run_tests.py                  # Test runner
└── readme.txt                    # Original course instructions
```

## Usage

Requires Python 3. No third-party packages are needed.

```bash
git clone https://github.com/adityabkamble/CO_PROJECT.git
cd CO_PROJECT
```

Assemble a program:

```bash
python SimpleAssembler/Assembler.py < input.asm > output.bin
```

Simulate the assembled binary:

```bash
python SimpleSimulator/Simulator.py < output.bin > trace.txt
```

Or run one of the supplied test cases end to end (edit the file paths at the top of `main.py` to choose a different case):

```bash
python main.py
```

## Testing

The `automatedTesting/` folder holds the test inputs and expected outputs, and `src/` contains the graders:

```bash
python src/AssemblerGrader.py
python src/SimulatorGrader.py
```

`run_tests.py` runs the test suite and compares actual output with the expected output for each case.

## Notes

- This implements the SimpleRISC ISA as specified for the course — it is not a RISC-V or ARM assembler, and the encoding follows the course specification in `readme.txt`.
- Input/output is via standard streams, matching the grader interface, rather than a GUI or CLI flags.

## Author

Built by [Aditya Kamble](https://github.com/adityabkamble) as a Computer Organisation course project.
