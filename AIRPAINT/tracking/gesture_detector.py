import math


class GestureDetector:

    def __init__(self):

        self.tip_ids = [4, 8, 12, 16, 20]

    def fingers_up(self, landmarks):

        fingers = []

        if not landmarks:
            return fingers

        # Thumb

        if landmarks[4][1] > landmarks[3][1]:
            fingers.append(1)
        else:
            fingers.append(0)

        # Other fingers

        for tip in self.tip_ids[1:]:

            if landmarks[tip][2] < landmarks[tip - 2][2]:
                fingers.append(1)
            else:
                fingers.append(0)

        return fingers

    def distance(self, p1, p2):

        return math.hypot(
            p2[0] - p1[0],
            p2[1] - p1[1]
        )

    def pinch_detected(
        self,
        landmarks,
        threshold=40
    ):

        if not landmarks:
            return False

        thumb = (
            landmarks[4][1],
            landmarks[4][2]
        )

        index = (
            landmarks[8][1],
            landmarks[8][2]
        )

        return self.distance(
            thumb,
            index
        ) < threshold

    def get_mode(self, fingers):

        if fingers == [0, 1, 0, 0, 0]:
            return "DRAW"

        elif fingers == [0, 1, 1, 0, 0]:
            return "SELECT"

        elif fingers == [0, 0, 0, 0, 0]:
            return "UNDO"

        elif fingers == [1, 1, 1, 1, 1]:
            return "ERASE"

        elif fingers == [1, 0, 0, 0, 0]:
            return "SAVE"

        return "IDLE"

    def detect_brush_gesture(self, fingers):

        if fingers == [0, 1, 0, 0, 0]:
            return "HARD"

        elif fingers == [0, 1, 1, 0, 0]:
            return "SOFT"

        elif fingers == [0, 1, 1, 1, 0]:
            return "NEON"

        elif fingers == [0, 1, 1, 1, 1]:
            return "WATERCOLOR"

        elif fingers == [1, 1, 1, 1, 1]:
            return "PENCIL"

        return None