import tkinter as tk
from tkinter import ttk, messagebox


def validate_number(value, name):
    value = value.strip()

    if not value:
        raise ValueError(f"{name} cannot be empty.\nPlease enter a value.")

    try:
        number = int(value)
    except ValueError:
        raise ValueError(f"{name} must contain whole numbers only.")

    if number < 0:
        raise ValueError(f"{name} cannot be negative.\nPlease enter zero or a positive number.")

    return number


def run_bankers_algorithm(processes, resources, total, maximum, allocation):

    if processes == 0:
        raise ValueError("At least one process is needed.")

    if resources == 0:
        raise ValueError("At least one resource type is needed.")

    need = []

    for p in range(processes):
        row = []

        for r in range(resources):
            value = maximum[p][r] - allocation[p][r]

            if value < 0:
                raise ValueError(
                    f"Invalid allocation in P{p}, R{r + 1}.\n"
                    f"Allocation ({allocation[p][r]}) cannot exceed "
                    f"Max ({maximum[p][r]})."
                )

            row.append(value)

        need.append(row)

    allocated = [
        sum(allocation[p][r] for p in range(processes))
        for r in range(resources)
    ]

    available = [
        total[r] - allocated[r]
        for r in range(resources)
    ]

    for r in range(resources):
        if available[r] < 0:
            raise ValueError(
                f"Over-allocation in Resource R{r + 1}.\n"
                f"Total allocated: {allocated[r]}\n"
                f"Total resources: {total[r]}\n"
                "Allocated resources cannot exceed the total supply."
            )

    work = available.copy()
    finish = [False] * processes
    sequence = []
    trace = []
    checks = []

    while len(sequence) < processes:

        found = False
        pass_number = len(sequence) + 1

        for p in range(processes):

            if finish[p]:
                continue

            fits = all(need[p][r] <= work[r] for r in range(resources))

            checks.append({
                "pass": pass_number,
                "process": f"P{p}",
                "need": need[p],
                "work": work.copy(),
                "fits": fits
            })

            if fits:

                old_work = work.copy()

                work = [
                    work[r] + allocation[p][r]
                    for r in range(resources)
                ]

                finish[p] = True
                sequence.append(p)

                trace.append({
                    "step": len(sequence),
                    "process": f"P{p}",
                    "need": need[p],
                    "work": old_work,
                    "new_work": work.copy(),
                    "finish": finish.copy()
                })

                found = True
                break

        if not found:
            break

    return {
        "maximum": maximum,
        "allocation": allocation,
        "need": need,
        "total": total,
        "allocated": allocated,
        "available": available,
        "sequence": sequence,
        "finish": finish,
        "trace": trace,
        "checks": checks,
        "safe": len(sequence) == processes
    }


class BankersSimulator:

    def __init__(self, root):
        self.root = root
        self.root.title("Banker's Algorithm Simulator")
        self.root.geometry("1050x850")
        self.root.minsize(850, 650)
        self.root.configure(bg="#F1F5F9")

        self.process_count = 0
        self.resource_count = 0

        self.max_entries = []
        self.allocation_entries = []
        self.total_entries = []

        self.setup_style()
        self.create_interface()

    def setup_style(self):
        style = ttk.Style()
        style.theme_use("clam")

        style.configure("TFrame", background="#F1F5F9")
        style.configure(
            "TLabelframe",
            background="white",
            bordercolor="#CBD5E1"
        )
        style.configure(
            "TLabelframe.Label",
            background="white",
            foreground="#1E293B",
            font=("Segoe UI", 10, "bold")
        )
        style.configure(
            "TLabel",
            background="white",
            foreground="#334155",
            font=("Segoe UI", 9)
        )
        style.configure(
            "TEntry",
            padding=5
        )
        style.configure(
            "Treeview",
            rowheight=28,
            font=("Segoe UI", 9),
            background="white",
            fieldbackground="white"
        )
        style.configure(
            "Treeview.Heading",
            font=("Segoe UI", 9, "bold"),
            background="#E2E8F0"
        )

    def make_button(self, parent, text, command, color):
        return tk.Button(
            parent,
            text=text,
            command=command,
            bg=color,
            fg="white",
            activebackground=color,
            activeforeground="white",
            font=("Segoe UI", 9, "bold"),
            relief="flat",
            cursor="hand2",
            padx=13,
            pady=7
        )

    def create_interface(self):

        container = ttk.Frame(self.root)
        container.pack(fill="both", expand=True)

        canvas = tk.Canvas(
            container,
            bg="#F1F5F9",
            highlightthickness=0
        )

        scrollbar = ttk.Scrollbar(
            container,
            orient="vertical",
            command=canvas.yview
        )

        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        canvas.configure(yscrollcommand=scrollbar.set)

        self.main = ttk.Frame(canvas, padding=18)

        window = canvas.create_window(
            (0, 0),
            window=self.main,
            anchor="nw"
        )

        self.main.bind(
            "<Configure>",
            lambda e: canvas.configure(
                scrollregion=canvas.bbox("all")
            )
        )

        canvas.bind(
            "<Configure>",
            lambda e: canvas.itemconfigure(window, width=e.width)
        )

        self.root.bind_all(
            "<MouseWheel>",
            lambda e: canvas.yview_scroll(
                int(-e.delta / 120), "units"
            )
        )

        tk.Label(
            self.main,
            text="Banker's Algorithm Simulator",
            font=("Segoe UI", 21, "bold"),
            fg="#0F172A",
            bg="#F1F5F9"
        ).pack(anchor="w")

        tk.Label(
            self.main,
            text="Deadlock Avoidance and Safe State Detection",
            font=("Segoe UI", 10),
            fg="#64748B",
            bg="#F1F5F9"
        ).pack(anchor="w", pady=(3, 15))

        setup = ttk.Frame(self.main)
        setup.pack(fill="x", pady=5)

        setup.columnconfigure((0, 1), weight=1)

        self.setup_frame = ttk.LabelFrame(
            setup, text="System Setup", padding=12
        )
        self.setup_frame.grid(row=0, column=0, sticky="nsew", padx=(0, 7))

        self.total_frame = ttk.LabelFrame(
            setup, text="Total System Instances", padding=12
        )
        self.total_frame.grid(row=0, column=1, sticky="nsew", padx=(7, 0))

        self.process_var = tk.StringVar(value="5")
        self.resource_var = tk.StringVar(value="3")

        for i, (label, variable) in enumerate([
            ("Number of processes:", self.process_var),
            ("Number of resource types:", self.resource_var)
        ]):
            ttk.Label(self.setup_frame, text=label).grid(
                row=i, column=0, sticky="w", pady=5
            )
            ttk.Entry(
                self.setup_frame,
                textvariable=variable,
                width=10
            ).grid(row=i, column=1, padx=8)

        self.make_button(
            self.setup_frame,
            "Generate Tables",
            self.generate_tables,
            "#2563EB"
        ).grid(row=2, column=0, sticky="w", pady=8)

        self.total_inner = ttk.Frame(self.total_frame)
        self.total_inner.pack(anchor="w")

        self.matrix_frame = ttk.LabelFrame(
            self.main, text="Matrices", padding=12
        )
        self.matrix_frame.pack(fill="x", pady=12)

        self.max_frame = ttk.LabelFrame(
            self.matrix_frame, text="Max Matrix", padding=10
        )
        self.max_frame.grid(row=0, column=0, sticky="nw", padx=5)

        self.alloc_frame = ttk.LabelFrame(
            self.matrix_frame, text="Allocation Matrix", padding=10
        )
        self.alloc_frame.grid(row=0, column=1, sticky="nw", padx=5)

        self.max_inner = ttk.Frame(self.max_frame)
        self.max_inner.pack(anchor="w")

        self.alloc_inner = ttk.Frame(self.alloc_frame)
        self.alloc_inner.pack(anchor="w")

        buttons = ttk.Frame(self.main)
        buttons.pack(fill="x", pady=5)

        self.make_button(
            buttons, "Run Simulation",
            self.run_simulation, "#2563EB"
        ).pack(side="left", padx=3)

        self.make_button(
            buttons, "Reset",
            self.reset, "#64748B"
        ).pack(side="left", padx=3)

        self.make_button(
            buttons, "Exit",
            self.root.destroy, "#DC2626"
        ).pack(side="left", padx=3)

        self.results = ttk.LabelFrame(
            self.main, text="Results", padding=12
        )
        self.results.pack(fill="both", expand=True, pady=12)

        self.status = tk.Label(
            self.results,
            text="Waiting for simulation...",
            font=("Segoe UI", 10, "bold"),
            fg="#64748B",
            bg="white",
            anchor="w"
        )
        self.status.pack(fill="x", pady=5)

        self.baseline = self.create_table(
            self.results,
            "Phase 1: Baseline Table",
            ["Process", "Max", "Allocation", "Need"]
        )

        ttk.Label(
            self.results,
            text="Available Vector Calculation",
            font=("Segoe UI", 10, "bold")
        ).pack(anchor="w", pady=(12, 5))

        self.calculation = tk.Label(
            self.results,
            text="Total Allocated = -\nAvailable = -",
            bg="white",
            fg="#334155",
            font=("Consolas", 9),
            justify="left",
            anchor="w",
            padx=10,
            pady=10
        )
        self.calculation.pack(fill="x")

        self.compare = self.create_table(
            self.results,
            "Phase 2: Work Comparisons (Need <= Work)",
            ["Pass", "Process", "Need", "Work", "Need <= Work?", "Action"]
        )

        self.safety = self.create_table(
            self.results,
            "Phase 3: Safety Check",
            ["Step", "Process", "Need", "Work", "New Work", "Finish"]
        )

        self.final = tk.Label(
            self.results,
            text="Safe Sequence: -",
            font=("Segoe UI", 11, "bold"),
            bg="white",
            fg="#334155",
            anchor="w",
            padx=10,
            pady=12
        )
        self.final.pack(fill="x", pady=8)

    def create_table(self, parent, title, columns):

        ttk.Label(
            parent,
            text=title,
            font=("Segoe UI", 10, "bold")
        ).pack(anchor="w", pady=(8, 5))

        table = ttk.Treeview(
            parent,
            columns=columns,
            show="headings",
            height=5
        )

        for column in columns:
            table.heading(column, text=column)
            table.column(column, width=140, anchor="center")

        table.pack(fill="x", expand=True)

        return table

    def generate_tables(self):

        try:
            p = validate_number(
                self.process_var.get(), "Number of processes"
            )
            r = validate_number(
                self.resource_var.get(), "Number of resource types"
            )

            if p == 0 or r == 0:
                raise ValueError(
                    "Please enter at least 1 process and 1 resource type."
                )

            if p > 20 or r > 10:
                raise ValueError(
                    "Maximum limit: 20 processes and 10 resource types."
                )

        except ValueError as error:
            messagebox.showerror("Input Error", str(error))
            return

        self.process_count = p
        self.resource_count = r

        for frame in (
            self.total_inner, self.max_inner, self.alloc_inner
        ):
            for widget in frame.winfo_children():
                widget.destroy()

        self.total_entries = []
        self.max_entries = []
        self.allocation_entries = []

        for r in range(self.resource_count):
            ttk.Label(
                self.total_inner, text=f"R{r+1}"
            ).grid(row=0, column=r, padx=5)

            entry = ttk.Entry(
                self.total_inner, width=6, justify="center"
            )
            entry.grid(row=1, column=r, padx=5, pady=5)
            entry.insert(0, "0")
            self.total_entries.append(entry)

        for frame in (self.max_inner, self.alloc_inner):
            ttk.Label(frame, text="Process").grid(row=0, column=0)

            for r in range(self.resource_count):
                ttk.Label(frame, text=f"R{r+1}").grid(
                    row=0, column=r+1, padx=5
                )

        for p in range(self.process_count):

            ttk.Label(self.max_inner, text=f"P{p}").grid(
                row=p+1, column=0, padx=5
            )
            ttk.Label(self.alloc_inner, text=f"P{p}").grid(
                row=p+1, column=0, padx=5
            )

            max_row = []
            alloc_row = []

            for r in range(self.resource_count):

                for frame, row_list in (
                    (self.max_inner, max_row),
                    (self.alloc_inner, alloc_row)
                ):
                    entry = ttk.Entry(
                        frame, width=6, justify="center"
                    )
                    entry.grid(row=p+1, column=r+1, padx=4, pady=3)
                    entry.insert(0, "0")
                    row_list.append(entry)

            self.max_entries.append(max_row)
            self.allocation_entries.append(alloc_row)

        messagebox.showinfo(
            "Success", "Tables generated successfully!\nEnter your values."
        )

    def get_values(self, entries, name):

        result = []

        for p, row in enumerate(entries):
            values = []

            for r, entry in enumerate(row):
                values.append(
                    validate_number(entry.get(), f"{name} - P{p}, R{r+1}")
                )

            result.append(values)

        return result

    def run_simulation(self):

        if not self.process_count or not self.resource_count:
            messagebox.showwarning(
                "Missing Input",
                "Please generate the tables before running the simulation."
            )
            return

        try:

            total = [
                validate_number(e.get(), f"Total Resources - R{i+1}")
                for i, e in enumerate(self.total_entries)
            ]

            maximum = self.get_values(
                self.max_entries, "Max Matrix"
            )

            allocation = self.get_values(
                self.allocation_entries, "Allocation Matrix"
            )

            result = run_bankers_algorithm(
                self.process_count,
                self.resource_count,
                total,
                maximum,
                allocation
            )

            for table in (self.baseline, self.compare, self.safety):
                table.delete(*table.get_children())

            for p in range(self.process_count):
                self.baseline.insert(
                    "", "end",
                    values=(
                        f"P{p}",
                        result["maximum"][p],
                        result["allocation"][p],
                        result["need"][p]
                    )
                )

            self.calculation.config(
                text=(
                    f"Total Resources = {tuple(result['total'])}\n"
                    f"Total Allocated = {tuple(result['allocated'])}\n"
                    f"Available = {tuple(result['total'])} - "
                    f"{tuple(result['allocated'])} = "
                    f"{tuple(result['available'])}"
                )
            )

            for item in result["checks"]:
                self.compare.insert(
                    "", "end",
                    values=(
                        item["pass"],
                        item["process"],
                        item["need"],
                        item["work"],
                        "Yes" if item["fits"] else "No",
                        "Run and release" if item["fits"] else "Skip"
                    )
                )

            self.compare.configure(
                height=max(len(result["checks"]), 3)
            )

            for item in result["trace"]:
                self.safety.insert(
                    "", "end",
                    values=(
                        item["step"],
                        item["process"],
                        item["need"],
                        item["work"],
                        item["new_work"],
                        item["finish"]
                    )
                )

            if result["safe"]:

                sequence = " → ".join(
                    f"P{p}" for p in result["sequence"]
                )

                self.status.config(
                    text="SYSTEM STATUS: SAFE STATE",
                    fg="#15803D"
                )

                self.final.config(
                    text=f"Safe Sequence: {sequence}",
                    fg="#15803D"
                )

            else:

                unfinished = [
                    f"P{p}" for p, done in enumerate(result["finish"])
                    if not done
                ]

                self.status.config(
                    text="SYSTEM STATUS: UNSAFE STATE",
                    fg="#DC2626"
                )

                self.final.config(
                    text=(
                        "No complete safe sequence exists.\n"
                        f"Unfinished Processes: {', '.join(unfinished)}"
                    ),
                    fg="#DC2626"
                )

        except ValueError as error:
            messagebox.showerror("Input Error", str(error))

    def reset(self):

        self.process_var.set("0")
        self.resource_var.set("0")

        for entries in (
            self.total_entries,
            *self.max_entries,
            *self.allocation_entries
        ):
            for entry in entries:
                entry.delete(0, tk.END)
                entry.insert(0, "0")

        self.baseline.delete(*self.baseline.get_children())
        self.compare.delete(*self.compare.get_children())
        self.compare.configure(height=5)
        self.safety.delete(*self.safety.get_children())

        self.calculation.config(
            text="Total Allocated = -\nAvailable = -"
        )

        self.status.config(
            text="Waiting for simulation...",
            fg="#64748B"
        )

        self.final.config(
            text="Safe Sequence: -",
            fg="#334155"
        )

        self.process_count = 0
        self.resource_count = 0

        messagebox.showinfo(
            "Reset Successful",
            "All numerical values have been reset to zero."
        )


if __name__ == "__main__":
    root = tk.Tk()
    app = BankersSimulator(root)
    root.mainloop()
