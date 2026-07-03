from AIRPAINT.ui.buttons import Button


class Toolbar:

    def __init__(self):

        self.buttons = [

            Button(
                20,
                80,
                120,
                50,
                "Hard"
            ),

            Button(
                20,
                150,
                120,
                50,
                "Soft"
            ),

            Button(
                20,
                220,
                120,
                50,
                "Neon"
            ),

            Button(
                20,
                290,
                120,
                50,
                "Water"
            ),

            Button(
                20,
                360,
                120,
                50,
                "Pencil"
            ),

            Button(
                20,
                430,
                120,
                50,
                "Clear"
            ),

            Button(
                20,
                500,
                120,
                50,
                "Save"
            )
        ]

    def draw(
        self,
        frame
    ):

        for button in self.buttons:
            button.draw(frame)

    def get_clicked_button(
        self,
        x,
        y
    ):

        for button in self.buttons:

            if button.is_hover(x, y):
                return button.text

        return None