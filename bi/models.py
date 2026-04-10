from django.db import models
from ar.models import Application

class BeneficiaryAccount(models.Model):
    application = models.OneToOneField(Application, on_delete=models.CASCADE, related_name='benefit_account')
    account_number = models.CharField(max_length=20)
    bank_name = models.CharField(max_length=100)
    account_type = models.CharField(max_length=20, default='Checking') # Checking, Savings, EBT
    
    def __str__(self):
        return f"{self.bank_name} - {self.account_number}"

class IssuanceRecord(models.Model):
    account = models.ForeignKey(BeneficiaryAccount, on_delete=models.CASCADE, related_name='issuances')
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    issuance_date = models.DateField(auto_now_add=True)
    status = models.CharField(max_length=20, default='Success')
    
    def __str__(self):
        return f"${self.amount} on {self.issuance_date}"
