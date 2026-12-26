from django.conf import settings
from django.db import models
from django.urls import reverse


class Job(models.Model):
    class JobType(models.TextChoices):
        REMOTE = "remote", "Remote"
        ONSITE = "onsite", "On-site"
        HYBRID = "hybrid", "Hybrid"

    class Tag(models.TextChoices):
        PYTHON = "python", "Python"
        DJANGO = "django", "Django"
        FRONTEND = "frontend", "Frontend"
        OTHER = "other", "Other"

    title = models.CharField(max_length=160)
    company = models.CharField(max_length=120)
    location = models.CharField(max_length=120)
    job_type = models.CharField(
        max_length=20,
        choices=JobType.choices,
        default=JobType.REMOTE,
    )
    tag = models.CharField(
        max_length=20,
        choices=Tag.choices,
        default=Tag.PYTHON,
    )
    description = models.TextField()
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="jobs",
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.title} at {self.company}"

    def get_absolute_url(self):
        return reverse("jobs:job_detail", kwargs={"pk": self.pk})


class Application(models.Model):
    job = models.ForeignKey(
        Job,
        on_delete=models.CASCADE,
        related_name="applications",
    )
    name = models.CharField(max_length=120)
    email = models.EmailField()
    note = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.name} → {self.job.title}"