


class StaleDetector:
    def __init__(self,timeout_s = 3.0):
        self.timeout_s = timeout_s
        self.last_update = None

    def update(self,now):
        self.last_update = now

    def is_stale(self, now):
        if self.last_update is None:
            return False
        elif now- self.last_update > self.timeout_s:
            return True
        else:
            return False 
