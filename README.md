# CPU Scheduler Simulator

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![Tkinter](https://img.shields.io/badge/GUI-Tkinter-yellow)
![License](https://img.shields.io/badge/License-MIT-green)

A visual simulation tool for understanding CPU scheduling algorithms. This project visualizes how the OS kernel manages process execution using **First Come First Serve (FCFS)**, **Shortest Job First (SJF)**, and **Round Robin (RR)** algorithms.

<p align="center">
  <img src="screenshot.png" alt="App Screenshot" width="600"/>
</p>

## 🚀 Features

* **Interactive Input:** Add processes dynamically with custom Arrival and Burst times.
* **Real-time Visualization:** Colorful Gantt Chart generation to visualize CPU time slices.
* **Statistics Engine:** Automatic calculation of:
    * Completion Time
    * Turnaround Time
    * Waiting Time
    * Average Metrics
* **Modular Architecture:** Separation of Logic (Algorithms) and View (Tkinter).

## 🛠 Installation

1.  Clone the repository:
    ```bash
    git clone [https://github.com/asad-maiga/cpu-scheduler-viz.git](https://github.com/asad-maiga/cpu-scheduler-viz.git)
    ```
2.  Navigate to the directory:
    ```bash
    cd cpu-scheduler-viz
    ```
3.  Run the application:
    ```bash
    python main.py
    ```

## 🧠 Algorithms Implemented

| Algorithm | Type | Description |
| :--- | :--- | :--- |
| **FCFS** | Non-Preemptive | Executes processes in the exact order they arrive. Simple but suffers from the "Convoy Effect". |
| **SJF** | Non-Preemptive | Selects the waiting process with the smallest execution time. Optimal for reducing average waiting time. |
| **Round Robin** | Preemptive | Each process gets a fixed time slot (Quantum). Designed for time-sharing systems. |