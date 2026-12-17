import numpy as np
rng = np.random.default_rng(6)
photo = rng.integers(0, 256, (6, 8, 3)).astype(np.uint8)
matte = np.zeros((6, 8)); matte[1:6, 3:6] = 1.0; matte[1:6, 2] = 0.5
STYLES = {name: np.random.default_rng(seed).normal(0, 1, (1, 1, 1, 100)).astype(np.float32)
          for name, seed in [("Comic", 1), ("Dream", 2), ("Neon", 3)]}
TIMES = {"camera picture": 0.033, "painting": 0.18, "cut-out": 0.1}
def poster_ai(content_image, style_numbers):
    if content_image.ndim != 4:
        raise ValueError(f"Invalid rank for input: content_image Got: {content_image.ndim} Expected: 4")
    if content_image.max() > 1:
        raise ValueError(f"content_image must be 0 to 1, got numbers up to {content_image.max():.0f}")
    colour = 1 / (1 + np.exp(-style_numbers.reshape(100)[:3]))              # the style's own colour, from its numbers
    return content_image * 0.4 + colour * 0.6
print("Photo:", photo.shape, " styles:", list(STYLES))
print("\nPART 1: Ready for the AI")
print("\nPART 2: Three posters, one AI")
print("\nPART 3: Dream poster, student kept real")
print("\nPART 4: Pictures per second")