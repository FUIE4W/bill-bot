from huey import crontab
from extensions import huey

@huey.task()
def example_task():
    print("Example task executed")

@huey.periodic_task(crontab(minute="0", hour="*/4"))
def scheduled_job():
    example_task()
