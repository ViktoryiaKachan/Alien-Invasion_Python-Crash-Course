import sys
import pygame


def run_key_monitor():
    """Создаёт пустое окно и выводит event.key при нажатии клавиш."""
    pygame.init()
    screen = pygame.display.set_mode((800, 600))
    pygame.display.set_caption("Наблюдатель нажатий клавиш (KEYDOWN)")
    clock = pygame.time.Clock()
    bg_color = (40, 44, 52)

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                key_name = pygame.key.name(event.key)
                print(f"event.key = {event.key} | имя клавиши: {key_name!r}")

        screen.fill(bg_color)
        pygame.display.flip()
        clock.tick(60)


if __name__ == "__main__":
    run_key_monitor()