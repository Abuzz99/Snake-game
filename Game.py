import pygame
import random
import sys
import math

# --- Config ---
CELL_SIZE = 25
GRID_W, GRID_H = 24, 18
WINDOW_W, WINDOW_H = CELL_SIZE * GRID_W, CELL_SIZE * GRID_H
FPS = 12

# Colors
BG_GRADIENT_TOP = (30, 30, 30)
BG_GRADIENT_BOTTOM = (50, 50, 50)
SNAKE_HEAD_COLOR = (0, 255, 120)
SNAKE_BODY_COLOR = (0, 200, 100)
APPLE_COLOR = (255, 70, 70)
TEXT_COLOR = (255, 255, 255)

pygame.init()
screen = pygame.display.set_mode((WINDOW_W, WINDOW_H))
pygame.display.set_caption("Snake - Smooth UI")
clock = pygame.time.Clock()

font = pygame.font.SysFont("Segoe UI", 32)
big_font = pygame.font.SysFont("Segoe UI", 72, bold=True)


def draw_gradient_background():
    """Draw vertical gradient background"""
    for y in range(WINDOW_H):
        ratio = y / WINDOW_H
        r = int(BG_GRADIENT_TOP[0] * (1 - ratio) + BG_GRADIENT_BOTTOM[0] * ratio)
        g = int(BG_GRADIENT_TOP[1] * (1 - ratio) + BG_GRADIENT_BOTTOM[1] * ratio)
        b = int(BG_GRADIENT_TOP[2] * (1 - ratio) + BG_GRADIENT_BOTTOM[2] * ratio)
        pygame.draw.line(screen, (r, g, b), (0, y), (WINDOW_W, y))


def draw_cell(pos, color, radius=8):
    """Draw rounded cell"""
    x, y = pos
    rect = pygame.Rect(x * CELL_SIZE, y * CELL_SIZE, CELL_SIZE, CELL_SIZE)
    pygame.draw.rect(screen, color, rect, border_radius=radius)


def random_empty_cell(snake):
    while True:
        cell = (random.randint(0, GRID_W - 1), random.randint(0, GRID_H - 1))
        if cell not in snake:
            return cell


def draw_apple(pos, frame):
    """Draw pulsing apple"""
    x, y = pos
    px, py = x * CELL_SIZE + CELL_SIZE // 2, y * CELL_SIZE + CELL_SIZE // 2
    pulse = 3 * math.sin(frame / 10)  # glow effect
    pygame.draw.circle(screen, APPLE_COLOR, (px, py), CELL_SIZE // 2 - 2 + int(pulse))


def show_text_center(text, font_obj, y_offset=0):
    surf = font_obj.render(text, True, TEXT_COLOR)
    rect = surf.get_rect(center=(WINDOW_W // 2, WINDOW_H // 2 + y_offset))
    screen.blit(surf, rect)


def main():
    snake = [(GRID_W // 2, GRID_H // 2)]
    direction = (1, 0)
    next_dir = direction
    apple = random_empty_cell(snake)
    score = 0
    frame_count = 0
    game_over = False

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if not game_over:
                    if event.key in (pygame.K_UP, pygame.K_w):
                        next_dir = (0, -1)
                    elif event.key in (pygame.K_DOWN, pygame.K_s):
                        next_dir = (0, 1)
                    elif event.key in (pygame.K_LEFT, pygame.K_a):
                        next_dir = (-1, 0)
                    elif event.key in (pygame.K_RIGHT, pygame.K_d):
                        next_dir = (1, 0)
                else:
                    if event.key == pygame.K_SPACE:
                        main()
                    elif event.key == pygame.K_ESCAPE:
                        pygame.quit()
                        sys.exit()

        if not game_over:
            if (next_dir[0] * -1, next_dir[1] * -1) != direction:
                direction = next_dir

            # Move snake
            new_head = (snake[0][0] + direction[0], snake[0][1] + direction[1])

            if (new_head[0] < 0 or new_head[0] >= GRID_W or
                new_head[1] < 0 or new_head[1] >= GRID_H or
                new_head in snake):
                game_over = True
            else:
                snake.insert(0, new_head)
                if new_head == apple:
                    score += 1
                    apple = random_empty_cell(snake)
                else:
                    snake.pop()

        # Draw UI
        draw_gradient_background()
        draw_apple(apple, frame_count)

        for i, segment in enumerate(snake):
            if i == 0:
                draw_cell(segment, SNAKE_HEAD_COLOR, radius=10)
            else:
                draw_cell(segment, SNAKE_BODY_COLOR, radius=6)

        # Score
        score_text = font.render(f"Score: {score}", True, TEXT_COLOR)
        screen.blit(score_text, (10, 10))

        if game_over:
            overlay = pygame.Surface((WINDOW_W, WINDOW_H), pygame.SRCALPHA)
            overlay.fill((0, 0, 0, 150))
            screen.blit(overlay, (0, 0))
            show_text_center("GAME OVER", big_font, -30)
            show_text_center(f"Score: {score}", font, 20)
            show_text_center("Press SPACE to Restart", font, 60)

        pygame.display.flip()
        frame_count += 1
        clock.tick(FPS + score // 3)


if __name__ == "__main__":
    main()
