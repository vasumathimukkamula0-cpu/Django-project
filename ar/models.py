from django.db import models
from django.conf import settings

class Application(models.Model):
    PLAN_CHOICES = [
        ('SNAP', 'SNAP'),
        ('CCAP', 'CCAP'),
        ('Medicaid', 'Medicaid'),
        ('Medicare', 'Medicare'),
        ('QHP', 'QHP'),
    ]
    
    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Under Review', 'Under Review'),
        ('Approved', 'Approved'),
        ('Denied', 'Denied'),
    ]

    citizen = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='applications')
    plan_name = models.CharField(max_length=50, choices=PLAN_CHOICES)
    submission_date = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Pending')
    
    def __str__(self):
        return f"{self.plan_name} - {self.citizen} ({self.status})"
