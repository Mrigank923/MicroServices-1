from celery import shared_task

@shared_task(bind=True, max_retries=3)
def notify_user(self, task_id, user_id):
    try:
        print(f"Notifying user {user_id} about task {task_id}")
        # Could also call User Service API or send email
    except Exception as e:
        self.retry(exc=e, countdown=60)  # retry in 60s
