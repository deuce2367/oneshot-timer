class CountdownTimer:
    def __init__(self, total_seconds):
        self.initial_seconds = total_seconds
        self.remaining_seconds = total_seconds
        self.running = False

    def tick(self):
        """Decrements the timer by one second and returns the remaining time."""
        if self.running and self.remaining_seconds > 0:
            self.remaining_seconds -= 1
        return self.remaining_seconds

    def extend(self, seconds):
        """Extends the timer by the given number of seconds, capped at the initial time."""
        self.remaining_seconds = min(self.initial_seconds, self.remaining_seconds + seconds)

    @staticmethod
    def format_human(secs):
        """Formats seconds into human readable time."""
        if secs <= 0:
            return "00:00"

        if secs >= 86400:
            d = secs // 86400
            return f"{d}d"
        
        h = secs // 3600
        secs %= 3600
        m = secs // 60
        s = secs % 60
        
        if h > 0:
            return f"{h:02d}:{m:02d}:{s:02d}"
        else:
            return f"{m:02d}:{s:02d}"

    def format_time(self):
        """Returns the time formatted up to the specified minimum unit."""
        return self.format_human(self.remaining_seconds)
