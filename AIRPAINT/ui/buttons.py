import cv2


class Button:

    def __init__(
        self,
        x,
        y,
        w,
        h,
        text,
        color=(60, 60, 60)
    ):

        self.x = x
        self.y = y
        self.w = w
        self.h = h

        self.text = text
        self.color = color

    def draw(self, frame):

        cv2.rectangle(
            frame,
            (self.x, self.y),
            (self.x + self.w, self.y + self.h),
            self.color,
            -1
        )

        cv2.rectangle(
            frame,
            (self.x, self.y),
            (self.x + self.w, self.y + self.h),
            (255, 255, 255),
            2
        )

        cv2.putText(
            frame,
            self.text,
            (self.x + 10, self.y + 30),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (255, 255, 255),
            2
        )

    def is_hover(self, x, y):

        return (
            self.x <= x <= self.x + self.w
            and
            self.y <= y <= self.y + self.h
        )