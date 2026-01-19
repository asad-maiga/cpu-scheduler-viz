import tkinter as tk
from gui import SchedulerSimulator

if __name__ == "__main__":
    root = tk.Tk()
    app = SchedulerSimulator(root)
    root.mainloop()