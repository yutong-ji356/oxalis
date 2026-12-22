class CaptureScheduler:

    def __init__(self):
        self.duplicate_count = 0
        self.interval = 5

    def update(self, status, confirmed):

        if status == "unknown" or not confirmed:
            self.duplicate_count = 0
            self.interval = 5
        
        elif status == "duplicate":
            self.duplicate_count += 1

            if self.duplicate_count >= 3:
                self.interval = 60
            else:
                self.interval = 30

        else: 
            self.duplicate_count = 0
            self.interval = 30
        
        return self.interval

#TEST
if __name__ == "__main__":
    scheduler = CaptureScheduler()

    observations = [
        ("unknown", False),
        ("recognized", False),
        ("recognized", True),
        ("duplicate", True),
        ("duplicate", True),
        ("duplicate", True),
        ("unknown", False)
    ]

    for status, confirmed in observations:
        interval = scheduler.update(status, confirmed)

        print(status, confirmed, "->", interval, "seconds")