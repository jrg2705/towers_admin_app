from django.db import models


class Invoice(models.Model):
    number = models.CharField(max_length=50, unique=True)
    date = models.DateField()
    due_date = models.DateField()
    total_amount = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(
        max_length=20,
        choices=[
            ("pending", "Pending"),
            ("paid", "Paid"),
            ("overdue", "Overdue"),
        ],
        default="pending",
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Invoice {self.number} - {self.status}"


class Payment(models.Model):
    invoice = models.ForeignKey(
        Invoice, on_delete=models.CASCADE, related_name="payments"
    )
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    date = models.DateField()
    method = models.CharField(
        max_length=50,
        choices=[
            ("cash", "Cash"),
            ("transfer", "Bank Transfer"),
            ("card", "Credit/Debit Card"),
        ],
    )
    reference = models.CharField(max_length=100, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Payment {self.amount} for {self.invoice.number}"


class Lease(models.Model):
    apartment = models.ForeignKey(
        "estates.Apartment",
        on_delete=models.CASCADE,
        related_name="leases",
    )
    tenant_name = models.CharField(max_length=100)
    tenant_lastname = models.CharField(max_length=100)
    tenant_phone = models.CharField(max_length=20)
    tenant_email = models.EmailField()
    start_date = models.DateField()
    end_date = models.DateField()
    rent_amount = models.DecimalField(max_digits=10, decimal_places=2)
    maintenance_paid_by = models.CharField(
        max_length=20,
        choices=[("owner", "Owner"), ("tenant", "Tenant")],
        default="tenant",
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Lease: {self.tenant_name} {self.tenant_lastname} - {self.apartment}"


class LeaseDocument(models.Model):
    lease = models.ForeignKey(
        Lease, on_delete=models.CASCADE, related_name="documents"
    )
    file = models.FileField(upload_to="lease_documents/")
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Document for Lease {self.lease.id}"