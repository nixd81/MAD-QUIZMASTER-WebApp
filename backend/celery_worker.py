from celery import Celery
from celery.schedules import crontab

celery = Celery(
    'backend',
    broker='redis://localhost:6379/0',
    backend='redis://localhost:6379/0'
)
celery.autodiscover_tasks(['backend'])

celery.conf.beat_schedule = {
    'send-daily-reminder-6pm': {
        'task': 'backend.tasks.send_daily_reminders',
        'schedule': crontab(hour=18, minute=0) # 6pm every day
    },
    'send-monthly-activity-report': {
        'task': 'backend.tasks.send_monthly_activity_report',
        'schedule': crontab(minute=0, hour=0, day_of_month=1),  # 1st of every month at midnight
        #'schedule': crontab(minute='*')

    },
}
celery.conf.timezone = 'UTC'
