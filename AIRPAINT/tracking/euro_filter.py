import time


class LowPassFilter:
    def __init__(self):
        self.initialized = False
        self.prev = 0

    def filter(self, value, alpha):

        if not self.initialized:
            self.prev = value
            self.initialized = True
            return value

        result = alpha * value + (1 - alpha) * self.prev

        self.prev = result

        return result


class OneEuroFilter:

    def __init__(
        self,
        min_cutoff=1.0,
        beta=0.01,
        d_cutoff=1.0
    ):

        self.min_cutoff = min_cutoff
        self.beta = beta
        self.d_cutoff = d_cutoff

        self.x_filter = LowPassFilter()
        self.dx_filter = LowPassFilter()

        self.last_time = None

    def alpha(self, cutoff, dt):

        tau = 1.0 / (2 * 3.14159 * cutoff)

        return 1.0 / (1.0 + tau / dt)

    def filter(self, value):

        now = time.time()

        if self.last_time is None:
            self.last_time = now
            return value

        dt = now - self.last_time
        self.last_time = now

        dx = (
            value - self.x_filter.prev
            if self.x_filter.initialized
            else 0
        )

        edx = self.dx_filter.filter(
            dx,
            self.alpha(self.d_cutoff, dt)
        )

        cutoff = self.min_cutoff + self.beta * abs(edx)

        return self.x_filter.filter(
            value,
            self.alpha(cutoff, dt)
        )