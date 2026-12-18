# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy", "pillow"]
# ///
"""Render media/grinding-sequence.png from versions/r1/grinding-sequence.sc.

Run it with `uv run CAD/render_grinding_sequence.py`. It needs SolidCraft's `solidcraft-cli` on
the PATH. The picture is the design's render setup `sequence`, path traced, with the view's edge
lines laid over it. The lines come from a second picture of the same view with every body white:
there, a line or an outline is whatever is darker than its surroundings.
"""

import argparse
import json
import subprocess
import tempfile
from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter

REPO = Path(__file__).resolve().parent.parent
DESIGN = REPO / "CAD/versions/r1/grinding-sequence.sc"
PICTURE = REPO / "media/grinding-sequence.png"
SETUP = "sequence"
ENVIRONMENT = {"kind": "builtin_hdr", "id": "HDR-001", "intensity": 1.0}  # "Neutral side softbox"
RENDER_TIMEOUT_S = 1800  # the full render takes a few minutes; solidcraft-cli stops at 120 s otherwise

LINE_RGB = (38, 38, 42)
LINE_OPACITY = 0.9
LINE_SCALE = 2  # the white picture's size, in render pixels, so the lines scale down smooth
# A pixel of the white picture is on a line when it is darker than the lightest pixel within
# REACH of it by more than FLOOR, and fully so by FULL. Shading changes by less over that distance.
REACH, FLOOR, FULL = 7, 14.0, 50.0


def cli(*args: str) -> str:
    done = subprocess.run(["solidcraft-cli", *args], capture_output=True, text=True)
    if done.returncode:
        raise SystemExit(f"solidcraft-cli {args[0]} failed: {done.stderr.strip() or done.stdout.strip()}")
    return done.stdout


def saved_setup(tmp: Path) -> dict:
    script, out = tmp / "get-setup.json", tmp / "setup.json"
    script.write_text(json.dumps([{"command": "render.settings.get", "params": {"name": SETUP}}]))
    cli("run", str(script), "--in", str(DESIGN), "--results", "--quiet", "--json-out", str(out))
    return json.loads(out.read_text())[0]["setup"]


def render(tmp: Path, samples: int) -> Image.Image:
    environment, out = tmp / "environment.json", tmp / "render.png"
    environment.write_text(json.dumps(ENVIRONMENT))
    cli(
        "render", str(DESIGN), "--setup", SETUP, "--out", str(out), "--progressive",
        "--environment", str(environment), "--samples", str(samples), "--tone-map", "aces_fitted",
        "--timeout", str(RENDER_TIMEOUT_S),
    )  # fmt: skip
    return Image.open(out).convert("RGB")


def white_picture(tmp: Path, setup: dict) -> np.ndarray:
    """The view's luminance with every body white and the background white."""
    out = tmp / "white.png"
    camera = {key: setup["camera"][key] for key in ("target", "yaw", "pitch", "distance", "fov")}
    bodies = [body["name"] for body in json.loads(cli("eval", str(DESIGN)))["bodies"]]
    cli(
        "snapshot", "--in", str(DESIGN), "--out", str(out),
        "--width", str(setup["width"] * LINE_SCALE), "--height", str(setup["height"] * LINE_SCALE),
        "--camera", json.dumps(camera), "--no-grid", "--no-axes", "--transparent", "--quality", "ultra",
        *(arg for body in bodies for arg in ("--body", f"{body}:color=#ffffff")),
    )  # fmt: skip
    rgba = np.asarray(Image.open(out).convert("RGBA")).astype(float)
    return np.where(rgba[..., 3] > 0, rgba[..., :3].mean(axis=2), 255.0)


def with_lines(picture: Image.Image, luminance: np.ndarray) -> Image.Image:
    lightest = Image.fromarray(luminance.astype("uint8")).filter(ImageFilter.MaxFilter(REACH))
    strength = np.clip((np.asarray(lightest) - luminance - FLOOR) / (FULL - FLOOR), 0.0, 1.0)
    lines = Image.fromarray((strength * 255).astype("uint8")).resize(picture.size, Image.LANCZOS)
    alpha = (np.asarray(lines) / 255 * LINE_OPACITY)[..., None]
    mixed = np.asarray(picture) * (1 - alpha) + np.array(LINE_RGB) * alpha
    return Image.fromarray(mixed.round().astype("uint8"))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--samples", type=int, default=2048, help="path tracing samples per pixel")
    parser.add_argument("--out", type=Path, default=PICTURE)
    args = parser.parse_args()
    with tempfile.TemporaryDirectory() as folder:
        tmp = Path(folder)
        setup = saved_setup(tmp)
        with_lines(render(tmp, args.samples), white_picture(tmp, setup)).save(args.out, optimize=True)


if __name__ == "__main__":
    main()
