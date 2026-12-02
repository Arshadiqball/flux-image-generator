"""Validate a Flux text-to-image job."""
from __future__ import annotations

def job(prompt: str, width: int, height: int, steps: int, seed: int) -> dict:
    if not prompt.strip():
        raise ValueError("prompt required")
    if width % 128 or height % 128 or width < 512 or height < 512:
        raise ValueError("Flux sizes are multiples of 128 starting at 512")
    if not 1 <= steps <= 8 or seed < 0:
        raise ValueError("steps or seed out of range")
    return {"model": "flux", "prompt": prompt.strip(), "width": width, "height": height, "steps": steps, "seed": seed}

def main() -> None:
    print(job("a blue cup", 1024, 1024, 4, 7))

if __name__ == "__main__":
    main()
