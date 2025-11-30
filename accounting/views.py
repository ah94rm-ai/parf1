from django.utils import timezone
from datetime import timedelta
from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from .models import AccountingEntry
from .serializers import AccountingEntrySerializer, MarkAsPaidSerializer
from orders.permissions import IsAccounting

class AccountingEntryListView(generics.ListAPIView):
    """
    API view for the accounting team to list all accounting entries.
    """
    serializer_class = AccountingEntrySerializer
    permission_classes = [IsAuthenticated, IsAccounting]

    def get_queryset(self):
        # By default, show entries that are unpaid and past the 7-day hold period
        seven_days_ago = timezone.now() - timedelta(days=7)
        return AccountingEntry.objects.filter(
            paid_to_seller=False,
            order__status='delivered',
            order__updated_at__lte=seven_days_ago
        )

class MarkAsPaidView(generics.UpdateAPIView):
    """
    API view to mark an accounting entry as paid to the seller.
    """
    queryset = AccountingEntry.objects.all()
    serializer_class = MarkAsPaidSerializer
    permission_classes = [IsAuthenticated, IsAccounting]

    def update(self, request, *args, **kwargs):
        entry = self.get_object()
        entry.paid_to_seller = True
        entry.paid_at = timezone.now()
        entry.save()
        return Response(AccountingEntrySerializer(entry).data, status=status.HTTP_200_OK)
