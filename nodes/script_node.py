from nodes.base_node import BaseNode
from config import GREEN_GLOW

class ScriptNode(BaseNode):
    def __init__(self, name, x, y):
        super().__init__(name, x, y, "SCRIPT")
        self.color = GREEN_GLOW
        self.icon = "⚡"
        self.script_cmd = ""
        self.last_output = ""

    def to_dict(self):
        d = super().to_dict()
        d["script_cmd"] = self.script_cmd
        return d