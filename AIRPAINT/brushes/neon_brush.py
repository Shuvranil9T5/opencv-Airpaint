import cv2


class NeonBrush:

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

        glow = canvas.copy()

        cv2.line(
            glow,
            pt1,
            pt2,
            color,
            size * 5,
            cv2.LINE_AA
        )

        glow = cv2.GaussianBlur(
            glow,
            (31, 31),
            0
        )

        cv2.addWeighted(
            glow,
            0.6,
            canvas,
            1.0,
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