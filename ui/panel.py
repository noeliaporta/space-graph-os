import pygame
import subprocess
from config import WIDTH, HEIGHT, PANEL_BG, PANEL_BORDER, GOLD_NODE, CYAN_GLOW, GREEN_GLOW, RED_ALERT, WHITE, GRAY, PURPLE_GLOW, ORANGE_GLOW, DARK_BG

def draw_dynamic_panel(surface, node, font_title, font_body, input_text, click_pos=None):
    panel_x, panel_y = WIDTH - 360, 45
    panel_w, panel_h = 340, HEIGHT - 70
    
    panel = pygame.Surface((panel_w, panel_h), pygame.SRCALPHA)
    panel.fill(PANEL_BG)
    surface.blit(panel, (panel_x, panel_y))
    pygame.draw.rect(surface, PANEL_BORDER, (panel_x, panel_y, panel_w, panel_h), 2, border_radius=8)

    title = font_title.render(f"[ {node.node_type}: {node.name} ]", True, GOLD_NODE)
    surface.blit(title, (panel_x + 15, panel_y + 20))

    if node.node_type == "TASK":
        box_rect = pygame.Rect(panel_x + 15, panel_y + 60, panel_w - 30, 32)
        pygame.draw.rect(surface, (20, 30, 50), box_rect, border_radius=4)
        pygame.draw.rect(surface, CYAN_GLOW, box_rect, 1, border_radius=4)
        surface.blit(font_body.render(input_text if input_text else "Nueva tarea y Enter...", True, WHITE if input_text else GRAY), (panel_x + 22, panel_y + 68))

        task_to_remove = None
        for i, task in enumerate(node.tasks):
            curr_y = panel_y + 110 + i * 36
            if curr_y > panel_y + panel_h - 70: break

            chk_rect = pygame.Rect(panel_x + 15, curr_y, 20, 20)
            pygame.draw.rect(surface, CYAN_GLOW, chk_rect, 1, border_radius=3)
            if task["done"]:
                pygame.draw.rect(surface, GREEN_GLOW, chk_rect.inflate(-4, -4), border_radius=2)

            t_color = GRAY if task["done"] else WHITE
            surface.blit(font_body.render(task["text"][:22], True, t_color), (panel_x + 45, curr_y + 2))

            del_rect = pygame.Rect(panel_x + panel_w - 35, curr_y, 20, 20)
            surface.blit(font_body.render("X", True, RED_ALERT), (del_rect.x + 5, del_rect.y + 2))

            if click_pos:
                if chk_rect.collidepoint(click_pos): task["done"] = not task["done"]
                elif del_rect.collidepoint(click_pos): task_to_remove = i

        if task_to_remove is not None:
            node.tasks.pop(task_to_remove)

    elif node.node_type == "NOTE":
        lbl = font_body.render("Lienzo de Notas / Código:", True, PURPLE_GLOW)
        surface.blit(lbl, (panel_x + 15, panel_y + 60))

        box_rect = pygame.Rect(panel_x + 15, panel_y + 90, panel_w - 30, 300)
        pygame.draw.rect(surface, (15, 20, 35), box_rect, border_radius=6)
        pygame.draw.rect(surface, PURPLE_GLOW, box_rect, 1, border_radius=6)

        lines = node.note_text.split('\n')
        for idx, line in enumerate(lines[-12:]):
            txt = font_body.render(line, True, WHITE)
            surface.blit(txt, (panel_x + 22, panel_y + 100 + idx * 22))

    elif node.node_type == "SCRIPT":
        lbl = font_body.render("Comando de Consola / Script:", True, GREEN_GLOW)
        surface.blit(lbl, (panel_x + 15, panel_y + 60))

        box_rect = pygame.Rect(panel_x + 15, panel_y + 85, panel_w - 30, 32)
        pygame.draw.rect(surface, (20, 30, 50), box_rect, border_radius=4)
        pygame.draw.rect(surface, GREEN_GLOW, box_rect, 1, border_radius=4)
        
        cmd_text = node.script_cmd if node.script_cmd else "Ej: echo 'Hola Space OS'"
        surface.blit(font_body.render(cmd_text, True, WHITE if node.script_cmd else GRAY), (panel_x + 22, panel_y + 93))

        btn_run = pygame.Rect(panel_x + 15, panel_y + 130, panel_w - 30, 35)
        pygame.draw.rect(surface, GREEN_GLOW, btn_run, border_radius=6)
        surface.blit(font_title.render("▶ EJECUTAR SCRIPT", True, DARK_BG), (panel_x + 70, panel_y + 137))

        if click_pos and btn_run.collidepoint(click_pos):
            if node.script_cmd.strip():
                try:
                    res = subprocess.run(node.script_cmd, shell=True, capture_output=True, text=True, timeout=5)
                    node.last_output = res.stdout if res.stdout else res.stderr
                except Exception as e:
                    node.last_output = f"Error: {str(e)}"

        lbl_out = font_body.render("Salida de Consola (stdout):", True, WHITE)
        surface.blit(lbl_out, (panel_x + 15, panel_y + 180))
        
        out_rect = pygame.Rect(panel_x + 15, panel_y + 205, panel_w - 30, 200)
        pygame.draw.rect(surface, (5, 10, 15), out_rect, border_radius=4)
        
        out_lines = node.last_output.split('\n')
        for i, l in enumerate(out_lines[-9:]):
            surface.blit(font_body.render(l[:35], True, GREEN_GLOW), (panel_x + 22, panel_y + 212 + i * 20))

    elif node.node_type == "POMODORO":
        # Panel del Temporizador
        lbl = font_body.render("Temporizador de Enfoque Space", True, ORANGE_GLOW)
        surface.blit(lbl, (panel_x + 15, panel_y + 60))

        # Reloj grande
        mins = int(node.time_left) // 60
        secs = int(node.time_left) % 60
        timer_str = f"{mins:02d}:{secs:02d}"

        time_box = pygame.Rect(panel_x + 15, panel_y + 90, panel_w - 30, 80)
        pygame.draw.rect(surface, (25, 15, 10), time_box, border_radius=8)
        pygame.draw.rect(surface, ORANGE_GLOW, time_box, 2, border_radius=8)

        big_font = pygame.font.SysFont("Consolas", 42, bold=True)
        txt_time = big_font.render(timer_str, True, WHITE if node.is_running else ORANGE_GLOW)
        surface.blit(txt_time, (panel_x + 95, panel_y + 108))

        # Botón Iniciar / Pausar
        btn_toggle = pygame.Rect(panel_x + 15, panel_y + 190, 145, 40)
        btn_color = RED_ALERT if node.is_running else GREEN_GLOW
        pygame.draw.rect(surface, btn_color, btn_toggle, border_radius=6)
        btn_txt = "⏸ PAUSAR" if node.is_running else "▶ INICIAR"
        surface.blit(font_title.render(btn_txt, True, DARK_BG), (panel_x + 35, panel_y + 200))

        # Botón Reiniciar
        btn_reset = pygame.Rect(panel_x + 180, panel_y + 190, 145, 40)
        pygame.draw.rect(surface, (40, 50, 70), btn_reset, border_radius=6)
        pygame.draw.rect(surface, WHITE, btn_reset, 1, border_radius=6)
        surface.blit(font_title.render("🔄 RESET", True, WHITE), (panel_x + 215, panel_y + 200))

        if click_pos:
            if btn_toggle.collidepoint(click_pos):
                node.toggle()
            elif btn_reset.collidepoint(click_pos):
                node.reset()

    hint = font_body.render("Presioná [DEL] para eliminar nodo", True, GRAY)
    surface.blit(hint, (panel_x + 15, panel_y + panel_h - 30))