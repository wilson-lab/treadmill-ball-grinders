CAD Files
===
Standard CAD files for each version are exported from onshape (where they are versioned).

STL files are exported with units as mm (unless specified otherwise), and 'fine' resolution. As of 2024 this means angular deviation 2.5 deg, and chordal tolerance of 0.06 mm.

## Revision 1: SolidCraft designs

`versions/r1/` holds the two grinders as parametric designs for SolidCraft, a CAD program, so that anyone can open one, change a number and export a new grinder. Each `.step` beside a design is its export, for a machine shop or for another CAD program. Units are millimetres.

The designs were saved with SolidCraft 0.67.0 (build 586bccfa). Open them with that version or a later one.

Each grinder is a rod with a socket in its top end. The socket is a stack of steps whose inner corners all touch one ball, so the steps cut the foam down to that ball.

Revision 1 rebuilds the two designs in `versions/v0.1/`: the fine grinder's socket is stepped on a 9 mm ball and the coarse grinder's on a 10 mm ball.

| Parameter | Fine | Coarse | What it is |
|---|---|---|---|
| `rod_d` | 13 | 19 | diameter of the rod |
| `sconce_base` | 52 | 52 | height of the ball's centre above the rod's base |
| `top_below_centre`, `top_above_centre` | 0.75 below | 0.5 above | where the rod's top face is, from the ball's centre |
| `ball_d` | 9 | 10 | diameter of the ball the steps touch |
| `step_1_turn` to `step_5_turn` | 20°, 12°, 10°, 10°, 10° | | fine: angle at the ball's centre from the socket's rim to the first step's corner, then from each corner to the next |
| `step_1_angle` to `step_4_angle` | | 25°, 41°, 55°, 68° | coarse: angle below the ball's equator at which each step's corner touches the ball |
| `floor_below_centre` | 5 | | fine: depth of the socket's floor, and of the relief channels, below the ball's centre |
| `relief_channel` | 1.15 | | fine: width of the two channels cut across the rod |
| `cut_r`, `cut_rise` | | 25, 8 | coarse: radius of the rolling cutaway, a cylinder across the rod through the ball's centre, and the height of its axis above that centre |
| `edge_r` | 0.25 | 0.5 | radius on the rod's ends and on the channels' or the cutaway's edges |

Each design was checked against Onshape's STEP export of v0.1. The fine grinder has the same 120 faces and the same volume, 6573.0182 mm³. The coarse grinder measures 13629.4275 mm³ against 13629.4319 mm³: its surfaces have the same sizes and positions, but SolidCraft blends the two corners where three edge radii meet with a different patch, so it has 22 faces to Onshape's 21.

### The grinding sequence

`versions/r1/grinding-sequence.sc` is the design that `media/grinding-sequence.png` is rendered from. It links the two grinder designs, so it shows them as they are now, and stands the foam between them as three bodies of its own: the trimmed cube, the ball the coarse grinder leaves and the finished ball. Keep it in the same folder as the grinders, since it finds them there.

| Parameter | Value | What it is |
|---|---|---|
| `blank_side` | 11 | side of the foam cube that is cut first |
| `edge_trim` | 2.5 | width trimmed off each face along every edge of the cube |
| `corner_reach` | 6.4 | distance from the cube's centre to the flat trimmed on each corner |
| `coarse_ball_d` | 10 | diameter of the ball the coarse grinder leaves, its `ball_d` |
| `finished_ball_d` | 9 | diameter of the finished ball, the fine grinder's `ball_d` |

The cube is trimmed by hand, so `edge_trim` and `corner_reach` only draw a likely shape.

The design holds the colours and a render setup named `sequence`: the camera, the picture's size and the ground. `render_grinding_sequence.py` makes the picture from it: SolidCraft's path tracer renders the setup with 2048 samples under its built-in environment `HDR-001`, "Neutral side softbox", and the view's edge lines are laid over the render. Run it after a design changes, with SolidCraft's `solidcraft-cli` on the PATH:

```
uv run CAD/render_grinding_sequence.py
```
