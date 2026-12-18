Treadmill Ball Grinders
===

![A foam ball at each stage of grinding, between the two grinders](media/grinding-sequence.png)

How to make a 9 mm foam ball for a spherical treadmill, and the two grinders that shape it. From left to right in the picture: the foam cube after trimming with a razor blade, the coarse grinder, the ball as it leaves the coarse grinder, the fine grinder, and the finished ball.

The grinders' CAD files, and the design the picture is rendered from, are in [CAD](CAD/README.md).

## Spherical Treadmill Fabrication

### Materials
![materials](media/materials.png)
* Foam: FR-4615 from General Plastics
* Razor blade
* 'Coarse' and 'fine' foam sphere grinders
* Calipers that read tenths of a millimeter
* Soft foam pad
* Ball holder and air regulator
* Black paint or a paint pen (optional)
* Snugly fitting gloves (optional)
* Face mask (optional)

### Notes
* Gloves keep the oils from your fingers out of the ball. Oils make the ball harder to grind.
* Wear a face mask to avoid breathing in the dust as you grind, and wipe up the foam dust afterwards.

### Fabrication Steps
1. **Cut a cube of foam.** With the razor blade, carefully cut a cube of the FR-4615 foam that is about 11 mm on each side.
	* It can help to mark the edges with a fine-tipped marker first, then cut along the marks. The marks are ground away before the end.
1. **Trim the cube.** With the razor blade, trim the sharp edges and corners off the cube to make it rounder, the way you might peel a grapefruit.
	* The more you trim here, the easier the next step is. Once you have tried the next step you will know how much is enough.
1. **Grind the trimmed cube into a sphere.** Put the trimmed foam in the cup of the coarse (bigger) grinder, which is about 10 mm across, and grind it down:
	* Roll the foam "away" from you in the cup with your thumb and forefinger. Press hard enough for the steps in the cup to cut the foam's edges away.
	* The first grinds, as the cube becomes a sphere, take more force, and big chunks will chip off the foam.
	* Roll it a little to remove material, take it out, turn it, and grind another face. It gets much easier to roll as it gets rounder.
	* As the cube becomes a sphere, press gently. Big chips can leave deep dents or compress the foam.
	* Keep working the ball in the grinder, turning it all the time so that every part of its surface is shaved evenly, until hardly any material comes away and the ball looks smooth.
	* Knock the dust out of the grinder now and then. The rhythm becomes: roll a bit, knock out the dust, turn the ball, roll a bit, and so on.
1. **Grind the sphere to near its final size.** Move to the fine (smaller) grinder when the ball is about 9.2 mm in diameter and fits into it.
	* Keep working the ball so that the whole surface is shaved evenly.
	* When the ball is close to its final size, hold it in the grinder and roll it on the soft foam pad instead. Take care, as the ball may jump off the pad. This helps the ball finish with a very even surface.
1. **Test the ball as you finish grinding.** As the ball gets close to 9 mm, start putting it on the ball holder with about 50-100 mL/min of air and watching how it behaves.
	* The final diameter is about 9 mm, _but start testing when the ball is slightly larger, so that you do not overshoot._
	* What to look for while the ball floats on the air cushion:
		* The ball fits snugly in the holder and bobs gently.
		* The ball does not wobble from side to side. A wobble means the ball is too small.
		* The ball spins freely when nudged with a feather. This means the holder adds no friction.
	* A ball can pass every check, but in the end the flies decide whether they like it.
1. **(optional) Mark the ball for tracking.** Once the ball is its final size, mark its surface with the black acrylic paint or the paint pen for behavioral tracking (e.g. a camera and FicTrac).
	* Give every view of the ball a pattern of its own.
	* Numbers and letters work well, as do spots of different sizes and shapes.
	* Sharpie also works, but has much less contrast under IR than the black paint.
	* NOTE: grinding the ball after marking it smears the marks and lowers their contrast.

## Grinders

Each grinder is an aluminum rod with a stepped cup in its end. The corners of the steps all touch one sphere, 10 mm across in the coarse grinder and 9 mm in the fine grinder, and they cut the foam down to it.

### Grinder Fabrication

The two grinders are made to be CNC machined on a lathe. So far they have been made by Protolabs, with good results, in Aluminum 6061-T651 with the finish "Edges broken (tool marks visible)".

They might also work 3D printed in plastic, at lower cost, but this has not been tested.

## How to Cite

The grinders and these instructions were made by Stephen Holtz in the group of [Prof. Rachel Wilson](https://wilson.hms.harvard.edu/) at Harvard Medical School. If you use them, you can cite this repository as:

**Holtz SL** (2024). *Treadmill ball grinders: CAD files and instructions for making small foam spherical treadmills for fly VR.* <https://github.com/wilson-lab/treadmill-ball-grinders>
