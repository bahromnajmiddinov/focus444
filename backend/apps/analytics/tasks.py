from celery import shared_task

@shared_task
def send_daily_planning_prompt():
    print("Sending daily planning prompts to users")

@shared_task
def send_evening_review_prompt():
    print("Sending evening review prompts to users")
