class HistoryManager:

    def __init__(
        self,
        max_states=30
    ):

        self.max_states = max_states

        self.undo_stack = []
        self.redo_stack = []

    def save_state(
        self,
        canvas
    ):

        self.undo_stack.append(
            canvas.copy()
        )

        if len(self.undo_stack) > self.max_states:
            self.undo_stack.pop(0)

        self.redo_stack.clear()

    def undo(self, current_canvas):

        if not self.undo_stack:
            return current_canvas

        self.redo_stack.append(
            current_canvas.copy()
        )

        return self.undo_stack.pop()

    def redo(self, current_canvas):

        if not self.redo_stack:
            return current_canvas

        self.undo_stack.append(
            current_canvas.copy()
        )

        return self.redo_stack.pop()

    def clear(self):

        self.undo_stack.clear()
        self.redo_stack.clear()