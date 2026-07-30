import pygame
from config import WIDTH, TITLEBAR_BG, PANEL_BORDER, CYAN_GLOW, RED_ALERT, WHITE

def draw_custom_titlebar(surface, font, mouse_pos):
    pygame.draw.rect(surface, TITLEBAR_BG, (0, 0, WIDTH, 35))
    pygame.draw.line(surface, PANEL_BORDER, (0, 35), (WIDTH, 35), 1)

    title_surf = font.render("🛸 SPACE GRAPH OS  |  SYSTEM READY", True, CYAN_GLOW)
    surface.blit(title_surf, (15, 8))

    btn_min_rect = pygame.Rect(WIDTH - 70, 5, 28, 24)
    btn_close_rect = pygame.Rect(WIDTH - 35, 5, 28, 24)

    min_hover = btn_min_rect.collidepoint(mouse_pos)
    close_hover = btn_close_rect.collidepoint(mouse_pos)

    pygame.draw.rect(surface, (30, 50, 80) if min_hover else (15, 25, 45), btn_min_rect, border_radius=4)
    pygame.draw.rect(surface, RED_ALERT if close_hover else (45, 15, 25), btn_close_rect, border_radius=4)

    pygame.draw.rect(surface, CYAN_GLOW, btn_min_rect, 1, border_radius=4)
    pygame.draw.rect(surface, RED_ALERT, btn_close_rect, 1, border_radius=4)

    surface.blit(font.render("_", True, WHITE), (WIDTH - 61, 7))
    surface.blit(font.render("X", True, WHITE), (WIDTH - 26, 9))

    return btn_min_rect, btn_close_rect