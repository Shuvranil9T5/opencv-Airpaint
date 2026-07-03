import cv2
import numpy as np


class SoftBrush:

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
            size * 3,
            cv2.LINE_AA
        )

        overlay = cv2.GaussianBlur(
            overlay,
            (21, 21),
            0
        )

        cv2.addWeighted(
            overlay,
            0.3,
            canvas,
            0.7,
            0,
            canvas
        )

        cv2.line(
            canvas,
            pt1,
            pt2,
            color,
            size,
            cv2.LINE_AA
        )