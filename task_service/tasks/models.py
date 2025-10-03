from django.db import models
from django.utils import timezone


class Task(models.Model):

    TASK_STATUS_CHOICES = [
        ("PENDING", "Pending"),
        ("IN_PROGRESS", "In Progress"),
        ("DONE", "Done"),
        ("OVERDUE", "Overdue"),
    ]
    task_id = models.AutoField(primary_key=True)
    user_id = models.IntegerField()
    assignment_id = models.IntegerField()

    title = models.CharField(max_length=100, unique=True)
    description = models.TextField()

    status = models.CharField(max_length=20, choices=TASK_STATUS_CHOICES, default="PENDING")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'tasks'
        ordering = ['-updated_at']
        indexes = [
            models.Index(fields=['user_id']),
            models.Index(fields=['assignment_id']),
            models.Index(fields=['status']),
        ]

    def __str__(self):
        return f"Task {self.task_id} by User {self.user_id} for Assignment {self.assignment_id} - {self.status}"