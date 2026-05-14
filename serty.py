import pygame
import sys

pygame.init()

WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("My Fake OS")

WHITE = (255, 255, 255)
BLUE = (40, 120, 255)
GRAY = (200, 200, 200)
BLACK = (0, 0, 0)

font = pygame.font.SysFont("Arial", 18)

clock = pygame.time.Clock()

# --- ЯРЛЫКИ ---
shortcuts = [
    {"name": "App 1", "rect": pygame.Rect(50, 50, 60, 60)},
    {"name": "App 2", "rect": pygame.Rect(50, 130, 60, 60)},
]

# --- ОКНА ---
windows = []

dragging = None
offset_x = 0
offset_y = 0

def create_window(title):
    return {
        "rect": pygame.Rect(200, 150, 300, 200),
        "title": title
    }

while True:
    screen.fill(BLUE)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        elif event.type == pygame.MOUSEBUTTONDOWN:
            mx, my = event.pos

            # проверка клика по ярлыкам
            for s in shortcuts:
                if s["rect"].collidepoint(mx, my):
                    windows.append(create_window(s["name"]))

            # проверка клика по окнам
            for w in windows:
                if w["rect"].collidepoint(mx, my):
                    dragging = w
                    offset_x = mx - w["rect"].x
                    offset_y = my - w["rect"].y

        elif event.type == pygame.MOUSEBUTTONUP:
            dragging = None

        elif event.type == pygame.MOUSEMOTION and dragging:
            mx, my = event.pos
            dragging["rect"].x = mx - offset_x
            dragging["rect"].y = my - offset_y

    # --- РИСУЕМ ЯРЛЫКИ ---
    for s in shortcuts:
        pygame.draw.rect(screen, WHITE, s["rect"])
        pygame.draw.rect(screen, BLACK, s["rect"], 2)

        text = font.render(s["name"], True, BLACK)
        screen.blit(text, (s["rect"].x, s["rect"].y + 65))

    # --- РИСУЕМ ОКНА ---
    for w in windows:
        pygame.draw.rect(screen, WHITE, w["rect"])
        pygame.draw.rect(screen, BLACK, w["rect"], 2)

        title = font.render(w["title"], True, BLACK)
        screen.blit(title, (w["rect"].x + 10, w["rect"].y + 10))

    pygame.display.flip()
    clock.tick(60)