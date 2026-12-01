## Group 1 (BSIT- 1211)
Leader: Jushley
Members:
- Gian
- Jared
- King Lorence

# Banker's Algorithm Simulator

<img width="1063" height="851" alt="Banker's Algorithm Simulator" src="https://github.com/user-attachments/assets/66d3ea64-bb35-40cf-b525-ba7c0600f786" />

## Project Description

The Banker's Algorithm Simulator is a Python desktop application built with Tkinter. It demonstrates the Banker's Algorithm, a deadlock avoidance algorithm used in operating systems to decide whether a system is in a safe or unsafe state. The user enters the number of processes, the number of resource types, the total instances of each resource, and the Max and Allocation matrices. The program computes the Need Matrix and the Available Vector, then runs the safety algorithm and shows every step.

## Project Objective

To demonstrate, through an interactive graphical application, how the Banker's Algorithm handles resource allocation, Need Matrix computation, Available Vector calculation, safe-state detection and deadlock avoidance.

## Features

- **System Configuration** - choose the number of processes and resource types.
- **Dynamic Matrix Generation** - Max and Allocation input tables are generated from the configuration.
- **Need Matrix Calculation** - Need = Max - Allocation.
- **Available Vector Calculation** - Available = Total - sum of Allocation.
- **Work Comparisons** - every Need <= Work check is listed, including the failed ones.
- **Safety Algorithm** - step-by-step trace (Work, New Work, Finish) of the safety check.
- **Safe Sequence Detection** - shows a valid execution order when the system is safe, or the unfinished processes when it is not.
- **Input Validation** - rejects blank, negative, non-numeric and decimal values, Allocation greater than Max, and over-allocation of a resource.
- **Reset Function** - clears all values and results.

## Technologies Used

- Python 3.8+
- Tkinter / ttk (standard library GUI toolkit)

## Repository Structure

```
Bankers Algo for Github/
├── PTcodeWUI.py             source code (algorithm + Tkinter GUI)
├── tests/
│   └── test_algorithm.py    unit tests for the algorithm functions
├── docs/
│   ├── USER_GUIDE.md        execution steps, inputs, output interpretation
│   ├── TEST_CASES.md        10 test cases with tables and screenshots
│   └── screenshots/         one screenshot per test case
├── requirements.txt
├── README.md
├── LICENSE
└── .gitignore
```

## How to Run

1. Install Python 3.8 or newer (Tkinter must be included).
2. Clone or download this repository.
3. Open a terminal in the project folder.
4. Run:

```
python PTcodeWUI.py
```

On macOS/Linux use `python3 PTcodeWUI.py`.

To run the unit tests:

```
python -m unittest discover -s tests -v
```

## Documentation

- [User Guide](docs/USER_GUIDE.md)
- [Test Cases](docs/TEST_CASES.md)

## Input Validation

The simulator does not accept blank fields, negative numbers, or non-numeric values. At least 1 process and 1 resource type are required, with a maximum of 20 processes and 10 resource types. The allocation of a process must not exceed its maximum demand, and the total allocated instances of a resource must not exceed the total instances of that resource.

## License

MIT License - see [LICENSE](LICENSE).
