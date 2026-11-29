## Group 1 (BSIT- 1211)
Leader:Jushley
Members:
-Gian
-Jared
-king lorence

# Banker's Algorithm Simulator
<img width="1063" height="851" alt="{4EFA9FE6-8B85-45C0-A6C6-9FF6B2598D72}" src="https://github.com/user-attachments/assets/66d3ea64-bb35-40cf-b525-ba7c0600f786" />


## Project Description

The Banker's Algorithm Simulator is a Python-based desktop application developed using Tkinter. It demonstrates the Banker's Algorithm, a deadlock avoidance algorithm used in operating systems to determine whether a system is in a safe or unsafe state. The simulator allows users to enter the number of processes, resource types, total system resources, maximum resource demands, and current resource allocations. It then calculates the Need Matrix and Available Vector and performs a safety check to determine whether all processes can complete successfully.

## Project Objective

The main objective of this project is to demonstrate how the Banker's Algorithm works in operating systems through an interactive graphical application. It helps users understand resource allocation, deadlock avoidance, Need Matrix computation, Available Vector calculation, and safe state detection.

## Features

System Configuration – Allows users to specify the number of processes and resource types.

Dynamic Matrix Generation – Automatically generates the Max Matrix and Allocation Matrix based on the user's configuration.

Need Matrix Calculation – Calculates the remaining resources needed by each process.

Available Vector Calculation – Determines the resources currently available in the system.

Safety Algorithm – Checks whether the system is in a safe or unsafe state.

Safe Sequence Detection – Displays a valid sequence of processes when the system is safe.

Input Validation – Prevents invalid entries such as blank values, negative numbers, and non-numeric inputs.

Reset Function – Clears the entered values and simulation results.

 User-Friendly Interface – Provides a graphical interface with tables and simulation results.

## Technologies Used

-Python – Main programming language used for the application.

-Tkinter – Used to create the graphical user interface.

-ttk (Themed Tkinter Widgets) – Used for tables, frames, labels, and input fields.

-System Requirements

-Python 3.x

-Tkinter

-A computer running Windows, macOS, or Linux with Python support.

## How to Run the Program

1. Make sure Python 3 is installed on your computer.

2. Download or clone this repository.

3. Open the project folder.

4. Run the following command in your terminal:

python bankers_algorithm.py

The Banker's Algorithm Simulator window will appear.

## How to Use the Simulator

1. Enter the number of processes and resource types.

2. Click Generate Tables to create the required input fields.

3. Enter the total number of instances for each resource type.

4. Fill in the values in the Max Matrix and Allocation Matrix.

5. Click Run Simulation to execute the Banker's Algorithm.

6. Review the Need Matrix, Available Vector, and Safety Check results.

7. Check the final system status to determine whether the system is safe or unsafe.

8. Click Reset to clear the values and start a new simulation.

## Input Validation

The simulator checks the user's inputs to ensure that valid values are entered before running the algorithm. It does not accept blank fields, negative numbers, or non-numeric values. The system also requires at least one process and one resource type, with a maximum limit of 20 processes and 10 resource types. Additionally, the allocation of a process must not exceed its maximum demand, and the total allocated resources must not exceed the total system resources.

