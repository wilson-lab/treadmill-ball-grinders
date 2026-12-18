CAD Files
===
Standard CAD files for each version are exported from onshape (where they are versioned).

STL files are exported with units as mm (unless specified otherwise), and 'fine' resolution. As of 2024 this means angular deviation 2.5 deg, and chordal tolerance of 0.06 mm.

## Revision 1: SolidCraft designs

`versions/r1/` holds the two grinders as parametric designs for SolidCraft, a CAD program, so that anyone can open one, change a number and export a new grinder. Each `.step` beside a design is its export, for a machine shop or for another CAD program. Units are millimetres.

The designs were saved with SolidCraft 0.67.0 (build 586bccfa). Open them with that version or a later one.

Each grinder is a rod with a socket in its top end. The socket is a stack of steps whose inner corners all touch one ball, so the steps cut the foam down to that ball.

The coarse grinder of revision 1 has the socket of about 11.5 mm that the fabrication steps describe. It is version v0.2.4 of the earlier Onshape document `ball grinders`. The coarse grinder in `versions/v0.1/` has a socket for a 10 mm ball instead. The fine grinder is the same design in both.

| Parameter | Fine | Coarse | What it is |
|---|---|---|---|
| `rod_d` | 13 | 19 | diameter of the rod |
| `sconce_base` | 52 | 52 | height of the ball's centre above the rod's base |
| `top_below_centre`, `top_above_centre` | 0.75 below | 0.5 above | where the rod's top face is, from the ball's centre |
| `ball_d` | 9 | 11.5 | diameter of the ball the steps touch |
| `step_1_turn` to `step_5_turn` | 20°, 12°, 10°, 10°, 10° | | fine: angle at the ball's centre from the socket's rim to the first step's corner, then from each corner to the next |
| `step_1_angle` to `step_4_angle` | | 24.287°, 41.690°, 55.115°, 67.927° | coarse: angle below the ball's equator at which each step's corner touches the ball |
| `floor_below_centre` | 5 | | fine: depth of the socket's floor, and of the relief channels, below the ball's centre |
| `relief_channel` | 1.15 | | fine: width of the two channels cut across the rod |
| `cut_r`, `cut_rise` | | 25, 8.037 | coarse: radius of the rolling cutaway, a cylinder across the rod through the ball's centre, and the height of its axis above that centre |
| `edge_r` | 0.25 | 0.5 | radius on the rod's ends and on the channels' or the cutaway's edges |

Each design was checked against Onshape's STEP export of the version it rebuilds. The fine grinder has the same 120 faces and the same volume, 6573.0182 mm³. The coarse grinder measures 13527.8453 mm³ against 13527.8497 mm³: its surfaces have the same sizes and positions, but SolidCraft blends the two corners where three edge radii meet with a different patch, so it has 22 faces to Onshape's 21.
