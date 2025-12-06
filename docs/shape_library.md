# Shape Library

## 1. Cube
Required:
- side_length > 0
Defaults:
- Center at (0,0,0)
- Aligned with axes

## 2. Cuboid
Required:
- length > 0
- width > 0
- height > 0
Defaults:
- Origin at lower-left corner

## 3. Cylinder
Required:
- radius > 0
- height > 0
Defaults:
- Centered at origin
- Vertical orientation (y-axis)

## 4. Cone
Required:
- radius > 0
- height > 0
Defaults:
- Tip at positive y-axis
- Base centered on origin plane

## 5. Sphere
Required:
- radius > 0
Defaults:
- Center (0,0,0)

## 6. Square Pyramid
Required:
- base_side > 0
- height > 0
Defaults:
- Base lies on xz-plane

## 7. Triangular Prism
Required:
- base_side_a > 0
- base_side_b > 0
- base_side_c > 0
- height > 0
Defaults:
- Base triangle lies flat on xy-plane

## 8. Regular Hexagonal Prism
Required:
- side_length > 0
- height > 0
Defaults:
- Base centered at origin

## 9. Torus
Required:
Defaults:

## Small datasets and sample models (recommended)

If you want the agent to preview more realistic objects (faces, animals, household objects) but you have limited bandwidth or disk space, the following small, freely-available datasets and classic models are good choices. Each entry includes a short note about size, license, and a PowerShell-friendly download snippet you can run in this repo (they will place files under `static/models/`).

- Stanford 3D Scanning Repository (classic models: Bunny, Armadillo, Dragon, Happy Buddha)
	- Good for: single, high-quality scanned models used as canonical examples (bunny is very small and useful for previews).
	- Typical size: Bunny (~5 MB compressed, ~22 MB uncompressed), Armadillo/Dragon tens of MB.
	- License: free for research and redistribution with attribution; not for commercial use without permission — see the Stanford page for details.
	- Download (PowerShell):
		```powershell
		mkdir -Force static\models
		Invoke-WebRequest -Uri "http://graphics.stanford.edu/pub/3Dscanrep/bunny.tar.gz" -OutFile "static/models/bunny.tar.gz"
		tar -xzf static/models/bunny.tar.gz -C static/models
		```

- ModelNet (10-class subset)
	- Good for: lightweight category-level models (chairs, tables, sofas, etc.). ModelNet10 is much smaller than the full collection and is widely used in 3D deep-learning research.
	- Typical size: ModelNet10 subset is relatively small (tens to a few hundred MB depending on format); the full ModelNet40 is larger.
	- License: research use; see ModelNet website for terms.
	- Download: visit https://modelnet.cs.princeton.edu/ and choose the "Download 10-Class Subset" or follow the direct links on the site.

- FAUST (human body scans)
	- Good for: realistic human scans / faces/body shapes for testing deformation and alignment pipelines. FAUST is relatively small compared to ShapeNet.
	- Typical size: small-to-moderate; check the FAUST site for exact files and licensing.
	- Download: https://faust.is.tue.mpg.de/ (may redirect to a leaderboard/hosted page).

- Thingiverse / MyMiniFactory / Thingi10k
	- Good for: many small, low-poly models contributed by the community. License varies per upload — check each model's license.
	- Notes: Thingiverse is convenient for quick samples (dog figurines, toy heads, simple animal models). Use search to find low-poly models and pick ones with permissive licenses (Public Domain or Creative Commons that allows reuse).

- ShapeNet (NOT recommended for small/hardware-limited setups)
	- Good for: very large, highly diverse dataset of 3D models (tens of GB). Not suitable if you want small offline samples.

Converting and preparing models:

- Use `trimesh` in Python to load a PLY/OBJ and export a cleaned low-poly OBJ the agent can preview:
	```python
	import trimesh
	m = trimesh.load('path/to/input.ply')
	m.export('static/models/clean.obj')
	```
- Use MeshLab to simplify/decimate meshes where needed, or `trimesh.simplify_quadratic_decimation` (if available) for smaller previews.

Recommendation for this project (fast wins):

- Add the Stanford Bunny and one or two small, low-poly sample OBJs (cube, sphere, toy dog/head) into `static/models/`. These are lightweight (< 10MB total) and will enable the three.js preview to look realistic for demos.
- If you want category coverage (chairs, tables, human), download ModelNet10 subset and FAUST later; provide a script to extract only the few exemplar files you need to keep sizes small.

If you want, I can:
- Download and add the Bunny + 3 small sample OBJs into `static/models/` now (very small download).
- Or add detailed step-by-step download + conversion commands into this doc (so you can run them yourself).

