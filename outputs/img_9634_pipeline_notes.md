# IMG_9634 Gaussian Splatting Pipeline Notes

Source video copied to:

```text
work/img_9634/source/IMG_9634.MOV
```

FFmpeg was cloned, built, and installed locally:

```text
work/FFmpeg/build/bin/ffmpeg
work/FFmpeg/build/bin/ffprobe
```

Video probe summary:

```text
Duration: 2.94 seconds
Video: HEVC, 1920x1080, about 29.98 fps
Device metadata: iPhone 16
```

Frame extraction command used:

```bash
work/FFmpeg/build/bin/ffmpeg -y \
  -i work/img_9634/source/IMG_9634.MOV \
  -map 0:v:0 \
  -vf fps=15,scale=1280:-1 \
  work/img_9634/images/frame_%05d.png
```

Frame output:

```text
work/img_9634/images/frame_00001.png ... frame_00044.png
44 frames, 1280x720
```

COLMAP was installed through Homebrew and verified:

```text
/opt/homebrew/bin/colmap
COLMAP 4.1.0 (Commit Unknown on Unknown without CUDA)
```

COLMAP attempt 1, 15 fps / 44 frames:

```bash
/opt/homebrew/bin/colmap feature_extractor \
  --database_path work/img_9634/colmap/database.db \
  --image_path work/img_9634/images \
  --ImageReader.single_camera 1 \
  --ImageReader.camera_model SIMPLE_RADIAL \
  --FeatureExtraction.use_gpu 0 \
  --SiftExtraction.max_num_features 8192

/opt/homebrew/bin/colmap sequential_matcher \
  --database_path work/img_9634/colmap/database.db \
  --FeatureMatching.use_gpu 0 \
  --SiftMatching.cpu_brute_force_matcher 1 \
  --FeatureMatching.guided_matching 1 \
  --SequentialMatching.overlap 12 \
  --SequentialMatching.quadratic_overlap 1

/opt/homebrew/bin/colmap mapper \
  --database_path work/img_9634/colmap/database.db \
  --image_path work/img_9634/images \
  --output_path work/img_9634/colmap/sparse
```

Result:

```text
work/img_9634/colmap/sparse/0
Registered images: 2
Points: 2983
Mean reprojection error: 0.345443px
```

COLMAP attempt 2, 8 fps / 23 frames with ordered image list:

```text
work/img_9634/images_8fps/frame_00001.png ... frame_00023.png
work/img_9634/images_8fps_list.txt
work/img_9634/colmap_8fps_ordered/database.db
work/img_9634/colmap_8fps_ordered/sparse_relaxed/0
```

The ordered 8 fps run used relaxed mapper settings for the short forward-motion clip.

Result:

```text
Images in database: 23
Verified image pairs: 84
Verified total inliers: 127999
Registered images: 2
Points: 1722
Mean reprojection error: 0.501852px
```

Diagnostic sparse point cloud export:

```text
outputs/img_9634_colmap_sparse_relaxed.ply
```

Conclusion:

```text
The video produces many verified feature matches, but COLMAP only registers 2 camera poses.
That is not enough for a useful Gaussian Splatting reconstruction or a tunnel-style camera path.
The likely blocker is capture geometry: the clip is very short and mostly forward motion, so there is not enough stable parallax for COLMAP to grow the model.
```
