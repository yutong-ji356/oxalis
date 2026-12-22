class LocationTracker:

    def __init__(self, required_matches=3):
        self.required_matches = required_matches
        self.current_location = None
        self.match_count = 0

    def update(self, name, status):

        if status not in ("recognized", "duplicate") or name is None:
            self.current_location = None
            self.match_count = 0
            return False

        if name == self.current_location:
            self.match_count += 1

        else:
            self.current_location = name
            self.match_count = 1

        return self.match_count >= self.required_matches