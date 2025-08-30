from django.contrib import admin
from .models import Invoice, Payment, Lease, LeaseDocument

admin.site.register(Invoice)
admin.site.register(Payment)
admin.site.register(Lease)
admin.site.register(LeaseDocument)
