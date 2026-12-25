"""Read-only delivery checks for a constant-rate Blender movie with audio."""
import argparse
import json
from fractions import Fraction
from pathlib import Path
import subprocess
import sys


def run():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("movie", type=Path)
    parser.add_argument("--size", required=True, help="WIDTHxHEIGHT")
    parser.add_argument("--fps", required=True, type=Fraction)
    parser.add_argument("--frames", required=True, type=int)
    args = parser.parse_args()
    if args.fps <= 0 or args.frames <= 0:
        parser.error("FPS and frame count must be positive")
    width, height = map(int, args.size.lower().split("x"))
    movie = str(args.movie.resolve(strict=True))
    data = json.loads(subprocess.check_output([
        "ffprobe", "-v", "error", "-count_frames", "-show_streams",
        "-of", "json", movie]))
    video = [s for s in data["streams"] if s["codec_type"] == "video"
             and not s.get("disposition", {}).get("attached_pic")]
    audio = [s for s in data["streams"] if s["codec_type"] == "audio"]
    if len(video) != 1 or len(audio) != 1:
        raise ValueError("Expected one video and one audio stream")
    v, a = video[0], audio[0]
    seconds = float(args.frames / args.fps)
    tolerance = max(float(1 / args.fps), 1024 / int(a["sample_rate"])) + 0.0001
    errors = []
    if (v["width"], v["height"]) != (width, height):
        errors.append(f"Size {v['width']}x{v['height']} differs from {args.size}")
    if Fraction(v["avg_frame_rate"]) != args.fps:
        errors.append(f"Average FPS {v['avg_frame_rate']} differs from {args.fps}")
    if int(v["nb_read_frames"]) != args.frames:
        errors.append(f"Decoded {v['nb_read_frames']} frames, expected {args.frames}")
    if int(a["nb_read_frames"]) < 1 or int(a["channels"]) < 1:
        errors.append("No decoded audio")
    for stream in (v, a):
        start = float(stream["start_time"])
        end = start + float(stream["duration"])
        if abs(start) > tolerance or abs(end - seconds) > tolerance:
            errors.append(f"{stream['codec_type']} spans {start:.4f}–{end:.4f}s, expected 0–{seconds:.4f}s")
    if errors:
        raise ValueError(" | ".join(errors))
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-xerror", "-i", movie,
                    "-map", f"0:{v['index']}", "-map", f"0:{a['index']}",
                    "-f", "null", "-"], check=True)
    print(f"Decoded {args.frames} frames at {args.fps} fps, {width}x{height}, "
          f"{seconds:.3f}s, {v['codec_name']} + {a['codec_name']}, "
          f"{a['channels']} audio channel(s). Check audible content and cue sync separately.")


if __name__ == "__main__":
    try:
        run()
    except (OSError, ValueError, KeyError, ZeroDivisionError, subprocess.CalledProcessError) as exc:
        sys.exit(f"Movie verification failed. {exc}")
