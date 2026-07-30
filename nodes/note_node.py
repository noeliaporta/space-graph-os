from nodes.base_node import BaseNode
from config import PURPLE_GLOW

class NoteNode(BaseNode):
    def __init__(self, name, x, y):
        super().__init__(name, x, y, "NOTE")
        self.color = PURPLE_GLOW
        self.icon = "📝"
        self.note_text = ""

    def to_dict(self):
        d = super().to_dict()
        d["note_text"] = self.note_text
        return d