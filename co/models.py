from django.db import models
from ar.models import Application

class Notice(models.Model):
    application = models.ForeignKey(Application, on_delete=models.CASCADE, related_name='notices')
    notice_type = models.CharField(max_length=100) # e.g., Approval Letter, Denial Letter
    pdf_url = models.URLField(max_length=200, null=True, blank=True) # S3 link or local path
    generated_date = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.notice_type} for {self.application.id}"

class CorrespondenceLog(models.Model):
    notice = models.ForeignKey(Notice, on_delete=models.CASCADE, related_name='logs')
    sent_date = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, default='Pending') # Sent, Failed
    channel = models.CharField(max_length=20, default='Email') # Email, Mail
    
    def __str__(self):
        return f"Log: {self.notice} - {self.status}"
