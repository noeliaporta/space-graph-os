import time
from nodes.base_node import BaseNode
from config import ORANGE_GLOW

class PomodoroNode(BaseNode):
    def __init__(self, name, x, y, work_minutes=25):
        super().__init__(name, x, y, "POMODORO")
        self.color = ORANGE_GLOW
        self.icon = "⏳"
        self.work_seconds = work_minutes * 60
        self.time_left = self.work_seconds
        self.is_running = False
        self.last_tick = time.time()

    def update_timer(self):
        if self.is_running:
            now = time.time()
            elapsed = now - self.last_tick
            self.last_tick = now
            self.time_left -= elapsed
            if self.time_left <= 0:
                self.time_left = 0
                self.is_running = False

    def toggle(self):
        self.is_running = not self.is_running
        self.last_tick = time.time()

    def reset(self):
        self.is_running = False
        self.time_left = self.work_seconds

    def to_dict(self):
        d = super().to_dict()
        d["time_left"] = self.time_left
        d["is_running"] = self.is_running
        return d