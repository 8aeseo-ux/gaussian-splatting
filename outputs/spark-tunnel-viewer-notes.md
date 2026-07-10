# Spark Splat Tunnel Viewer

Open the prototype with a local static server:

```bash
python3 -m http.server 5177
```

Then visit:

```text
http://127.0.0.1:5177/spark-tunnel-viewer.html
```

The viewer starts with Spark's sample `butterfly.spz` asset. To load another
splat by default, add a URL query parameter:

```text
http://127.0.0.1:5177/spark-tunnel-viewer.html?splat=https://example.com/scene.spz
```

Supported renderer-side formats follow Spark.js support: `.ply`, `.spz`,
`.splat`, `.ksplat`, and `.sog`.

Use the on-screen controls to load a remote URL, choose a local splat file, or
run the `Tunnel Pull` camera move. The Speed, Wobble, and FOV sliders are the
main creative controls for the pulled-into-a-corridor feeling.
