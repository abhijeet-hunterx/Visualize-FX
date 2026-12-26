"""Read-only Blender check for unintended relative motion after engagement."""
import argparse
import math
import sys

import bpy


def run():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("driver")
    parser.add_argument("part")
    parser.add_argument("start", type=int)
    parser.add_argument("end", type=int)
    parser.add_argument("--tolerance", type=float, default=1e-5,
                        help="Maximum absolute change per relative matrix entry")
    args = parser.parse_args(sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else [])
    scene = bpy.context.scene
    if not scene.frame_start <= args.start < args.end <= scene.frame_end:
        parser.error("Choose at least two frames within the scene range")
    if not math.isfinite(args.tolerance) or args.tolerance < 0:
        parser.error("Tolerance must be finite and nonnegative")
    if args.driver == args.part:
        parser.error("Choose two distinct objects")
    for name in (args.driver, args.part):
        if name not in bpy.context.view_layer.objects:
            parser.error(f"Missing from the active view layer: {name}")
    driver, part = (scene.objects[n] for n in (args.driver, args.part))
    saved = scene.frame_current, scene.frame_subframe
    peak = 0.0
    first = None
    try:
        for frame in range(args.start, args.end + 1):
            scene.frame_set(frame)
            graph = bpy.context.evaluated_depsgraph_get()
            a = driver.evaluated_get(graph).matrix_world
            b = part.evaluated_get(graph).matrix_world
            try:
                relative = a.inverted() @ b
                relative.inverted()
            except ValueError as exc:
                raise ValueError(f"Singular transform at frame {frame}") from exc
            values = [v for row in relative for v in row]
            if not all(map(math.isfinite, values)):
                raise ValueError(f"Invalid transform at frame {frame}")
            if frame == args.start:
                baseline = values
            error = max(abs(x - y) for x, y in zip(values, baseline))
            peak = max(peak, error)
            if error > args.tolerance and first is None:
                first = frame
    finally:
        scene.frame_set(saved[0], subframe=saved[1])
    print(f"Frames {args.start}–{args.end}, max relative matrix change {peak:.7g}")
    if first is not None:
        raise ValueError(f"Relative drift first exceeds tolerance at frame {first}")


if __name__ == "__main__":
    run()
