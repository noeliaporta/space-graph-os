# 🛸 Space Graph OS

> **Space Graph OS** es un entorno de escritorio interactivo basado en grafos nodales con estética Cyberpunk/Space, desarrollado íntegramente en Python utilizando Pygame. Permite organizar tareas, ejecutar scripts, tomar notas y gestionar sesiones de enfoque con un temporizador Pomodoro, todo visualizado sobre un lienzo espacial dinámico.

![Space Graph OS Preview](assets/demo.gif)

---

## 🌟 Características Principales

* **🌌 Lienzo Espacial Interactivo:** Navegación por un universo de nodos con sistema de cámara dinámico (Zoom y Pan).
* **🔗 Grafo de Conexiones:** Posibilidad de vincular e interconectar nodos con efectos visuales de pulso de datos en tiempo real.
* **🪐 Físicas y Animación:** Nodos con órbitas orgánicas, físicas de arrastre (drag & drop) y efectos de brillo neón.
* **🧩 Arquitectura Extensible (POO):** Nodos especializados para distintas utilidades:
  * 📋 **Task Node:** Lista de tareas pendientes interactivas.
  * 📝 **Note Node:** Lienzo libre para tomar notas rápidas o fragmentos de código.
  * ⚡ **Script Node:** Ejecutores de comandos de sistema directamente desde la app.
  * ⏳ **Pomodoro Node:** Temporizador de enfoque para productividad.
* **💾 Persistencia de Datos:** Guardado y carga automática del grafo y su estado en formato JSON.
* **🎨 Interfaz Frameless:** Barra de título personalizada integrada en la experiencia visual.

---

## 🛠️ Arquitectura del Proyecto

El código sigue una estructura modular orientada a objetos (POO) para facilitar el mantenimiento y la incorporación de nuevos tipos de nodos:

```text
space-graph-os/
│
├── main.py             # Bucle principal, eventos y control de cámara/zoom
├── config.py           # Centralización de paleta de colores y constantes
├── storage.py          # Serialización y persistencia de datos (JSON)
│
├── nodes/              # Módulo de lógica de nodos (Polimorfismo)
│   ├── base_node.py    # Clase padre: físicas, órbitas y renderizado base
│   ├── task_node.py    # Nodo de listas de tareas
│   ├── note_node.py    # Nodo de texto libre
│   ├── script_node.py  # Nodo de ejecución de comandos
│   └── pomodoro_node.py# Nodo temporizador Pomodoro
│
└── ui/                 # Módulo de renderizado de interfaz gráfica
    ├── titlebar.py     # Barra superior personalizada sin bordes de SO
    ├── panel.py        # Paneles laterales dinámicos según el nodo activo
    └── background.py   # Efectos de fondo (estrellas y pulsos de datos)