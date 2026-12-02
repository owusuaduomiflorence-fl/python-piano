# Self-contained piano: keyboard + mouse. Needs: pip install pygame numpy
import numpy as np
import pygame

SAMPLE_RATE = 44100
pygame.mixer.pre_init(SAMPLE_RATE, -16, 1)
pygame.init()
pygame.mixer.init()  # no-op if already initialised

FREQS = {"C4": 261.63, "C#4": 277.18, "D4": 293.66, "D#4": 311.13,
         "E4": 329.63, "F4": 349.23, "F#4": 369.99, "G4": 392.00,
         "G#4": 415.30, "A4": 440.00, "A#4": 466.16, "B4": 493.88,
         "C5": 523.25}
NOTES = {"a": "C4", "w": "C#4", "s": "D4", "e": "D#4", "d": "E4",
         "f": "F4", "t": "F#4", "g": "G4", "z": "G#4", "y": "G#4",
         "h": "A4", "u": "A#4", "j": "B4", "k": "C5"}


def make_tone(freq, seconds=3.0, volume=0.5):
    t = np.linspace(0, seconds, int(SAMPLE_RATE * seconds), False)
    wave = np.sin(2 * np.pi * freq * t) * np.exp(-1.2 * t)
    samples = (wave * volume * 32767).astype(np.int16)
    if pygame.mixer.get_init()[2] == 2:          # stereo mixer (Windows)
        samples = np.column_stack((samples, samples))
    return pygame.sndarray.make_sound(samples)


sounds = {k: make_tone(FREQS[n]) for k, n in NOTES.items()}

screen = pygame.display.set_mode((820, 600))
pygame.display.set_caption("Piano")
clock = pygame.time.Clock()
font = pygame.font.Font(None, 36)
small = pygame.font.Font(None, 28)

WHITE = ["a", "s", "d", "f", "g", "h", "j", "k"]
BLACK = {"w": 0, "e": 1, "t": 3, "z": 4, "u": 5}
held = set()
mouse_key = None
last = "Click this window, then press a key (A S D F G H J K / W E T Z U)"


def white_rect(i):
    return pygame.Rect(20 + i * 100, 100, 80, 400)


def black_rect(i):
    return pygame.Rect(85 + i * 100, 100, 50, 250)


def key_at(pos):
    for k, i in BLACK.items():
        if black_rect(i).collidepoint(pos):
            return k
    for i, k in enumerate(WHITE):
        if white_rect(i).collidepoint(pos):
            return k
    return None


def press(k):
    global last
    sounds[k].play()
    held.add(k)
    last = f"Playing {k.upper()} = {NOTES[k]}"


def release(k):
    if k in held:
        sounds[k].fadeout(500)
        held.discard(k)


running = True
while running:
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            running = False
        elif e.type == pygame.KEYDOWN:
            k = pygame.key.name(e.key)
            if k in sounds and k not in held:
                press(k)
            elif k not in sounds:
                last = f"'{k}' is not a piano key"
        elif e.type == pygame.KEYUP:
            release(pygame.key.name(e.key))
        elif e.type == pygame.MOUSEBUTTONDOWN:
            mouse_key = key_at(e.pos)
            if mouse_key:
                press(mouse_key)
        elif e.type == pygame.MOUSEBUTTONUP and mouse_key:
            release(mouse_key)
            mouse_key = None

    screen.fill((30, 30, 30))
    for i, k in enumerate(WHITE):
        r = white_rect(i)
        pygame.draw.rect(screen, "#4ec9b0" if k in held else "white", r)
        t = font.render(k.upper(), True, (0, 0, 0))
        screen.blit(t, (r.x + 30, 460))
    for k, i in BLACK.items():
        r = black_rect(i)
        pygame.draw.rect(screen, "#4ec9b0" if k in held else "black", r)
        t = font.render(k.upper(), True, (255, 255, 255))
        screen.blit(t, (r.x + 18, 310))
    screen.blit(small.render(last, True, (220, 220, 220)), (20, 30))
    pygame.display.flip()
    clock.tick(60)

pygame.quit()