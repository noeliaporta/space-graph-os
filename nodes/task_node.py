from nodes.base_node import BaseNode
from config import CYAN_GLOW

class TaskNode(BaseNode):
    def __init__(self, name, x, y):
        super().__init__(name, x, y, "TASK")
        self.color = CYAN_GLOW
        self.icon = "📋"
        self.tasks = []

    def to_dict(self):
        d = super().to_dict()
        d["tasks"] = self.tasks
        return d