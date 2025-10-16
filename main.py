import pygame
from game.game_engine import GameEngine

# Initialize pygame & mixer
pygame.init()
pygame.mixer.init()

WIDTH, HEIGHT = 800, 600
SCREEN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Ping Pong - Pygame Version with Sound")

BLACK = (0, 0, 0)
WHITE = (255, 255, 255)

clock = pygame.time.Clock()
FPS = 60

# 🎵 Load Sounds (ensure .wav files exist in a "sounds" folder)
sounds = {
    "paddle": pygame.mixer.Sound("sounds/paddle_hit.wav"),
    "wall": pygame.mixer.Sound("sounds/wall_bounce.wav"),
    "score": pygame.mixer.Sound("sounds/score.wav"),
}

engine = GameEngine(WIDTH, HEIGHT, sounds, target_score=5)

def show_game_over(winner):
    font = pygame.font.SysFont("Arial", 60)
    text = font.render(f"{winner} Wins!", True, WHITE)
    SCREEN.blit(text, (WIDTH//2 - text.get_width()//2, HEIGHT//3 - text.get_height()//2))

    small_font = pygame.font.SysFont("Arial", 30)
    options = [
        "Press 3 for Best of 3",
        "Press 5 for Best of 5",
        "Press 7 for Best of 7",
        "Press ESC to Exit"
    ]
    for i, line in enumerate(options):
        opt_text = small_font.render(line, True, WHITE)
        SCREEN.blit(opt_text, (WIDTH//2 - opt_text.get_width()//2, HEIGHT//2 + i*40))

def main():
    running = True
    winner = None
    while running:
        SCREEN.fill(BLACK)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            if winner:  # waiting for replay input
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_3:
                        engine.reset_game(3)
                        winner = None
                    elif event.key == pygame.K_5:
                        engine.reset_game(5)
                        winner = None
                    elif event.key == pygame.K_7:
                        engine.reset_game(7)
                        winner = None
                    elif event.key == pygame.K_ESCAPE:
                        running = False

        if not winner:
            engine.handle_input()
            engine.update()
            engine.render(SCREEN)
            winner = engine.check_game_over()
        else:
            show_game_over("Player" if winner == "player" else "AI")

        pygame.display.flip()
        clock.tick(FPS)

    pygame.quit()

if __name__ == "__main__":
    main()
