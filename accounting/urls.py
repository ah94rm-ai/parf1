from django.urls import path
from .views import AccountingEntryListView, MarkAsPaidView

urlpatterns = [
    path('entries/', AccountingEntryListView.as_view(), name='accounting-entry-list'),
    path('entries/<int:pk>/mark-as-paid/', MarkAsPaidView.as_view(), name='mark-as-paid'),
]
