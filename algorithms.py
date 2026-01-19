import collections

class Scheduler:
    def solve_fcfs(self, procs):
        procs.sort(key=lambda x: x.arrival)
        timeline = []
        current_time = 0
        for p in procs:
            if current_time < p.arrival: current_time = p.arrival
            start = current_time
            end = current_time + p.burst
            timeline.append((p.pid, start, end))
            p.completion = end
            p.turnaround = p.completion - p.arrival
            p.waiting = p.turnaround - p.burst
            current_time = end
        return timeline

    def solve_sjf(self, procs):
        n = len(procs)
        completed = 0
        current_time = 0
        timeline = []
        is_completed = [False] * n
        procs.sort(key=lambda x: x.arrival)
        
        while completed < n:
            idx = -1
            min_burst = float('inf')
            for i in range(n):
                if procs[i].arrival <= current_time and not is_completed[i]:
                    if procs[i].burst < min_burst:
                        min_burst = procs[i].burst
                        idx = i
            if idx != -1:
                p = procs[idx]
                start = current_time
                end = current_time + p.burst
                timeline.append((p.pid, start, end))
                p.completion = end
                p.turnaround = p.completion - p.arrival
                p.waiting = p.turnaround - p.burst
                is_completed[idx] = True
                completed += 1
                current_time = end
            else:
                next_arrival = float('inf')
                for i in range(n):
                    if not is_completed[i]:
                        next_arrival = min(next_arrival, procs[i].arrival)
                current_time = next_arrival
        return timeline

    def solve_rr(self, procs, quantum):
        queue = collections.deque()
        timeline = []
        procs.sort(key=lambda x: x.arrival)
        remaining_burst = {p.pid: p.burst for p in procs}
        current_time = procs[0].arrival
        queue.append(procs[0])
        idx = 1
        n = len(procs)
        
        while queue:
            p = queue.popleft()
            start = current_time
            exec_time = min(quantum, remaining_burst[p.pid])
            remaining_burst[p.pid] -= exec_time
            current_time += exec_time
            timeline.append((p.pid, start, current_time))
            
            while idx < n and procs[idx].arrival <= current_time:
                queue.append(procs[idx])
                idx += 1
            if remaining_burst[p.pid] > 0:
                queue.append(p)
            else:
                p.completion = current_time
                p.turnaround = p.completion - p.arrival
                p.waiting = p.turnaround - p.burst
        return timeline