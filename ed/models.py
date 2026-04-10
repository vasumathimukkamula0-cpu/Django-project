from django.db import models
from ar.models import Application

class EligibilityResult(models.Model):
    PLAN_STATUS = [
        ('Approved', 'Approved'),
        ('Denied', 'Denied'),
    ]
    
    application = models.OneToOneField(Application, on_delete=models.CASCADE, related_name='eligibility_result')
    plan_status = models.CharField(max_length=20, choices=PLAN_STATUS)
    benefit_amount = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    denial_reason = models.TextField(null=True, blank=True)
    determination_date = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"Result for {self.application.id}: {self.plan_status}"
