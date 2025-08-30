from django.db import models
from django.conf import settings
class RentalContract(models.Model):
    apartment = models.ForeignKey(
        "estates.Apartment", on_delete=models.CASCADE, related_name="rental_contracts"
    )
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="owned_rentals"
    )
    tenant_name = models.CharField(max_length=255)
    tenant_email = models.EmailField()
    tenant_phone = models.CharField(max_length=20)
    start_date = models.DateField()
    end_date = models.DateField()
    rent_amount = models.DecimalField(max_digits=10, decimal_places=2)
    contract_file = models.FileField(upload_to="contracts/")
    rules_file = models.FileField(upload_to="rules/", null=True, blank=True)
    maintenance_paid_by_tenant = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Contrato {self.apartment.number} - {self.tenant_name}"

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Contrato de Alquiler"
        verbose_name_plural = "Contratos de Alquiler"
