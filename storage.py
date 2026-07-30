import json
import os
from config import DATA_FILE, WIDTH, HEIGHT
from nodes.task_node import TaskNode
from nodes.note_node import NoteNode
from nodes.script_node import ScriptNode
from nodes.pomodoro_node import PomodoroNode

def save_graph(nodes, connections):
    data = {
        "nodes": [n.to_dict() for n in nodes],
        "connections": connections
    }
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)

def load_graph():
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
                loaded_nodes = []
                for d in data.get("nodes", []):
                    ntype = d.get("node_type", "NOTE")
                    if ntype == "TASK":
                        n = TaskNode(d["name"], d["base_x"], d["base_y"])
                        n.tasks = d.get("tasks", [])
                    elif ntype == "NOTE":
                        n = NoteNode(d["name"], d["base_x"], d["base_y"])
                        n.note_text = d.get("note_text", "")
                    elif ntype == "SCRIPT":
                        n = ScriptNode(d["name"], d["base_x"], d["base_y"])
                        n.script_cmd = d.get("script_cmd", "")
                    elif ntype == "POMODORO":
                        n = PomodoroNode(d["name"], d["base_x"], d["base_y"])
                        n.time_left = d.get("time_left", 1500)
                        n.is_running = d.get("is_running", False)
                    else:
                        n = NoteNode(d["name"], d["base_x"], d["base_y"])
                    loaded_nodes.append(n)

                connections = [tuple(c) for c in data.get("connections", [])]
                return loaded_nodes, connections
        except Exception:
            pass

    # Estado por defecto
    default_nodes = [
        NoteNode("CORE", WIDTH // 2 - 120, HEIGHT // 2),
        TaskNode("Pendientes", WIDTH // 2 - 300, HEIGHT // 2 - 100),
        ScriptNode("System Ping", WIDTH // 2 + 80, HEIGHT // 2 + 80),
        PomodoroNode("Enfoque 25m", WIDTH // 2 - 120, HEIGHT // 2 - 200) # Pomodoro fijo de entrada
    ]
    default_nodes[0].note_text = "Bienvenido a Space Graph OS\nNodo Central de Control."
    default_nodes[2].script_cmd = "ping -c 3 google.com"
    return default_nodes, [(0, 1), (0, 2), (0, 3)]