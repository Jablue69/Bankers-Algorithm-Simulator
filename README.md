
# Banker's Algorithm Simulator

## Description

The Banker's Algorithm Simulator is a Python-based desktop application that demonstrates deadlock avoidance in operating systems. It simulates resource allocation among processes and determines whether the system is in a safe or unsafe state using the Banker's Algorithm.

## Features

- Graphical user interface using Tkinter
- Configurable number of processes and resource types
- Supports a maximum of 10 processes and 5 resource types
- Automatic generation of Max and Allocation matrices
- Input of total system resource instances
- Automatic calculation of the Need Matrix
- Calculation of total allocated and available resources
- Step-by-step Work comparisons (`Need <= Work`)
- Safe and unsafe state detection
- Safe sequence identification
- Process completion tracking using the Finish vector
- Input validation and error handling
- Reset function to clear simulation values

## Supported Algorithm

The program implements the **Banker's Algorithm**, a deadlock-avoidance algorithm used in operating systems.

It determines whether the system can safely allocate resources to processes by checking if each process's remaining resource requirements can be satisfied using the currently available resources.

The algorithm uses the following matrices and vectors:

- **Max Matrix** – Maximum resources each process may request.
- **Allocation Matrix** – Resources currently assigned to each process.
- **Need Matrix** – Remaining resources required by each process to complete.
- **Available Vector** – Resources currently available in the system.
- **Work Vector** – Temporary resource values used during safety checking.
- **Finish Vector** – Tracks whether a process can finish during the simulation.

The Need Matrix is calculated using:

`Need = Max - Allocation`

The initial Available Vector is calculated using:

`Available = Total Resources - Total Allocated`

The system is considered safe if all processes can finish in some order. Otherwise, the system is classified as unsafe.

## System Requirements

| Requirement | Specification |
|---|---|
| Operating System | Windows, Linux, or macOS |
| Programming Language | Python 3.x |
| GUI Framework | Tkinter |
| Maximum Processes | 10 |
| Maximum Resource Types | 5 |
| Additional Libraries | None required |

## Getting Started

### 1. Clone the Repository

Clone the repository to your local machine using:

```bash
git clone https://github.com/Jablue69/Bankers-Algorithm-Simulator.git
```

### 2. Navigate to the Project Folder

```bash
cd Bankers-Algorithm-Simulator
```

### 3. Run the Application

Run the main Python file using:

```bash
python PTcodeWUI.py
```

If your system uses `python3`, use:

```bash
python3 PTcodeWUI.py
```

The Banker's Algorithm Simulator window will open.

## How to Use the System

1. **Set the Number of Processes** – Enter the number of processes to be included in the simulation.
2. **Set the Number of Resource Types** – Enter the number of resource types available in the system.
3. **Generate Tables** – Click the `Generate Tables` button to create the Total System Instances, Max Matrix, and Allocation Matrix input fields.
4. **Enter Total Resources** – Input the total number of instances available for each resource type.
5. **Fill in the Max Matrix** – Enter the maximum number of resources each process may require.
6. **Fill in the Allocation Matrix** – Enter the resources currently allocated to each process.
7. **Run Simulation** – Click `Run Simulation` to perform the Banker's Algorithm.
8. **Review Results** – Examine the baseline table, available resource calculation, work comparisons, safety check, and safe sequence.
9. **Reset** – Click the `Reset` button to clear the input values and simulation results.
10. **Exit** – Click the `Exit` button to close the application.

## Input Rules

All inputs must follow the specified rules to ensure valid resource allocation and accurate simulation results.

### General Input Rules

| Input | Rule | Specification |
|---|---|---|
| Number of Processes | Required | Minimum of 1, maximum of 10 |
| Number of Resource Types | Required | Minimum of 1, maximum of 5 |
| Total Resource Instances | Non-negative integers | Zero or positive whole numbers |
| Max Matrix | Non-negative integers | Must contain valid maximum resource demands |
| Allocation Matrix | Non-negative integers | Must not exceed the corresponding Max value |
| Empty Inputs | Not allowed | All input fields must have a value |
| Negative Values | Not allowed | Negative numbers are rejected |
| Decimal Values | Not allowed | Whole numbers only |
| Over-allocation | Not allowed | Total allocated resources cannot exceed total system resources |

### Input Limit Summary

| Parameter | Minimum | Maximum |
|---|---:|---:|
| Processes | 1 | 10 |
| Resource Types | 1 | 5 |
| Resource Instances | 0 | No fixed input limit |

Invalid inputs will display an error message. The user must correct the invalid values before the simulation can proceed.

## Sample Run

### System Configuration

| Parameter | Value |
|---|---:|
| Number of Processes | 5 |
| Number of Resource Types | 3 |

### Total System Instances

| Resource | R1 | R2 | R3 |
|---|---:|---:|---:|
| Total | 10 | 5 | 7 |

### Max Matrix

| Process | R1 | R2 | R3 |
|---|---:|---:|---:|
| P0 | 7 | 5 | 3 |
| P1 | 3 | 2 | 2 |
| P2 | 9 | 0 | 2 |
| P3 | 2 | 2 | 2 |
| P4 | 4 | 3 | 3 |

### Allocation Matrix

| Process | R1 | R2 | R3 |
|---|---:|---:|---:|
| P0 | 0 | 1 | 0 |
| P1 | 2 | 0 | 0 |
| P2 | 3 | 0 | 2 |
| P3 | 2 | 1 | 1 |
| P4 | 0 | 0 | 2 |

### Expected Calculations

**Total Allocated:**

`[7, 2, 5]`

**Available Vector:**

`Total Resources - Total Allocated`

`[10, 5, 7] - [7, 2, 5] = [3, 3, 2]`

### Need Matrix

| Process | R1 | R2 | R3 |
|---|---:|---:|---:|
| P0 | 7 | 4 | 3 |
| P1 | 1 | 2 | 2 |
| P2 | 6 | 0 | 0 |
| P3 | 0 | 1 | 1 |
| P4 | 4 | 3 | 1 |

### Expected Safe Sequence

`P1 → P3 → P0 → P2 → P4`

**System Status: SAFE STATE**

All processes can finish in the displayed order using the available resources and the resources released by completed processes.

## Metrics and Calculations Used

### 1. Total Allocated

The total number of resource instances currently assigned to all processes for each resource type.

`Total Allocated = Sum of all Allocation values per resource`

### 2. Available Vector

The number of resource instances remaining unallocated in the system.

`Available = Total Resources - Total Allocated`

### 3. Need Matrix

The number of additional resources each process requires to complete.

`Need = Max - Allocation`

### 4. Work Vector

The temporary vector used to determine whether a process can safely finish.

Initially:

`Work = Available`

A process can finish if:

`Need[i] <= Work`

After a process finishes, its allocated resources are released back into Work:

`New Work = Work + Allocation[i]`

The algorithm repeats the comparison until all processes finish or no unfinished process can proceed.

### 5. Finish Vector

A Boolean vector used to track process completion.

- `True` – The process has successfully finished during the safety check.
- `False` – The process has not finished during the safety check.

### 6. Safe Sequence

The order in which processes can finish successfully while resources are released and reused.

If all processes finish, the system is in a safe state. If one or more processes remain unfinished, no complete safe sequence is found.

## Project Structure

```text
BankersAlgorithm/
│
├── PTcodeWUI.py
│   └── Main application containing the GUI,
│       input validation, matrices, calculations,
│       and Banker's Algorithm simulation
│
└── README.md
    └── Project documentation
```

## Notes and Limitations

- The simulator is designed for educational purposes and demonstrates the Banker's Algorithm.
- It simulates resource allocation mathematically and does not control actual operating system resources.
- The system supports a maximum of 10 processes and 5 resource types.
- Only non-negative whole numbers are accepted as input.
- Allocation values must not exceed the corresponding maximum resource demands.
- Total allocated resources must not exceed the total available system resources.
- An unsafe state does not necessarily mean a deadlock has already occurred. It means the system cannot guarantee that all processes can finish safely with the current allocation.
- The safe sequence may vary depending on the order in which processes are evaluated.
- The simulator does not automatically optimize resource allocation or dynamically grant new resource requests.

---

Developed as an educational project for understanding resource allocation, safe states, and deadlock avoidance in Operating Systems.

