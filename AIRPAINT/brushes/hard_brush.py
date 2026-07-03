import cv2


class HardBrush:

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
        cv2.line(
            canvas,
            pt1,
            pt2,
            color,
            size,
            cv2.LINE_AA
        )