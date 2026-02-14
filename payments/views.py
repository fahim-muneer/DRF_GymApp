import uuid
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .models import Payment
from .serializers import PaymentSerializer
from users.permissions import IsMember, IsOwner

class MakePaymentView(APIView):
    permission_classes = [IsMember]

    def post(self, request):
        amount = request.data.get("amount")

        if not amount or float(amount) <= 0:
            return Response(
                {"error": "Amount must be greater than zero"},
                status=400
            )

        payment = Payment.objects.create(
            user=request.user,
            amount=amount,
            status='paid',
            transaction_id=str(uuid.uuid4())
        )

        return Response(PaymentSerializer(payment).data, status=201)

class MyPaymentsView(APIView):
    permission_classes = [IsMember]

    def get(self, request):
        payments = Payment.objects.filter(user=request.user)
        serializer = PaymentSerializer(payments, many=True)
        return Response(serializer.data)


class AllPaymentsView(APIView):
    permission_classes = [IsOwner]

    def get(self, request):
        payments = Payment.objects.all()
        serializer = PaymentSerializer(payments, many=True)
        return Response(serializer.data)
    
    
class UpdatePaymentStatusView(APIView):
    permission_classes = [IsOwner]

    def patch(self, request, pk):
        payment = Payment.objects.get(id=pk)
        payment.status = request.data['status']
        payment.save()
        return Response({"message": "Status updated"})
class PaymentStatsView(APIView):
    permission_classes = [IsOwner]

    def get(self, request):
        total = Payment.objects.count()
        paid = Payment.objects.filter(status='paid').count()
        pending = Payment.objects.filter(status='pending').count()

        return Response({
            "total_payments": total,
            "paid": paid,
            "pending": pending
        })
