# IMG_1814 Gaussian Preview Pipeline Notes

Source video copied to:

```text
work/img_1814/source/IMG_1814.MOV
```

Video probe summary:

```text
Duration: 9.38 seconds
Video: HEVC, 1920x1080, about 29.97 fps
Display matrix: portrait rotation
Device metadata: iPhone 16
```

Frame extraction used for the successful COLMAP run:

```bash
work/FFmpeg/build/bin/ffmpeg -y \
  -i work/img_1814/source/IMG_1814.MOV \
  -map 0:v:0 \
  -vf fps=3,scale=-1:960 \
  work/img_1814/images_3fps/frame_%05d.png
```

Frame output:

```text
work/img_1814/images_3fps/frame_00001.png ... frame_00028.png
28 frames, 540x960
```

COLMAP run:

```bash
/opt/homebrew/bin/colmap feature_extractor \
  --database_path work/img_1814/colmap_3fps_ordered/database.db \
  --image_path work/img_1814/images_3fps \
  --image_list_path work/img_1814/images_3fps_list.txt \
  --ImageReader.single_camera 1 \
  --ImageReader.camera_model SIMPLE_RADIAL \
  --FeatureExtraction.use_gpu 0 \
  --FeatureExtraction.num_threads 1 \
  --SiftExtraction.max_num_features 4096 \
  --SiftExtraction.peak_threshold 0.02

/opt/homebrew/bin/colmap sequential_matcher \
  --database_path work/img_1814/colmap_3fps_ordered/database.db \
  --FeatureMatching.use_gpu 0 \
  --SiftMatching.cpu_brute_force_matcher 1 \
  --FeatureMatching.guided_matching 1 \
  --SequentialMatching.overlap 8 \
  --SequentialMatching.quadratic_overlap 1

/opt/homebrew/bin/colmap mapper \
  --database_path work/img_1814/colmap_3fps_ordered/database.db \
  --image_path work/img_1814/images_3fps \
  --output_path work/img_1814/colmap_3fps_ordered/sparse_relaxed \
  --Mapper.min_model_size 3 \
  --Mapper.init_min_num_inliers 50 \
  --Mapper.init_max_forward_motion 0.999 \
  --Mapper.init_min_tri_angle 4 \
  --Mapper.tri_min_angle 0.5 \
  --Mapper.ba_local_min_tri_angle 2
```

Result:

```text
Images in database: 28
Verified image pairs: 102
Verified total inliers: 111334
Registered images: 28
Points: 13649
Mean track length: 4.481720
Mean reprojection error: 1.081373px
```

Outputs:

```text
outputs/img_1814_gaussian_preview_viewer.html
outputs/img_1814_gaussian_preview.ply
outputs/img_1814_colmap_sparse.ply
outputs/img_1814_frame_contact_sheet.jpg
outputs/img_1814_polycam_upload.mp4
outputs/img_1814_polycam_frames_6fps_jpg.zip
```

Note:

```text
img_1814_gaussian_preview.ply is a fast preview Gaussian-style PLY made from COLMAP sparse points.
It is not a fully trained high-quality 3D Gaussian Splatting model, but it is useful for checking whether the captured space reconstructs and for quick web prototyping.
```

Polycam upload package:

```text
img_1814_polycam_upload.mp4 is an MP4 remux of the original iPhone HEVC video.
Audio and location/device metadata were removed. The portrait rotation side data remains.

img_1814_polycam_frames_6fps_jpg.zip contains 56 JPG frames at 720x1280.
Use this ZIP if the MP4 upload is rejected or if the service prefers an image set.
```
