import cv2
import numpy as np


class ColorPicker:

    def __init__(
        self,
        x=1000,
        y=100,
        size=200
    ):

        self.x = x
        self.y = y
        self.size = size

        self.selected_color = (
            255,
            0,
            255
        )

        self.palette = self.create_palette()

    def create_palette(self):

        palette = np.zeros(
            (
                self.size,
                self.size,
                3
            ),
            dtype=np.uint8
        )

        for i in range(self.size):

            for j in range(self.size):

                hsv = np.uint8(
                    [[[i, 255, j]]]
                )

                bgr = cv2.cvtColor(
                    hsv,
                    cv2.COLOR_HSV2BGR
                )[0][0]

                palette[j, i] = bgr

        return palette

    def draw(self, frame):

        frame[
            self.y:self.y+self.size,
            self.x:self.x+self.size
        ] = self.palette

        cv2.rectangle(
            frame,
            (self.x, self.y),
            (
                self.x+self.size,
                self.y+self.size
            ),
            (255,255,255),
            2
        )

    def pick(self, px, py):

        if (
            self.x <= px <= self.x+self.size
            and
            self.y <= py <= self.y+self.size
        ):

            local_x = px - self.x
            local_y = py - self.y

            self.selected_color = tuple(
                int(v)
                for v in self.palette[
                    local_y,
                    local_x
                ]
            )

        return self.selected_color