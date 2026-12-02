import numpy as np
import pygame

SAMPLE_RATE = 44100
pygame.mixer.pre_init(SAMPLE_RATE, -16, 1)  # 16-bit, mono
pygame.mixer.init()

# note name -> frequency in Hz
FREQS = {
    "C4": 261.63, "C#4": 277.18, "D4": 293.66, "D#4": 311.13,
    "E4": 329.63, "F4": 349.23, "F#4": 369.99, "G4": 392.00,
    "G#4": 415.30, "A4": 440.00, "A#4": 466.16, "B4": 493.88,
    "C5": 523.25,
}

# keyboard key -> note name
NOTES = {
    "a": "C4", "w": "C#4", "s": "D4", "e": "D#4", "d": "E4",
    "f": "F4", "t": "F#4", "g": "G4", "z": "G#4", "h": "A4",
    "u": "A#4", "j": "B4", "k": "C5",
}


def make_tone(freq, seconds=2.0, volume=0.4):
    t = np.linspace(0, seconds, int(SAMPLE_RATE * seconds), False)
    wave = np.sin(2 * np.pi * freq * t)   # sine wave -> sound
    wave *= np.exp(-1.5 * t)              # gentle decay
    samples = (wave * volume * 32767).astype(np.int16)
    channels = pygame.mixer.get_init()[2]
    if channels == 2:  # some systems (e.g. Windows) force stereo
        samples = np.column_stack((samples, samples))
    return pygame.sndarray.make_sound(samples)


# keyboard key -> Sound object
sounds = {key: make_tone(FREQS[note]) for key, note in NOTES.items()}


if __name__ == "__main__":

    # Plays a C major scale so you can hear the sine-wave notes.
    import time

    print("Playing scale...")
    for key in ["a", "s", "d", "f", "g", "h", "j", "k"]:
        print(key, "->", NOTES[key], f"{FREQS[NOTES[key]]} Hz")
        sounds[key].play()
        time.sleep(0.5)
    time.sleep(1)
    print("Done.")
    