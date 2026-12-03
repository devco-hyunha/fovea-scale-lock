"""균일 / Fovea·OFF / Fovea·ON 비교 CLI."""

from __future__ import annotations

import argparse
import logging
import sys
from pathlib import Path

_ROOT = Path(__file__).resolve().parents[1]
_SRC = _ROOT / "src"
if str(_SRC) not in sys.path:
    sys.path.insert(0, str(_SRC))

from fovea_scale_lock import defaults
from fovea_scale_lock.bench.compare import compare_three_paths
from fovea_scale_lock.bench.image_io import load_image
from fovea_scale_lock.locale import bench as locale
from fovea_scale_lock.locale import detect_p1 as locale_detect


def _build_parser() -> argparse.ArgumentParser:
    """CLI 인자 파서 생성."""
    parser = argparse.ArgumentParser(
        description=locale.CLI_DESCRIPTION,
    )
    parser.add_argument(
        "--image",
        type=Path,
        default=None,
        help=locale.CLI_HELP_IMAGE,
    )
    parser.add_argument(
        "--out-dir",
        type=Path,
        default=_ROOT / "artifacts" / "poc",
        help=locale.CLI_HELP_OUT_DIR,
    )
    parser.add_argument("--model", default=defaults.MODEL_NAME)
    parser.add_argument("--device", default=defaults.DEVICE)
    parser.add_argument("--conf", type=float, default=defaults.CONF)
    parser.add_argument("--grid-rows", type=int, default=defaults.GRID_ROWS)
    parser.add_argument("--grid-cols", type=int, default=defaults.GRID_COLS)
    parser.add_argument(
        "--region-cell-rows",
        type=int,
        default=defaults.REGION_CELL_ROWS,
    )
    parser.add_argument(
        "--region-cell-cols",
        type=int,
        default=defaults.REGION_CELL_COLS,
    )
    parser.add_argument("--stride-cells", type=int, default=defaults.STRIDE_CELLS)
    parser.add_argument(
        "--sharp-radius-ratio",
        type=float,
        default=defaults.SHARP_RADIUS_RATIO,
    )
    parser.add_argument("--blur-sigma", type=float, default=defaults.BLUR_SIGMA)
    return parser


def main(argv: list[str] | None = None) -> int:
    """비교 CLI 진입."""
    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")
    args = _build_parser().parse_args(argv)

    if args.device != "cpu":
        print(
            locale_detect.ERR_DEVICE_CPU_ONLY.format(device=args.device),
            file=sys.stderr,
        )
        return 2

    out_dir = args.out_dir if args.out_dir.is_absolute() else (_ROOT / args.out_dir)
    try:
        out_dir.resolve().relative_to(_ROOT.resolve())
    except ValueError:
        print(locale.ERR_PATH_ESCAPE.format(path=out_dir), file=sys.stderr)
        return 2

    image = load_image(args.image, root=_ROOT)
    result = compare_three_paths(
        image,
        out_dir,
        model_name=args.model,
        device=args.device,
        conf=args.conf,
        grid_rows=args.grid_rows,
        grid_cols=args.grid_cols,
        region_cell_rows=args.region_cell_rows,
        region_cell_cols=args.region_cell_cols,
        stride_cells=args.stride_cells,
        sharp_radius_ratio=args.sharp_radius_ratio,
        blur_sigma=args.blur_sigma,
    )
    print(f"table={result.table_path}")
    for name, path in result.example_paths.items():
        print(f"example[{name}]={path}")
    for m in result.metrics:
        mean = (
            locale.MEAN_CONF_EMPTY
            if m.mean_confidence is None
            else f"{m.mean_confidence:.4f}"
        )
        print(f"{m.path_name}: count={m.count} mean_conf={mean} gt={m.gt_note}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
