"""An object-oriented stopwatch with an injectable seconds clock."""
from time import perf_counter


def format_duration(seconds):
    hours, remainder = divmod(int(seconds), 3600)
    minutes, seconds = divmod(remainder, 60)
    return f"{hours:02d}:{minutes:02d}:{seconds:02d}"


class Stopwatch:
    def __init__(self, clock=None):
        self._clock = perf_counter if clock is None else clock
        self._state = "ready"
        self._laps = []
        self._tracked = 0.0
        self._started_at = None

    @property
    def state(self):
        return self._state

    def _elapsed(self):
        if self._started_at is None:
            return self._tracked
        return self._tracked + self._clock() - self._started_at

    @property
    def current_lap(self):
        return format_duration(self._elapsed())

    @property
    def total(self):
        return format_duration(sum(self._laps) + self._elapsed())

    @property
    def previous_laps(self):
        return [format_duration(lap) for lap in self._laps]

    def start(self):
        if self._state == "running":
            raise RuntimeError("cannot start an already running stopwatch")
        self._started_at = self._clock()
        self._state = "running"

    def stop(self):
        if self._state != "running":
            raise RuntimeError("cannot stop a stopwatch that is not running")
        self._tracked = self._elapsed()
        self._started_at = None
        self._state = "stopped"

    def lap(self):
        if self._state != "running":
            raise RuntimeError("cannot lap a stopwatch that is not running")
        now = self._clock()
        self._laps.append(self._tracked + now - self._started_at)
        self._tracked = 0.0
        self._started_at = now

    def reset(self):
        if self._state != "stopped":
            raise RuntimeError("cannot reset a stopwatch that is not stopped")
        self._laps.clear()
        self._tracked = 0.0
        self._started_at = None
        self._state = "ready"
