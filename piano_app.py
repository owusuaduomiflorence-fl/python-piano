import pygame
from piano import NOTES, sounds

pygame.init()
screen = pygame.display.set_mode((820, 600))
pygame.display.set_caption("Piano")
clock = pygame.time.Clock()
font = pygame.font.Font(None, 36)

WHITE = [key for key in NOTES if "#" not in NOTES[key]]
BLACK = {"w": 0, "e": 1, "t": 3, "z": 4, "u": 5}
held_keys = set()

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            key = pygame.key.name(event.key)
            if key in sounds:
                sounds[key].play()
                held_keys.add(key)
        elif event.type == pygame.KEYUP:
            key = pygame.key.name(event.key)
            if key in held_keys:
                sounds[key].fadeout(2000)
                held_keys.discard(key)

    screen.fill((30, 30, 30))

    # white keys + labels
    for i, key in enumerate(WHITE):
        color = "#4ec9b0" if key in held_keys else "white"
        rect = (20 + i * 100, 100, 80, 400)
        pygame.draw.rect(screen, color, rect)
        text = font.render(key.upper(), True, (0, 0, 0))
        screen.blit(text, (20 + i * 100 + 30, 460))

    # black keys + labels (centered on the gap between two white keys)
    for key, i in BLACK.items():
        color = "#4ec9b0" if key in held_keys else "black"
        rect = (85 + i * 100, 100, 50, 250)
        pygame.draw.rect(screen, color, rect)
        text = font.render(key.upper(), True, (255, 255, 255))
        screen.blit(text, (85 + i * 100 + 18, 310))

    # draw everything first, THEN flip once per frame (outside the loops)
    pygame.display.flip()
    clock.tick(60)

pygame.quit()