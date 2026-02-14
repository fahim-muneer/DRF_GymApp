from django.urls import path
from .views import MakePaymentView, MyPaymentsView, AllPaymentsView,UpdatePaymentStatusView,PaymentStatsView

urlpatterns = [
    path('pay/', MakePaymentView.as_view()),
    path('my-history/', MyPaymentsView.as_view()),
    path('all/', AllPaymentsView.as_view()),
    path('update/<int:pk>/', UpdatePaymentStatusView.as_view()),
    path('payment/status/view/',PaymentStatsView.as_view())

]
