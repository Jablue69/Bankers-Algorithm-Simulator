# Test Cases - Banker's Algorithm Simulator

## Test Environment

| Item | Detail |
|---|---|
| Application | `PTcodeWUI.py` (Tkinter GUI) |
| Python | 3.12.3 |
| Tk | 8.6 |
| Platform | Ubuntu 24 (virtual X display) |
| Method | Each case was entered into the real GUI and the result read back from the on-screen widgets; the screenshots were taken from the same run. |

The algorithm layer is also covered by automated unit tests: `python -m unittest discover -s tests -v` (14 tests, all passing).

## Summary

| Test Case # | Scenario / Description | Inputs | Output | Expected Output | Status |
|---|---|---|---|---|---|
| TC01 | Safe state (classic 5-process, 3-resource example): Valid input whose resources allow every process to finish. | Processes: 5<br>Resource types: 3<br>Total: 10 5 7<br>Max: P0 7 5 3 / P1 3 2 2 / P2 9 0 2 / P3 2 2 2 / P4 4 3 3<br>Allocation: P0 0 1 0 / P1 2 0 0 / P2 3 0 2 / P3 2 1 1 / P4 0 0 2 | SYSTEM STATUS: SAFE STATE; Available = (10, 5, 7) - (7, 2, 5) = (3, 3, 2); Safe Sequence: P1 → P3 → P0 → P2 → P4; Work Comparisons table: 8 checks (5 Yes, 3 No) | SYSTEM STATUS: SAFE STATE; Need = P0 7 4 3, P1 1 2 2, P2 6 0 0, P3 0 1 1, P4 4 3 1; Available = (3, 3, 2); a full safe sequence of all 5 processes is displayed; the Work Comparisons table lists every Need <= Work check, including the ones that fail. | Pass |
| TC02 | Unsafe state: Valid input where no free resources remain and only one process can finish. | Processes: 3<br>Resource types: 2<br>Total: 5 3<br>Max: P0 4 2 / P1 3 3 / P2 1 1<br>Allocation: P0 2 1 / P1 2 1 / P2 1 1 | SYSTEM STATUS: UNSAFE STATE; Available = (5, 3) - (5, 3) = (0, 0); No complete safe sequence exists. Unfinished Processes: P0, P1; Work Comparisons table: 5 checks (1 Yes, 4 No) | SYSTEM STATUS: UNSAFE STATE; Available = (0, 0); only P2 finishes; message lists unfinished processes P0, P1; the Work Comparisons table shows P0 and P1 failing against every Work value. | Pass |
| TC03 | Blank field: A Max Matrix cell is left empty. | Processes: 2<br>Resource types: 2<br>Total: 5 5<br>Max: P0 3 (blank) / P1 2 2<br>Allocation: P0 1 1 / P1 1 1 | Pop-up "Input Error": Max Matrix - P0, R2 cannot be empty. Please enter a value. | Error pop-up naming the field: "Max Matrix - P0, R2 cannot be empty. Please enter a value." No results are produced. | Pass |
| TC04 | Negative value: A negative number is entered in the Allocation Matrix. | Processes: 2<br>Resource types: 2<br>Total: 5 5<br>Max: P0 3 3 / P1 2 2<br>Allocation: P0 1 -1 / P1 1 1 | Pop-up "Input Error": Allocation Matrix - P0, R2 cannot be negative. Please enter zero or a positive number. | Error pop-up: "Allocation Matrix - P0, R2 cannot be negative. Please enter zero or a positive number." No results are produced. | Pass |
| TC05 | Non-numeric value: Letters are typed into a Total System Instances box. | Processes: 2<br>Resource types: 2<br>Total: 5 abc<br>Max: P0 3 3 / P1 2 2<br>Allocation: P0 1 1 / P1 1 1 | Pop-up "Input Error": Total Resources - R2 must contain whole numbers only. | Error pop-up: "Total Resources - R2 must contain whole numbers only." No results are produced. | Pass |
| TC06 | Allocation greater than Max: A process holds more of a resource than its declared maximum. | Processes: 2<br>Resource types: 2<br>Total: 9 9<br>Max: P0 3 3 / P1 2 2<br>Allocation: P0 4 1 / P1 1 1 | Pop-up "Input Error": Invalid allocation in P0, R1. Allocation (4) cannot exceed Max (3). | Error pop-up: "Invalid allocation in P0, R1. Allocation (4) cannot exceed Max (3)." No results are produced. | Pass |
| TC07 | Over-allocation of a resource: The Allocation column adds up to more than the total instances of that resource. | Processes: 2<br>Resource types: 1<br>Total: 4<br>Max: P0 5 / P1 5<br>Allocation: P0 3 / P1 3 | Pop-up "Input Error": Over-allocation in Resource R1. Total allocated: 6 Total resources: 4 Allocated resources cannot exceed the total supply. | Error pop-up: "Over-allocation in Resource R1. Total allocated: 6. Total resources: 4. Allocated resources cannot exceed the total supply." No results are produced. | Pass |
| TC08 | Run Simulation before generating tables: Run Simulation is clicked immediately after opening the program. | Processes: 5 (default)<br>Resource types: 3 (default)<br>Generate Tables not clicked | Pop-up "Missing Input": Please generate the tables before running the simulation. | Warning pop-up: "Please generate the tables before running the simulation." | Pass |
| TC09 | Setup limit exceeded: More than 20 processes are requested and Generate Tables is clicked. | Processes: 21<br>Resource types: 3 | Pop-up "Input Error": Maximum limit: 20 processes and 10 resource types. | Error pop-up: "Maximum limit: 20 processes and 10 resource types." No tables are generated. | Pass |
| TC10 | Reset after a simulation: TC01 is run, then Reset is clicked. | Same inputs as TC01, then click Reset | Pop-up "Reset Successful": All numerical values have been reset to zero.; Waiting for simulation...; Safe Sequence: -; Baseline and Safety Check tables empty; all number boxes show 0; process and resource counts set to 0 | Pop-up "Reset Successful: All numerical values have been reset to zero."; Results panel returns to "Waiting for simulation..."; all entries show 0. | Pass |

## Detailed Test Cases

### TC01 - Safe state (classic 5-process, 3-resource example)

| Field | Detail |
|---|---|
| Test Case # | TC01 |
| Scenario / Description | Valid input whose resources allow every process to finish. |
| Inputs | Processes: 5<br>Resource types: 3<br>Total: 10 5 7<br>Max: P0 7 5 3 / P1 3 2 2 / P2 9 0 2 / P3 2 2 2 / P4 4 3 3<br>Allocation: P0 0 1 0 / P1 2 0 0 / P2 3 0 2 / P3 2 1 1 / P4 0 0 2 |
| Output | SYSTEM STATUS: SAFE STATE; Available = (10, 5, 7) - (7, 2, 5) = (3, 3, 2); Safe Sequence: P1 → P3 → P0 → P2 → P4; Work Comparisons table: 8 checks (5 Yes, 3 No) |
| Expected Output | SYSTEM STATUS: SAFE STATE; Need = P0 7 4 3, P1 1 2 2, P2 6 0 0, P3 0 1 1, P4 4 3 1; Available = (3, 3, 2); a full safe sequence of all 5 processes is displayed; the Work Comparisons table lists every Need <= Work check, including the ones that fail. |
| Status | **Pass** |

_Note: The sequence differs from the textbook order P1, P3, P4, P0, P2 because the program always picks the lowest-numbered process that fits. Both orders are valid safe sequences._

![TC01 screenshot](screenshots/TC01_safe_state.png)

### TC02 - Unsafe state

| Field | Detail |
|---|---|
| Test Case # | TC02 |
| Scenario / Description | Valid input where no free resources remain and only one process can finish. |
| Inputs | Processes: 3<br>Resource types: 2<br>Total: 5 3<br>Max: P0 4 2 / P1 3 3 / P2 1 1<br>Allocation: P0 2 1 / P1 2 1 / P2 1 1 |
| Output | SYSTEM STATUS: UNSAFE STATE; Available = (5, 3) - (5, 3) = (0, 0); No complete safe sequence exists. Unfinished Processes: P0, P1; Work Comparisons table: 5 checks (1 Yes, 4 No) |
| Expected Output | SYSTEM STATUS: UNSAFE STATE; Available = (0, 0); only P2 finishes; message lists unfinished processes P0, P1; the Work Comparisons table shows P0 and P1 failing against every Work value. |
| Status | **Pass** |

![TC02 screenshot](screenshots/TC02_unsafe_state.png)

### TC03 - Blank field

| Field | Detail |
|---|---|
| Test Case # | TC03 |
| Scenario / Description | A Max Matrix cell is left empty. |
| Inputs | Processes: 2<br>Resource types: 2<br>Total: 5 5<br>Max: P0 3 (blank) / P1 2 2<br>Allocation: P0 1 1 / P1 1 1 |
| Output | Pop-up "Input Error": Max Matrix - P0, R2 cannot be empty. Please enter a value. |
| Expected Output | Error pop-up naming the field: "Max Matrix - P0, R2 cannot be empty. Please enter a value." No results are produced. |
| Status | **Pass** |

![TC03 screenshot](screenshots/TC03_blank_field.png)

### TC04 - Negative value

| Field | Detail |
|---|---|
| Test Case # | TC04 |
| Scenario / Description | A negative number is entered in the Allocation Matrix. |
| Inputs | Processes: 2<br>Resource types: 2<br>Total: 5 5<br>Max: P0 3 3 / P1 2 2<br>Allocation: P0 1 -1 / P1 1 1 |
| Output | Pop-up "Input Error": Allocation Matrix - P0, R2 cannot be negative. Please enter zero or a positive number. |
| Expected Output | Error pop-up: "Allocation Matrix - P0, R2 cannot be negative. Please enter zero or a positive number." No results are produced. |
| Status | **Pass** |

![TC04 screenshot](screenshots/TC04_negative_value.png)

### TC05 - Non-numeric value

| Field | Detail |
|---|---|
| Test Case # | TC05 |
| Scenario / Description | Letters are typed into a Total System Instances box. |
| Inputs | Processes: 2<br>Resource types: 2<br>Total: 5 abc<br>Max: P0 3 3 / P1 2 2<br>Allocation: P0 1 1 / P1 1 1 |
| Output | Pop-up "Input Error": Total Resources - R2 must contain whole numbers only. |
| Expected Output | Error pop-up: "Total Resources - R2 must contain whole numbers only." No results are produced. |
| Status | **Pass** |

![TC05 screenshot](screenshots/TC05_non_numeric.png)

### TC06 - Allocation greater than Max

| Field | Detail |
|---|---|
| Test Case # | TC06 |
| Scenario / Description | A process holds more of a resource than its declared maximum. |
| Inputs | Processes: 2<br>Resource types: 2<br>Total: 9 9<br>Max: P0 3 3 / P1 2 2<br>Allocation: P0 4 1 / P1 1 1 |
| Output | Pop-up "Input Error": Invalid allocation in P0, R1. Allocation (4) cannot exceed Max (3). |
| Expected Output | Error pop-up: "Invalid allocation in P0, R1. Allocation (4) cannot exceed Max (3)." No results are produced. |
| Status | **Pass** |

_Note: The Allocation Matrix is partly covered by the pop-up in the screenshot; the Allocation value for P0, R1 is 4._

![TC06 screenshot](screenshots/TC06_allocation_exceeds_max.png)

### TC07 - Over-allocation of a resource

| Field | Detail |
|---|---|
| Test Case # | TC07 |
| Scenario / Description | The Allocation column adds up to more than the total instances of that resource. |
| Inputs | Processes: 2<br>Resource types: 1<br>Total: 4<br>Max: P0 5 / P1 5<br>Allocation: P0 3 / P1 3 |
| Output | Pop-up "Input Error": Over-allocation in Resource R1. Total allocated: 6 Total resources: 4 Allocated resources cannot exceed the total supply. |
| Expected Output | Error pop-up: "Over-allocation in Resource R1. Total allocated: 6. Total resources: 4. Allocated resources cannot exceed the total supply." No results are produced. |
| Status | **Pass** |

![TC07 screenshot](screenshots/TC07_over_allocation.png)

### TC08 - Run Simulation before generating tables

| Field | Detail |
|---|---|
| Test Case # | TC08 |
| Scenario / Description | Run Simulation is clicked immediately after opening the program. |
| Inputs | Processes: 5 (default)<br>Resource types: 3 (default)<br>Generate Tables not clicked |
| Output | Pop-up "Missing Input": Please generate the tables before running the simulation. |
| Expected Output | Warning pop-up: "Please generate the tables before running the simulation." |
| Status | **Pass** |

![TC08 screenshot](screenshots/TC08_run_without_tables.png)

### TC09 - Setup limit exceeded

| Field | Detail |
|---|---|
| Test Case # | TC09 |
| Scenario / Description | More than 20 processes are requested and Generate Tables is clicked. |
| Inputs | Processes: 21<br>Resource types: 3 |
| Output | Pop-up "Input Error": Maximum limit: 20 processes and 10 resource types. |
| Expected Output | Error pop-up: "Maximum limit: 20 processes and 10 resource types." No tables are generated. |
| Status | **Pass** |

![TC09 screenshot](screenshots/TC09_limit_exceeded.png)

### TC10 - Reset after a simulation

| Field | Detail |
|---|---|
| Test Case # | TC10 |
| Scenario / Description | TC01 is run, then Reset is clicked. |
| Inputs | Same inputs as TC01, then click Reset |
| Output | Pop-up "Reset Successful": All numerical values have been reset to zero.; Waiting for simulation...; Safe Sequence: -; Baseline and Safety Check tables empty; all number boxes show 0; process and resource counts set to 0 |
| Expected Output | Pop-up "Reset Successful: All numerical values have been reset to zero."; Results panel returns to "Waiting for simulation..."; all entries show 0. |
| Status | **Pass** |

_Note: After Reset the process and resource counts are also 0, so enter them again and click Generate Tables before the next run._

![TC10 screenshot](screenshots/TC10_reset.png)
