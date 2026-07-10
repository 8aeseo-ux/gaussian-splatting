# Gaussian Splatting Web Prototype

Browser-based Gaussian Splatting prototype for testing surreal inward camera movement with Spark.js and Three.js.

## What Is Included

- `outputs/spark-tunnel-viewer.html`  
  Spark.js viewer with camera path controls, Shorts Mode, Auto Pull, UI hiding, level correction, and WebM recording.

- `tools/export_gsplat_checkpoint_to_ply.py`  
  Utility for exporting a gsplat checkpoint into a web-viewable 3DGS PLY.

- `outputs/*.md`  
  Notes from the capture, service comparison, and prototype process.

## Large Assets

Generated assets such as `.ply`, `.mp4`, `.webm`, `.zip`, and contact-sheet images are intentionally ignored by Git.

To run the current viewer locally, place the exported splat file next to the viewer:

```text
outputs/img_0549_gsplat_299_web.ply
```

Then serve the folder:

```bash
python3 -m http.server 5180 --directory outputs
```

Open:

```text
http://127.0.0.1:5180/spark-tunnel-viewer.html
```

You can also pass a different splat file:

```text
http://127.0.0.1:5180/spark-tunnel-viewer.html?splat=./your-file.ply
```
