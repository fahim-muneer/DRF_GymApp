from django.urls import path
from .views import (
    MakePaymentView, 
    MyPaymentsView, 
    AllPaymentsView, 
    UpdatePaymentStatusView,
    PaymentStatsView
)

urlpatterns = [
    path('make/', MakePaymentView.as_view(), name='make-payment'),
    path('my-payments/', MyPaymentsView.as_view(), name='my-payments'),
    path('all/', AllPaymentsView.as_view(), name='all-payments'),
    path('update/<int:pk>/', UpdatePaymentStatusView.as_view(), name='update-payment-status'),
    path('stats/', PaymentStatsView.as_view(), name='payment-stats'),
]