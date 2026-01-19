import tkinter as tk
from tkinter import ttk, messagebox
from model import Process
from algorithms import Scheduler

class SchedulerSimulator:
    def __init__(self, root):
        self.scheduler = Scheduler()
        self.root = root
        self.root.title("CPU Scheduler Simulator")
        self.root.geometry("900x700")
        self.root.configure(bg="#1e293b")

        self.processes = []
        
        self.setup_styles()
        self.create_input_frame()
        self.create_control_frame()
        self.create_gantt_chart_frame()
        self.create_stats_frame()

    def setup_styles(self):
        style = ttk.Style()
        style.theme_use('clam')
        
        style.configure("TFrame", background="#1e293b")
        style.configure("TLabel", background="#1e293b", foreground="#e2e8f0", font=("Helvetica", 10))
        style.configure("Header.TLabel", font=("Helvetica", 12, "bold"), foreground="#22d3ee")
        style.configure("TButton", background="#2563eb", foreground="white", borderwidth=0)
        style.map("TButton", background=[('active', '#1d4ed8')])
        
        style.configure("Treeview", 
                        background="#334155", 
                        foreground="white", 
                        fieldbackground="#334155",
                        borderwidth=0)
        style.configure("Treeview.Heading", background="#475569", foreground="white", font=("Helvetica", 10, "bold"))
        style.map("Treeview", background=[('selected', '#2563eb')])

    def create_input_frame(self):
        frame = ttk.Frame(self.root, padding=20)
        frame.pack(fill="x")

        ttk.Label(frame, text="Add Process", style="Header.TLabel").grid(row=0, column=0, sticky="w", pady=(0, 10))
        
        ttk.Label(frame, text="Arrival Time:").grid(row=1, column=0, padx=5)
        self.entry_arrival = ttk.Entry(frame, width=10)
        self.entry_arrival.grid(row=1, column=1, padx=5)

        ttk.Label(frame, text="Burst Time:").grid(row=1, column=2, padx=5)
        self.entry_burst = ttk.Entry(frame, width=10)
        self.entry_burst.grid(row=1, column=3, padx=5)

        btn_add = tk.Button(frame, text="+ Add Process", bg="#22d3ee", fg="#0f172a", font=("Helvetica", 9, "bold"),
                            command=self.add_process, relief="flat", padx=15)
        btn_add.grid(row=1, column=4, padx=20)
        
        btn_clear = tk.Button(frame, text="Reset", bg="#ef4444", fg="white", 
                              command=self.clear_data, relief="flat")
        btn_clear.grid(row=1, column=5, padx=5)

    def create_control_frame(self):
        frame = ttk.Frame(self.root, padding=20)
        frame.pack(fill="x")

        ttk.Label(frame, text="Configuration", style="Header.TLabel").grid(row=0, column=0, sticky="w", pady=(0, 10))

        ttk.Label(frame, text="Algorithm:").grid(row=1, column=0, padx=5)
        self.algo_var = tk.StringVar(value="FCFS")
        self.combo_algo = ttk.Combobox(frame, textvariable=self.algo_var, state="readonly", 
                                       values=["FCFS", "SJF (Non-Preemptive)", "Round Robin"])
        self.combo_algo.grid(row=1, column=1, padx=5)
        self.combo_algo.bind("<<ComboboxSelected>>", self.toggle_quantum)

        self.lbl_quantum = ttk.Label(frame, text="Time Quantum:")
        self.entry_quantum = ttk.Entry(frame, width=10)
        
        btn_run = tk.Button(frame, text="▶ Run Simulation", bg="#22c55e", fg="white", font=("Helvetica", 10, "bold"),
                            command=self.run_simulation, relief="flat", padx=20, pady=5)
        btn_run.grid(row=1, column=4, padx=50)

    def create_gantt_chart_frame(self):
        frame = ttk.Frame(self.root, padding=20)
        frame.pack(fill="both", expand=True)

        ttk.Label(frame, text="Gantt Chart Visualization", style="Header.TLabel").pack(anchor="w")
        
        self.canvas = tk.Canvas(frame, bg="#0f172a", height=120, highlightthickness=0)
        self.canvas.pack(fill="x", pady=10)

    def create_stats_frame(self):
        frame = ttk.Frame(self.root, padding=20)
        frame.pack(fill="both", expand=True)

        ttk.Label(frame, text="Process Statistics", style="Header.TLabel").pack(anchor="w", pady=(0,10))

        cols = ("PID", "Arrival", "Burst", "Completion", "Turnaround", "Waiting")
        self.tree = ttk.Treeview(frame, columns=cols, show="headings", height=8)
        
        for col in cols:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=100, anchor="center")
            
        self.tree.pack(fill="both", expand=True)

    def toggle_quantum(self, event):
        if self.algo_var.get() == "Round Robin":
            self.lbl_quantum.grid(row=1, column=2, padx=5)
            self.entry_quantum.grid(row=1, column=3, padx=5)
        else:
            self.lbl_quantum.grid_forget()
            self.entry_quantum.grid_forget()

    def add_process(self):
        try:
            arrival = int(self.entry_arrival.get())
            burst = int(self.entry_burst.get())
            pid = f"P{len(self.processes) + 1}"
            
            self.processes.append(Process(pid, arrival, burst))
            self.refresh_table_input_only()
            
            self.entry_arrival.delete(0, tk.END)
            self.entry_burst.delete(0, tk.END)
        except ValueError:
            messagebox.showerror("Error", "Please enter valid integers for Time.")

    def clear_data(self):
        self.processes = []
        self.canvas.delete("all")
        self.refresh_table_input_only()

    def refresh_table_input_only(self):
        for item in self.tree.get_children():
            self.tree.delete(item)
        for p in self.processes:
            self.tree.insert("", "end", values=(p.pid, p.arrival, p.burst, "-", "-", "-"))

    def draw_gantt(self, timeline, total_time):
        self.canvas.delete("all")
        if not timeline: return

        cw = self.canvas.winfo_width()
        ch = self.canvas.winfo_height()
        
        scale = (cw - 40) / total_time if total_time > 0 else 1
        start_x = 20
        bar_y = 40
        bar_h = 40

        colors = ["#3b82f6", "#06b6d4", "#8b5cf6", "#ec4899", "#10b981", "#f59e0b"]

        for idx, item in enumerate(timeline):
            pid, start, end = item
            
            x1 = start_x + (start * scale)
            x2 = start_x + (end * scale)
            
            color = colors[int(pid[1:]) % len(colors)]
            
            self.canvas.create_rectangle(x1, bar_y, x2, bar_y + bar_h, fill=color, outline="white")
            
            mid_x = (x1 + x2) / 2
            self.canvas.create_text(mid_x, bar_y + bar_h/2, text=pid, fill="white", font=("Helvetica", 9, "bold"))
            
            self.canvas.create_text(x1, bar_y + bar_h + 15, text=str(start), fill="#94a3b8", font=("Helvetica", 8))
        
        last_time = timeline[-1][2]
        final_x = start_x + (last_time * scale)
        self.canvas.create_text(final_x, bar_y + bar_h + 15, text=str(last_time), fill="#94a3b8", font=("Helvetica", 8))

    def run_simulation(self):
        if not self.processes:
            messagebox.showwarning("Warning", "No processes added!")
            return

        sim_procs = [Process(p.pid, p.arrival, p.burst) for p in self.processes]
        
        algo = self.algo_var.get()
        timeline = []
        
        if algo == "FCFS":
            timeline = self.scheduler.solve_fcfs(sim_procs)
        elif algo == "SJF (Non-Preemptive)":
            timeline = self.scheduler.solve_sjf(sim_procs)
        elif algo == "Round Robin":
            try:
                q = int(self.entry_quantum.get())
                timeline = self.scheduler.solve_rr(sim_procs, q)
            except ValueError:
                messagebox.showerror("Error", "Please enter a valid Quantum integer.")
                return

        total_time = timeline[-1][2] if timeline else 0
        self.draw_gantt(timeline, total_time)
        self.update_stats_table(sim_procs)

    def update_stats_table(self, processed_list):
        for item in self.tree.get_children():
            self.tree.delete(item)
            
        avg_wait = 0
        avg_turn = 0
        
        processed_list.sort(key=lambda x: int(x.pid[1:]))

        for p in processed_list:
            self.tree.insert("", "end", values=(p.pid, p.arrival, p.burst, 
                                                p.completion, p.turnaround, p.waiting))
            avg_wait += p.waiting
            avg_turn += p.turnaround
            
        if processed_list:
            avg_wait /= len(processed_list)
            avg_turn /= len(processed_list)
            self.tree.insert("", "end", values=("AVG", "-", "-", "-", f"{avg_turn:.2f}", f"{avg_wait:.2f}"), tags=('avg',))
            self.tree.tag_configure('avg', background="#0f172a", foreground="#22d3ee", font=("Helvetica", 10, "bold"))