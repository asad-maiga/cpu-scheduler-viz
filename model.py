class Process:
    def __init__(self, pid, arrival, burst):
        self.pid = pid
        self.arrival = int(arrival)
        self.burst = int(burst)
        self.completion = 0
        self.waiting = 0
        self.turnaround = 0