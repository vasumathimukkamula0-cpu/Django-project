from django.contrib import admin
from .models import BeneficiaryAccount, IssuanceRecord

admin.site.register(BeneficiaryAccount)
admin.site.register(IssuanceRecord)
