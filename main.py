import pygame
from config import WIDTH, HEIGHT, DARK_BG, LINE_HIGHLIGHT, LINE_COLOR, GREEN_GLOW, CYAN_GLOW, PURPLE_GLOW, ORANGE_GLOW, MIN_ZOOM, MAX_ZOOM, ZOOM_SPEED
from ui.background import Star, DataPulse
from ui.titlebar import draw_custom_titlebar
from ui.panel import draw_dynamic_panel
from storage import load_graph, save_graph
from nodes.task_node import TaskNode
from nodes.note_node import NoteNode
from nodes.script_node import ScriptNode
from nodes.pomodoro_node import PomodoroNode

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT), pygame.NOFRAME)
pygame.display.set_caption("Space Graph OS")
clock = pygame.time.Clock()

stars = [Star() for _ in range(200)]
nodes, connections = load_graph()
pulses = [DataPulse(a, b) for a, b in connections]

# Variables de Cámara y Zoom
zoom = 1.0
camera_offset = [0, 0]

selected_node_idx = None
dragged_node = None
linking_start_idx = None
input_text = ""
creation_menu_pos = None

font_main = pygame.font.SysFont("Consolas", 14)
font_title = pygame.font.SysFont("Consolas", 15, bold=True)
font_hud = pygame.font.SysFont("Consolas", 12)

def screen_to_world(pos, zoom, offset):
    """ Convierte una posición en píxeles de pantalla a coordenadas del mundo virtual """
    return ((pos[0] - offset[0]) / zoom, (pos[1] - offset[1]) / zoom)

def world_to_screen(pos, zoom, offset):
    """ Convierte coordenadas del mundo virtual a píxeles en pantalla """
    return (pos[0] * zoom + offset[0], pos[1] * zoom + offset[1])

running = True
while running:
    clock.tick(60)
    mouse_screen_pos = pygame.mouse.get_pos()
    mouse_world_pos = screen_to_world(mouse_screen_pos, zoom, camera_offset)
    
    click_event_pos = None
    screen.fill(DARK_BG)

    # Actualizar timers de Pomodoros
    for n in nodes:
        if isinstance(n, PomodoroNode):
            n.update_timer()

    btn_min, btn_close = draw_custom_titlebar(screen, font_main, mouse_screen_pos)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            save_graph(nodes, connections)
            running = False

        # --- Control de Zoom con Rueda del Mouse ---
        elif event.type == pygame.MOUSEWHEEL:
            old_zoom = zoom
            if event.y > 0:  # Acercar
                zoom = min(MAX_ZOOM, zoom + ZOOM_SPEED)
            elif event.y < 0:  # Alejar
                zoom = max(MIN_ZOOM, zoom - ZOOM_SPEED)

            # Zoom enfocado hacia el cursor del mouse
            mx, my = mouse_screen_pos
            camera_offset[0] = mx - (mx - camera_offset[0]) * (zoom / old_zoom)
            camera_offset[1] = my - (my - camera_offset[1]) * (zoom / old_zoom)

        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                if creation_menu_pos: creation_menu_pos = None
                elif linking_start_idx is not None: linking_start_idx = None
                else:
                    save_graph(nodes, connections)
                    running = False

            elif event.key == pygame.K_DELETE and selected_node_idx is not None:
                connections = [(a, b) for a, b in connections if a != selected_node_idx and b != selected_node_idx]
                connections = [(a - 1 if a > selected_node_idx else a, b - 1 if b > selected_node_idx else b) for a, b in connections]
                nodes.pop(selected_node_idx)
                selected_node_idx = None
                input_text = ""
                pulses = [DataPulse(a, b) for a, b in connections]

            elif selected_node_idx is not None and selected_node_idx < len(nodes):
                curr_node = nodes[selected_node_idx]
                if curr_node.node_type == "TASK":
                    if event.key == pygame.K_RETURN and input_text.strip():
                        curr_node.tasks.append({"text": input_text.strip(), "done": False})
                        input_text = ""
                    elif event.key == pygame.K_BACKSPACE: input_text = input_text[:-1]
                    elif len(input_text) < 25 and event.unicode.isprintable(): input_text += event.unicode

                elif curr_node.node_type == "NOTE":
                    if event.key == pygame.K_RETURN: curr_node.note_text += "\n"
                    elif event.key == pygame.K_BACKSPACE: curr_node.note_text = curr_node.note_text[:-1]
                    elif event.unicode.isprintable(): curr_node.note_text += event.unicode

                elif curr_node.node_type == "SCRIPT":
                    if event.key == pygame.K_BACKSPACE: curr_node.script_cmd = curr_node.script_cmd[:-1]
                    elif event.unicode.isprintable(): curr_node.script_cmd += event.unicode

        elif event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:
                if btn_close.collidepoint(mouse_screen_pos):
                    save_graph(nodes, connections)
                    running = False
                elif btn_min.collidepoint(mouse_screen_pos):
                    pygame.display.iconify()
                elif mouse_screen_pos[1] > 35:
                    click_event_pos = mouse_screen_pos
                    if creation_menu_pos:
                        mx, my = creation_menu_pos
                        r_task = pygame.Rect(mx, my, 140, 26)
                        r_note = pygame.Rect(mx, my + 28, 140, 26)
                        r_script = pygame.Rect(mx, my + 56, 140, 26)
                        r_pomo = pygame.Rect(mx, my + 84, 140, 26)

                        wx, wy = screen_to_world(creation_menu_pos, zoom, camera_offset)
                        new_n = None
                        if r_task.collidepoint(mouse_screen_pos): new_n = TaskNode(f"Task_{len(nodes)}", wx, wy)
                        elif r_note.collidepoint(mouse_screen_pos): new_n = NoteNode(f"Note_{len(nodes)}", wx, wy)
                        elif r_script.collidepoint(mouse_screen_pos): new_n = ScriptNode(f"Script_{len(nodes)}", wx, wy)
                        elif r_pomo.collidepoint(mouse_screen_pos): new_n = PomodoroNode(f"Pomo_{len(nodes)}", wx, wy)

                        if new_n: nodes.append(new_n)
                        creation_menu_pos = None
                    else:
                        clicked_any = False
                        for idx, node in enumerate(nodes):
                            if node.is_hovered:
                                selected_node_idx = idx
                                dragged_node = node
                                node.is_dragging = True
                                clicked_any = True
                                input_text = ""
                                break
                        if not clicked_any and mouse_screen_pos[0] < WIDTH - 360:
                            selected_node_idx = None
                            input_text = ""

            elif event.button == 3:
                clicked_node_idx = next((i for i, n in enumerate(nodes) if n.is_hovered), None)
                if clicked_node_idx is not None:
                    if linking_start_idx is None:
                        linking_start_idx = clicked_node_idx
                    else:
                        if linking_start_idx != clicked_node_idx:
                            pair = (linking_start_idx, clicked_node_idx)
                            if pair not in connections and (pair[1], pair[0]) not in connections:
                                connections.append(pair)
                                pulses.append(DataPulse(pair[0], pair[1]))
                        linking_start_idx = None
                else:
                    if mouse_screen_pos[0] < WIDTH - 360 and mouse_screen_pos[1] > 35:
                        creation_menu_pos = mouse_screen_pos
                        linking_start_idx = None

        elif event.type == pygame.MOUSEBUTTONUP:
            if event.button == 1 and dragged_node:
                dragged_node.is_dragging = False
                dragged_node = None

    # Fondo de Estrellas
    for star in stars:
        star.update()
        star.draw(screen)

    # Actualizar posiciones de nodos
    for node in nodes:
        node.update(mouse_world_pos)

    # Aristas (Líneas con Zoom)
    for idx_a, idx_b in connections:
        if idx_a < len(nodes) and idx_b < len(nodes):
            nA, nB = nodes[idx_a], nodes[idx_b]
            pA = world_to_screen((nA.x, nA.y), zoom, camera_offset)
            pB = world_to_screen((nB.x, nB.y), zoom, camera_offset)
            pygame.draw.aaline(screen, LINE_HIGHLIGHT if (selected_node_idx in (idx_a, idx_b)) else LINE_COLOR, pA, pB)

    # Línea de enlazado activa
    if linking_start_idx is not None and linking_start_idx < len(nodes):
        start_p = world_to_screen((nodes[linking_start_idx].x, nodes[linking_start_idx].y), zoom, camera_offset)
        pygame.draw.aaline(screen, GREEN_GLOW, start_p, mouse_screen_pos)

    # Pulsos de luz
    for p in pulses:
        p.update()
        if p.idx_a < len(nodes) and p.idx_b < len(nodes):
            nA, nB = nodes[p.idx_a], nodes[p.idx_b]
            px = nA.x + (nB.x - nA.x) * p.progress
            py = nA.y + (nB.y - nA.y) * p.progress
            sp = world_to_screen((px, py), zoom, camera_offset)
            pygame.draw.circle(screen, CYAN_GLOW, (int(sp[0]), int(sp[1])), max(1, int(3 * zoom)))

    # Nodos (Dibujados con Zoom)
    for idx, node in enumerate(nodes):
        # Render temporal proyectado a pantalla
        sx, sy = world_to_screen((node.x, node.y), zoom, camera_offset)
        real_x, real_y = node.x, node.y
        node.x, node.y = sx, sy  # Posición en pantalla para renderizar
        
        node.draw(screen, font_main, is_selected=(idx == selected_node_idx), is_linking=(linking_start_idx == idx))
        
        node.x, node.y = real_x, real_y  # Restaurar coordenadas reales del mundo

    # Panel lateral derecho
    if selected_node_idx is not None and selected_node_idx < len(nodes):
        draw_dynamic_panel(screen, nodes[selected_node_idx], font_title, font_main, input_text, click_event_pos)

    # Menú Contextual
    if creation_menu_pos:
        mx, my = creation_menu_pos
        pygame.draw.rect(screen, (10, 20, 35), (mx, my, 140, 115), border_radius=6)
        pygame.draw.rect(screen, CYAN_GLOW, (mx, my, 140, 115), 1, border_radius=6)
        screen.blit(font_main.render("📋 + Tarea", True, CYAN_GLOW), (mx + 10, my + 6))
        screen.blit(font_main.render("📝 + Nota", True, PURPLE_GLOW), (mx + 10, my + 34))
        screen.blit(font_main.render("⚡ + Script", True, GREEN_GLOW), (mx + 10, my + 62))
        screen.blit(font_main.render("⏳ + Pomodoro", True, ORANGE_GLOW), (mx + 10, my + 90))

    # HUD Inferior
    hud_text = f"[Rueda Mouse]: Zoom ({int(zoom * 100)}%) | [Clic Der Nodo]: Conectar | [ESC]: Guardar/Salir"
    hud = font_hud.render(hud_text, True, (120, 140, 180))
    screen.blit(hud, (20, HEIGHT - 20))

    pygame.display.flip()

pygame.quit()