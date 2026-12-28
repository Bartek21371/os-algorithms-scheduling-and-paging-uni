# Template of single process

from dataclasses import dataclass, field

@dataclass
class Process:
    pid: int
    arrival_time: float
    burst_time: float
    remaining_time: float = field(init=False)
    completion_time: float | None = None
    turnaround_time: float | None = None
    waiting_time: float | None = None

    # Autosetting remaining time for keep still 3 params to input
    def __post_init__(self):
        self.remaining_time = self.burst_time

    # Helper function to save completion time and calculate turnaround time, waiting time
    def finish(self, current_time: float):
        self.completion_time = current_time
        self.remaining_time = 0.0
        self.turnaround_time = self.completion_time - self.arrival_time
        self.waiting_time = self.turnaround_time - self.burst_time
