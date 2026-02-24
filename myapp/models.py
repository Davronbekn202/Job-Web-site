from email.policy import default

from django.db import models
from django.forms import ImageField, BooleanField


# Create your models here.
class New(models.Model):
    title = models.CharField(max_length=300)
    skills = models.CharField(max_length=200, null=True, blank=True)
    age = models.IntegerField()
    offline_job = models.BooleanField(default=False)
    work_time = models.CharField(max_length=20)
    description = models.TextField()
    salary = models.BigIntegerField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"""
            Title: {self.title}
            Skills: {self.skills}
            Age: {self.age}
            Job-type: {self.offline_job}
            Work-time: {self.work_time}
            Description: {self.description}
        """
