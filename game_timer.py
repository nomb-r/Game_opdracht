import time


class GameTimer:

    def __init__(self):

        # time start None = not started yet
        self.start_time = None

    def start(self):
        self.start_time = time.time()

    def get_seconds(self):

        if self.start_time == None:
            return 0

        return int(time.time() - self.start_time)

    def show_time(self):
        seconds = self.get_seconds()

        minutes = seconds // 60
        seconds = seconds % 60

        print("===========================================")
        print(f"Play time: {minutes} minutes and {seconds} seconds")
        print("===========================================")
