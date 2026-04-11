import schedule
import time
from typing import Callable

class Scheduler:
    def __init__(self):
        self.jobs = []

    def schedule_daily(self, time_str: str, job_func: Callable, *args, **kwargs):
        """Schedules a job to run daily at a specific time (e.g., '10:30')."""
        print(f"Scheduling job to run daily at {time_str}")
        job = schedule.every().day.at(time_str).do(job_func, *args, **kwargs)
        self.jobs.append(job)
        return job

    def schedule_interval(self, minutes: int, job_func: Callable, *args, **kwargs):
        """Schedules a job to run every X minutes."""
        print(f"Scheduling job to run every {minutes} minutes")
        job = schedule.every(minutes).minutes.do(job_func, *args, **kwargs)
        self.jobs.append(job)
        return job

    def run_pending(self):
        """Runs any scheduled jobs that are due."""
        schedule.run_pending()

    def start(self):
        """Starts the scheduler loop."""
        print("Starting scheduler...")
        try:
            while True:
                self.run_pending()
                time.sleep(1)
        except KeyboardInterrupt:
            print("\nScheduler stopped.")
