import cv2
import numpy as np


class DrawingCanvas:

    def __init__(
        self,
        width=1280,
        height=720
    ):

        self.width = width
        self.height = height

        self.canvas = np.zeros(
            (height, width, 3),
            dtype=np.uint8
        )

        self.color = (255, 0, 255)

        self.brush_size = 8

        self.prev_x = None
        self.prev_y = None

    def set_color(
        self,
        color
    ):
        self.color = color

    def set_brush_size(
        self,
        size
    ):
        self.brush_size = size

    def clear(self):
        self.canvas[:] = 0

    def reset_previous(self):

        self.prev_x = None
        self.prev_y = None

    def draw_line(
        self,
        x,
        y,
        brush
    ):

        if self.prev_x is None:

            self.prev_x = x
            self.prev_y = y

            return

        brush.draw(
            self.canvas,
            (self.prev_x, self.prev_y),
            (x, y),
            self.color,
            self.brush_size
        )

        self.prev_x = x
        self.prev_y = y

    def get_canvas(self):
        return self.canvas

    def set_canvas(
        self,
        canvas
    ):
        self.canvas = canvas.copy()

    def overlay(
        self,
        frame
    ):

        gray = cv2.cvtColor(
            self.canvas,
            cv2.COLOR_BGR2GRAY
        )

        _, mask = cv2.threshold(
            gray,
            10,
            255,
            cv2.THRESH_BINARY
        )

        mask_inv = cv2.bitwise_not(mask)

        background = cv2.bitwise_and(
            frame,
            frame,
            mask=mask_inv
        )

        drawing = cv2.bitwise_and(
            self.canvas,
            self.canvas,
            mask=mask
        )

        return cv2.add(
            background,
            drawing
        )