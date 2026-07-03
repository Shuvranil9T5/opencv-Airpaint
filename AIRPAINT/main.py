import cv2
import time

from AIRPAINT.tracking.hand_tracker import HandTracker
from AIRPAINT.tracking.gesture_detector import GestureDetector
from AIRPAINT.tracking.euro_filter import OneEuroFilter

from AIRPAINT.canvas.drawing_canvas import DrawingCanvas
from AIRPAINT.canvas.history import HistoryManager

from AIRPAINT.brushes.hard_brush import HardBrush
from AIRPAINT.brushes.soft_brush import SoftBrush
from AIRPAINT.brushes.neon_brush import NeonBrush
from AIRPAINT.brushes.watercolor_brush import WatercolorBrush
from AIRPAINT.brushes.pencil_brush import PencilBrush

from AIRPAINT.ui.toolbar import Toolbar
from AIRPAINT.ui.color_picker import ColorPicker


# -----------------------------
# Webcam
# -----------------------------

WIDTH = 1280
HEIGHT = 720

cap = cv2.VideoCapture(0)

cap.set(cv2.CAP_PROP_FRAME_WIDTH, WIDTH)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, HEIGHT)


# -----------------------------
# Modules
# -----------------------------

tracker = HandTracker()

gesture = GestureDetector()

canvas = DrawingCanvas(
    width=WIDTH,
    height=HEIGHT
)

history = HistoryManager()

toolbar = Toolbar()

picker = ColorPicker(
    x=1050,
    y=100,
    size=180
)

# -----------------------------
# Brushes
# -----------------------------

hard_brush = HardBrush()
soft_brush = SoftBrush()
neon_brush = NeonBrush()
watercolor_brush = WatercolorBrush()
pencil_brush = PencilBrush()

current_brush = hard_brush
current_brush_name = "Hard"


# -----------------------------
# Filters
# -----------------------------

filter_x = OneEuroFilter()
filter_y = OneEuroFilter()

# -----------------------------
# FPS
# -----------------------------

prev_time = 0

# -----------------------------
# Save debounce
# -----------------------------

last_save_time = 0

# -----------------------------
# Undo debounce
# -----------------------------

last_undo_time = 0

# -----------------------------
# Main Loop
# -----------------------------

while True:

    success, frame = cap.read()

    if not success:
        break

    frame = cv2.flip(frame, 1)

    tracker.find_hands(frame)

    landmarks = tracker.get_landmarks(frame)

    if landmarks:

        fingers = gesture.fingers_up(
            landmarks
        )

        mode = gesture.get_mode(
            fingers
        )

        x = landmarks[8][1]
        y = landmarks[8][2]

        x = int(filter_x.filter(x))
        y = int(filter_y.filter(y))

        # -------------------------
        # Draw Cursor
        # -------------------------

        cv2.circle(
            frame,
            (x, y),
            10,
            (0, 255, 0),
            cv2.FILLED
        )

        # -------------------------
        # Draw Mode
        # -------------------------

        if mode == "DRAW":

            canvas.draw_line(
                x,
                y,
                current_brush
            )

        else:

            canvas.reset_previous()

        # -------------------------
        # Select Tool
        # -------------------------

        if mode == "SELECT":

            selected = toolbar.get_clicked_button(
                x,
                y
            )

            if selected:

                if selected == "Hard":
                    current_brush = hard_brush
                    current_brush_name = "Hard"

                elif selected == "Soft":
                    current_brush = soft_brush
                    current_brush_name = "Soft"

                elif selected == "Neon":
                    current_brush = neon_brush
                    current_brush_name = "Neon"

                elif selected == "Water":
                    current_brush = watercolor_brush
                    current_brush_name = "Water"

                elif selected == "Pencil":
                    current_brush = pencil_brush
                    current_brush_name = "Pencil"

                elif selected == "Clear":

                    history.save_state(
                        canvas.get_canvas()
                    )

                    canvas.clear()

                elif selected == "Save":

                    filename = (
                        f"airpaint_"
                        f"{int(time.time())}.png"
                    )

                    cv2.imwrite(
                        filename,
                        canvas.get_canvas()
                    )

                    print(
                        f"Saved: {filename}"
                    )

        # -------------------------
        # Color Picker
        # -------------------------

        selected_color = picker.pick(
            x,
            y
        )

        canvas.set_color(
            selected_color
        )

        # -------------------------
        # Undo
        # -------------------------

        if mode == "UNDO":

            now = time.time()

            if now - last_undo_time > 1:

                restored = history.undo(
                    canvas.get_canvas()
                )

                canvas.set_canvas(
                    restored
                )

                last_undo_time = now

        # -------------------------
        # Save Gesture
        # -------------------------

        if mode == "SAVE":

            now = time.time()

            if now - last_save_time > 2:

                filename = (
                    f"gesture_save_"
                    f"{int(time.time())}.png"
                )

                cv2.imwrite(
                    filename,
                    canvas.get_canvas()
                )

                print(
                    f"Saved: {filename}"
                )

                last_save_time = now

        # -------------------------
        # Erase Gesture
        # -------------------------

        if mode == "ERASE":

            history.save_state(
                canvas.get_canvas()
            )

            canvas.clear()

        # -------------------------
        # Pinch Gesture
        # -------------------------

        if gesture.pinch_detected(
            landmarks
        ):

            cv2.circle(
                frame,
                (x, y),
                20,
                (0, 0, 255),
                3
            )

        # -------------------------
        # Status Text
        # -------------------------

        cv2.putText(
            frame,
            f"Mode : {mode}",
            (20, 40),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (255, 255, 255),
            2
        )

        cv2.putText(
            frame,
            f"Brush : {current_brush_name}",
            (20, 80),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (255, 255, 255),
            2
        )

    # -----------------------------
    # Overlay Drawing
    # -----------------------------

    frame = canvas.overlay(
        frame
    )

    # -----------------------------
    # UI
    # -----------------------------

    toolbar.draw(frame)

    picker.draw(frame)

    # -----------------------------
    # FPS
    # -----------------------------

    current_time = time.time()

    fps = int(
        1 / (
            current_time -
            prev_time
        )
    ) if current_time != prev_time else 0

    prev_time = current_time

    cv2.putText(
        frame,
        f"FPS : {fps}",
        (20, HEIGHT - 20),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (0, 255, 0),
        2
    )

    # -----------------------------
    # Show
    # -----------------------------

    cv2.imshow(
        "AirPaint Pro",
        frame
    )

    key = cv2.waitKey(1)

    if key == ord("q"):
        break


cap.release()
cv2.destroyAllWindows()