# User Guide - Banker's Algorithm Simulator

## 1. Execution Steps

**Requirements:** Python 3.8 or newer with Tkinter. No other packages are needed.

| Step | Action |
|---|---|
| 1 | Install Python 3 from python.org (Tkinter is included on Windows and macOS). On Ubuntu/Debian run `sudo apt install python3-tk`. |
| 2 | Clone or download the repository and open a terminal in the project folder. |
| 3 | Run `python PTcodeWUI.py` (`python3 PTcodeWUI.py` on macOS/Linux). The simulator window opens. |
| 4 | Enter the **Number of processes** and **Number of resource types**, then click **Generate Tables**. Click OK on the "Tables generated successfully" message. |
| 5 | Enter the **Total System Instances** for each resource (R1, R2, ...). |
| 6 | Fill in the **Max Matrix** and the **Allocation Matrix**. All fields start at `0`. |
| 7 | Click **Run Simulation**. The Results panel is filled in. Scroll down (mouse wheel or scrollbar) to see all of it. |
| 8 | Click **Reset** to clear everything, or **Exit** to close the program. |

## 2. Inputs

| Field | What to enter | Valid format and constraints |
|---|---|---|
| Number of processes | How many processes the system has | Whole number from **1 to 20** |
| Number of resource types | How many different resources exist (R1, R2, ...) | Whole number from **1 to 10** |
| Total System Instances (R1...Rn) | Total instances of each resource in the whole system | Whole number, **0 or higher**. One box per resource. |
| Max Matrix (P0...Pn x R1...Rn) | The most of each resource a process may ever request | Whole number, **0 or higher**. Every cell must be filled. |
| Allocation Matrix (P0...Pn x R1...Rn) | What each process currently holds | Whole number, **0 or higher**. Each cell must be **<= the matching Max cell**. |

Additional rules checked when you click **Run Simulation**:

- No field may be blank.
- No negative numbers, letters, symbols or decimals (`2.5`) are accepted.
- For every resource, the sum of its Allocation column must be **<= its Total** (otherwise "Over-allocation" is reported).
- Tables must be generated first, otherwise a "Missing Input" warning appears.

Buttons: **Generate Tables** (builds the input grids), **Run Simulation** (runs the algorithm), **Reset** (sets every number back to 0 and clears results; enter the process/resource counts again and click Generate Tables to start a new run), **Exit** (closes the app).

Notes:

- A process whose Need is larger than the total supply of a resource can never finish, so such an input produces an UNSAFE result rather than an error.
- Generating tables again replaces the previous grids and discards entered values.

## 3. Output Interpretation

The Results panel has these parts, shown here for the classic example (5 processes, 3 resources, Total = 10 5 7):

![Safe state output](screenshots/TC01_safe_state.png)

**System status banner** - green `SYSTEM STATUS: SAFE STATE` or red `SYSTEM STATUS: UNSAFE STATE`.

**Phase 1: Baseline Table**

| Process | Max | Allocation | Need |
|---|---|---|---|
| P0 | 7 5 3 | 0 1 0 | 7 4 3 |
| P1 | 3 2 2 | 2 0 0 | 1 2 2 |
| P2 | 9 0 2 | 3 0 2 | 6 0 0 |
| P3 | 2 2 2 | 2 1 1 | 0 1 1 |
| P4 | 4 3 3 | 0 0 2 | 4 3 1 |

`Need = Max - Allocation`: what each process may still ask for.

**Available Vector Calculation**

```
Total Resources = (10, 5, 7)
Total Allocated = (7, 2, 5)
Available = (10, 5, 7) - (7, 2, 5) = (3, 3, 2)
```

`Available = Total - Total Allocated`: instances currently free in the system. This is the starting `Work` vector.

**Phase 2: Work Comparisons (Need <= Work)**

Every check the algorithm makes, including the ones that fail:

| Pass | Process | Need | Work | Need <= Work? | Action |
|---|---|---|---|---|---|
| 1 | P0 | 7 4 3 | 3 3 2 | No | Skip |
| 1 | P1 | 1 2 2 | 3 3 2 | Yes | Run and release |
| 2 | P0 | 7 4 3 | 5 3 2 | No | Skip |
| 2 | P2 | 6 0 0 | 5 3 2 | No | Skip |
| 2 | P3 | 0 1 1 | 5 3 2 | Yes | Run and release |
| 3 | P0 | 7 4 3 | 7 4 3 | Yes | Run and release |
| 4 | P2 | 6 0 0 | 7 5 3 | Yes | Run and release |
| 5 | P4 | 4 3 1 | 10 5 5 | Yes | Run and release |

- **Pass** - one pass picks one process to run. The scan restarts from P0 each pass.
- **Need** and **Work** - the two vectors being compared. Need <= Work must be true in **every** resource.
- **Need <= Work?** - `Yes` if the process can finish with the free resources, otherwise `No`.
- **Action** - `Run and release` (the process finishes and returns its resources) or `Skip` (move on to the next process).

In an unsafe state the last pass ends with only `No` rows: no remaining process can run, which is what proves the system is unsafe.

**Phase 3: Safety Check**

| Step | Process | Need | Work | New Work | Finish |
|---|---|---|---|---|---|
| 1 | P1 | 1 2 2 | 3 3 2 | 5 3 2 | False True False False False |
| 2 | P3 | 0 1 1 | 5 3 2 | 7 4 3 | False True False True False |
| 3 | P0 | 7 4 3 | 7 4 3 | 7 5 3 | True True False True False |
| 4 | P2 | 6 0 0 | 7 5 3 | 10 5 5 | True True True True False |
| 5 | P4 | 4 3 1 | 10 5 5 | 10 5 7 | True True True True True |

Each row is one process that was able to finish:

- **Need** - what the chosen process still requires. It must be <= **Work** in every resource.
- **Work** - free instances before the process runs.
- **New Work** - `Work + Allocation` of that process, because it releases everything it holds when it finishes.
- **Finish** - the finished flags for P0, P1, P2... in order, after this step. Widen the window if the column is cut off.

The algorithm scans from P0 each round and takes the first unfinished process whose Need fits in Work.

**Final line**

- Safe: `Safe Sequence: P1 → P3 → P0 → P2 → P4`. Every process can finish in this order, so no deadlock can occur. A system can have several valid sequences; this program reports the first one it finds.
- Unsafe: `No complete safe sequence exists.` followed by `Unfinished Processes: ...`. At some step no remaining process could have its Need satisfied, so a deadlock could occur. The Safety Check table lists only the processes that did manage to finish (it may be empty).

Unsafe example (3 processes, 2 resources, Total = 5 3):

![Unsafe state output](screenshots/TC02_unsafe_state.png)

Available is `(0, 0)`. Only P2 (Need `0 0`) can finish, which frees `1 1`, but P0 needs `2 1` and P1 needs `1 2`, so both stay unfinished.

**Error and warning pop-ups**

| Pop-up | Meaning | Fix |
|---|---|---|
| `... cannot be empty.` | A field is blank | Fill it in (use 0 if none) |
| `... cannot be negative.` | A value is below 0 | Enter 0 or higher |
| `... must contain whole numbers only.` | Letters, symbols or decimals entered | Enter a whole number |
| `Invalid allocation in Px, Ry. Allocation (a) cannot exceed Max (m).` | A process holds more than its maximum | Lower Allocation or raise Max |
| `Over-allocation in Resource Ry.` | Allocated instances exceed the total | Raise Total or lower Allocation |
| `Maximum limit: 20 processes and 10 resource types.` | Setup values too large | Use 20 / 10 or fewer |
| `Please enter at least 1 process and 1 resource type.` | A setup value is 0 | Enter 1 or higher |
| `Please generate the tables before running the simulation.` | Run clicked before Generate Tables | Click Generate Tables first |
