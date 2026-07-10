#!/usr/bin/env python3
"""Export a gsplat simple_trainer checkpoint to a standard 3DGS PLY file.

This intentionally avoids importing torch so it can run on a lightweight local
machine after a RunPod training job has produced a checkpoint.
"""

from __future__ import annotations

import argparse
import struct
import zipfile
from pathlib import Path


STORAGE_NAMES = {
    "means": "data/0",
    "opacities": "data/1",
    "quats": "data/2",
    "scales": "data/3",
    "sh0": "data/4",
    "shN": "data/5",
}


def _checkpoint_prefix(names: list[str]) -> str:
    data_pkls = [name for name in names if name.endswith("/data.pkl")]
    if len(data_pkls) != 1:
        raise ValueError(f"Expected one data.pkl entry, found {len(data_pkls)}")
    return data_pkls[0].removesuffix("/data.pkl")


def _read_float32_tensor(zf: zipfile.ZipFile, prefix: str, storage_name: str, shape: tuple[int, ...]) -> list[float]:
    raw = zf.read(f"{prefix}/{storage_name}")
    count = 1
    for dim in shape:
        count *= dim
    expected = count * 4
    if len(raw) != expected:
        raise ValueError(f"{storage_name} has {len(raw)} bytes, expected {expected}")
    return list(struct.unpack("<" + "f" * count, raw))


def _float_count(zf: zipfile.ZipFile, prefix: str, storage_name: str) -> int:
    size = zf.getinfo(f"{prefix}/{storage_name}").file_size
    if size % 4:
        raise ValueError(f"{storage_name} byte size is not divisible by 4: {size}")
    return size // 4


def export(checkpoint: Path, output: Path) -> None:
    with zipfile.ZipFile(checkpoint) as zf:
        prefix = _checkpoint_prefix(zf.namelist())
        n = _float_count(zf, prefix, STORAGE_NAMES["opacities"])
        means = _read_float32_tensor(zf, prefix, STORAGE_NAMES["means"], (n, 3))
        opacities = _read_float32_tensor(zf, prefix, STORAGE_NAMES["opacities"], (n,))
        quats = _read_float32_tensor(zf, prefix, STORAGE_NAMES["quats"], (n, 4))
        scales = _read_float32_tensor(zf, prefix, STORAGE_NAMES["scales"], (n, 3))
        sh0 = _read_float32_tensor(zf, prefix, STORAGE_NAMES["sh0"], (n, 1, 3))
        shn = _read_float32_tensor(zf, prefix, STORAGE_NAMES["shN"], (n, 15, 3))

    output.parent.mkdir(parents=True, exist_ok=True)

    properties = ["x", "y", "z", "nx", "ny", "nz"]
    properties += [f"f_dc_{i}" for i in range(3)]
    properties += [f"f_rest_{i}" for i in range(45)]
    properties += ["opacity"]
    properties += [f"scale_{i}" for i in range(3)]
    properties += [f"rot_{i}" for i in range(4)]

    header = [
        "ply",
        "format binary_little_endian 1.0",
        f"element vertex {n}",
        *[f"property float {name}" for name in properties],
        "end_header",
        "",
    ]

    row_format = "<" + "f" * len(properties)
    with output.open("wb") as f:
        f.write("\n".join(header).encode("ascii"))
        for i in range(n):
            row: list[float] = []
            row.extend(means[i * 3 : i * 3 + 3])
            row.extend((0.0, 0.0, 0.0))
            row.extend(sh0[i * 3 : i * 3 + 3])

            # gsplat stores SH as [N, 15, 3]. The common 3DGS PLY layout stores
            # all coefficients for channel 0, then channel 1, then channel 2.
            base = i * 45
            for channel in range(3):
                for coeff in range(15):
                    row.append(shn[base + coeff * 3 + channel])

            row.append(opacities[i])
            row.extend(scales[i * 3 : i * 3 + 3])
            row.extend(quats[i * 4 : i * 4 + 4])
            f.write(struct.pack(row_format, *row))


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("checkpoint", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    export(args.checkpoint, args.output)
    print(args.output)


if __name__ == "__main__":
    main()
