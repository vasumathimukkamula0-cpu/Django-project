from django.db import models
from ar.models import Application

class Income(models.Model):
    application = models.ForeignKey(Application, on_delete=models.CASCADE, related_name='incomes')
    source = models.CharField(max_length=100) # e.g., Salary, Business
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    frequency = models.CharField(max_length=20) # Monthly, Yearly
    
    def __str__(self):
        return f"{self.source} - ${self.amount}"

class Education(models.Model):
    application = models.ForeignKey(Application, on_delete=models.CASCADE, related_name='education')
    degree = models.CharField(max_length=100)
    institution = models.CharField(max_length=100)
    year_graduated = models.IntegerField()
    
    def __str__(self):
        return f"{self.degree} at {self.institution}"

class Child(models.Model):
    application = models.ForeignKey(Application, on_delete=models.CASCADE, related_name='children')
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    ssn = models.CharField(max_length=11) # XXX-XX-XXXX
    
    def __str__(self):
        return self.name
