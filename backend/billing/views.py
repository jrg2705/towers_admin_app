from rest_framework import viewsets
from .models import Invoice, Payment, Lease, LeaseDocument
from .serializers import (
    InvoiceSerializer,
    PaymentSerializer,
    LeaseSerializer,
    LeaseDocumentSerializer,
)

class InvoiceViewSet(viewsets.ModelViewSet):
    queryset = Invoice.objects.all()
    serializer_class = InvoiceSerializer

class PaymentViewSet(viewsets.ModelViewSet):
    queryset = Payment.objects.all()
    serializer_class = PaymentSerializer

class LeaseViewSet(viewsets.ModelViewSet):
    queryset = Lease.objects.all()
    serializer_class = LeaseSerializer

class LeaseDocumentViewSet(viewsets.ModelViewSet):
    queryset = LeaseDocument.objects.all()
    serializer_class = LeaseDocumentSerializer