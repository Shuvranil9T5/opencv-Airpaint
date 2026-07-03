import cv2


class FloatingPanel:

    def __init__(
        self,
        x,
        y,
        w,
        h,
        title
    ):

        self.x = x
        self.y = y

        self.w = w
        self.h = h

        self.title = title

    def draw(self, frame):

        overlay = frame.copy()

        cv2.rectangle(
            overlay,
            (self.x, self.y),
            (
                self.x+self.w,
                self.y+self.h
            ),
            (40,40,40),
            -1
        )

        cv2.addWeighted(
            overlay,
            0.7,
            frame,
            0.3,
            0,
            frame
        )

        cv2.rectangle(
            frame,
            (self.x, self.y),
            (
                self.x+self.w,
                self.y+self.h
            ),
            (255,255,255),
            2
        )

        cv2.putText(
            frame,
            self.title,
            (self.x+10, self.y+30),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (255,255,255),
            2
        )