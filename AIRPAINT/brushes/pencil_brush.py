import cv2
import numpy as np


class PencilBrush:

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

        temp = canvas.copy()

        gray_color = (
            int(color[0] * 0.6),
            int(color[1] * 0.6),
            int(color[2] * 0.6)
        )

        cv2.line(
            temp,
            pt1,
            pt2,
            gray_color,
            size,
            cv2.LINE_AA
        )

        noise = np.random.randint(
            0,
            25,
            temp.shape,
            dtype=np.uint8
        )

        temp = cv2.subtract(
            temp,
            noise
        )

        cv2.addWeighted(
            temp,
            0.8,
            canvas,
            0.2,
            0,
            canvas
        )