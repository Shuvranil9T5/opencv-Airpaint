import cv2
import numpy as np


class WatercolorBrush:

    def __init__(self):
        pass

    def draw(
        self,
        canvas,
        pt1,
        pt2,
        color,
        size
    ):

        overlay = canvas.copy()

        cv2.line(
            overlay,
            pt1,
            pt2,
            color,
            size * 4,
            cv2.LINE_AA
        )

        overlay = cv2.GaussianBlur(
            overlay,
            (41, 41),
            0
        )

        cv2.addWeighted(
            overlay,
            0.15,
            canvas,
            0.85,
            0,
            canvas
        )

        cv2.line(
            canvas,
            pt1,
            pt2,
            color,
            max(1, size // 2),
            cv2.LINE_AA
        )