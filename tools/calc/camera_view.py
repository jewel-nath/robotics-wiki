"""What a camera sees at a distance: how wide, how large a pixel is there, and how far a stereo camera errs in the depth.

  python tools/calc/camera_view.py --distance 2 --view-width 87 --pixels-across 848 --pixels-down 480 --baseline 50

For a lens that keeps straight lines straight, which a fisheye does not. The page wiki/concepts/what-a-camera-sees.md explains the formula.
"""

import math

from calculator import Input, Output, run

INPUTS = [
    Input("distance", "m", "straight ahead, to the thing", 0.01, 1000),
    Input("view_width", "°", "the horizontal angle of view (HFOV) of this picture size, not the diagonal", 1, 170),
    Input("pixels_across", "px", "of the picture that you use", 8, 20000, whole=True),
    Input("pixels_down", "px", "of the picture that you use", 8, 20000, whole=True),
    Input("baseline", "mm", "between the two eyes of a stereo camera; 0 for a camera with one", 0, 5000, default=0),
    Input("matching_error", "px", "how well the two pictures are matched: 0.05 to 0.1 on a wall with a pattern, by RealSense's word, and worse on real things", 0.001, 10, default=0.08),
]
OUTPUTS = [
    Output("sees_across", "m", "at this distance"),
    Output("sees_down", "m", "at this distance"),
    Output("pixel", "mm", "the size of one pixel at this distance"),
    Output("focal_length", "px", "the fx of the camera's calibration, about"),
    Output("depth_error", "mm", "typical, of the depth at this distance; it grows with the square of the distance"),
]


def calculate(distance, view_width, pixels_across, pixels_down, baseline, matching_error):
    focal = pixels_across / 2 / math.tan(math.radians(view_width) / 2)
    return {
        "sees_across": distance * pixels_across / focal,
        "sees_down": distance * pixels_down / focal,
        "pixel": distance * 1000 / focal,
        "focal_length": focal,
        "depth_error": (distance * 1000) ** 2 * matching_error / (focal * baseline) if baseline > 0 else "one eye measures no depth",
    }


if __name__ == "__main__":
    run()
