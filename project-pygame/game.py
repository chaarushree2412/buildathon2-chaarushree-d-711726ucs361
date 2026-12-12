import pygame
import sys

pygame.init()

WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Buildathon Quiz (Pygame)")
clock = pygame.time.Clock()

BG_COLOR = (20, 20, 35)
CARD_COLOR = (35, 38, 60)
HOVER_COLOR = (55, 65, 100)
CORRECT_COLOR = (46, 160, 67)
WRONG_COLOR = (218, 54, 51)
TEXT_COLOR = (240, 240, 245)
ACCENT_COLOR = (100, 180, 255)

title_font = pygame.font.SysFont("arial", 32, bold=True)
question_font = pygame.font.SysFont("arial", 24)
option_font = pygame.font.SysFont("arial", 22)
info_font = pygame.font.SysFont("arial", 20)

questions = [
    {
        "question": "1. Which Python library is used for 2D games in Session 3?",
        "options": ["Flask", "Streamlit", "Pygame", "NumPy"],
        "answer": 2,
    },
    {
        "question": "2. Which method fills the Pygame screen with a background color?",
        "options": ["screen.fill()", "screen.clear()", "pygame.paint()", "display.bg()"],
        "answer": 0,
    },
    {
        "question": "3. Which event type triggers when you close the game window?",
        "options": ["pygame.EXIT", "pygame.QUIT", "pygame.STOP", "pygame.CLOSE"],
        "answer": 1,
    },
    {
        "question": "4. What does clock.tick(60) control?",
        "options": ["Window width", "60 frames per second", "60 seconds timer", "Font size"],
        "answer": 1,
    },
]

current_q = 0
score = 0
selected_option = None
feedback_timer = 0
game_over = False

option_rects = [pygame.Rect(100, 220 + i * 75, 600, 55) for i in range(4)]
restart_rect = pygame.Rect(300, 400, 200, 55)


def draw_centered(text, font, color, cx, cy):
    surf = font.render(text, True, color)
    screen.blit(surf, surf.get_rect(center=(cx, cy)))


running = True
while running:
    mouse_pos = pygame.mouse.get_pos()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if not game_over and selected_option is None:
                for i, rect in enumerate(option_rects):
                    if rect.collidepoint(mouse_pos):
                        selected_option = i
                        feedback_timer = pygame.time.get_ticks()
                        if i == questions[current_q]["answer"]:
                            score += 1
            elif game_over and restart_rect.collidepoint(mouse_pos):
                current_q = 0
                score = 0
                selected_option = None
                game_over = False

    if not game_over and selected_option is not None:
        if pygame.time.get_ticks() - feedback_timer > 1000:
            selected_option = None
            current_q += 1
            if current_q >= len(questions):
                game_over = True

    screen.fill(BG_COLOR)

    if not game_over:
        q_data = questions[current_q]
        header = info_font.render(
            f"Question {current_q + 1}/{len(questions)}   |   Score: {score}",
            True,
            ACCENT_COLOR,
        )
        screen.blit(header, (100, 50))

        q_surf = question_font.render(q_data["question"], True, TEXT_COLOR)
        screen.blit(q_surf, (100, 120))

        for i, rect in enumerate(option_rects):
            color = CARD_COLOR
            if selected_option is not None:
                if i == q_data["answer"]:
                    color = CORRECT_COLOR
                elif i == selected_option:
                    color = WRONG_COLOR
            elif rect.collidepoint(mouse_pos):
                color = HOVER_COLOR

            pygame.draw.rect(screen, color, rect, border_radius=10)
            opt_surf = option_font.render(q_data["options"][i], True, TEXT_COLOR)
            screen.blit(opt_surf, opt_surf.get_rect(midleft=(rect.x + 25, rect.centery)))
    else:
        draw_centered("Quiz Completed!", title_font, ACCENT_COLOR, WIDTH // 2, 180)
        draw_centered(
            f"Final Score: {score} / {len(questions)}",
            question_font,
            TEXT_COLOR,
            WIDTH // 2,
            260,
        )
        btn_color = HOVER_COLOR if restart_rect.collidepoint(mouse_pos) else CARD_COLOR
        pygame.draw.rect(screen, btn_color, restart_rect, border_radius=10)
        draw_centered("Play Again", option_font, TEXT_COLOR, restart_rect.centerx, restart_rect.centery)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()

