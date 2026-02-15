import uuid
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404
from rest_framework import mixins, generics
from .models import Payment
from .serializers import PaymentSerializer, PaymentStatusUpdateSerializer
from users.permissions import IsMember, IsOwner


class MakePaymentView(mixins.CreateModelMixin, generics.GenericAPIView):
    permission_classes = [IsMember]
    queryset = Payment.objects.all()
    serializer_class = PaymentSerializer
    
    def post(self, request):
        return self.create(request)


class MyPaymentsView(APIView):
    permission_classes = [IsMember]

    def get(self, request):
        payments = Payment.objects.filter(user=request.user).order_by('-created_at')
        serializer = PaymentSerializer(payments, many=True)
        return Response(serializer.data)


class AllPaymentsView(APIView):
    permission_classes = [IsOwner]

    def get(self, request):
        payments = Payment.objects.all().order_by('-created_at')
        serializer = PaymentSerializer(payments, many=True)
        return Response(serializer.data)


class UpdatePaymentStatusView(generics.UpdateAPIView):
    permission_classes = [IsOwner]
    queryset = Payment.objects.all()
    serializer_class = PaymentStatusUpdateSerializer
    lookup_field = 'pk'
    
    def update(self, request, *args, **kwargs):
        partial = kwargs.pop('partial', True)  
        instance = self.get_object()
        
        serializer = self.get_serializer(instance, data=request.data, partial=partial)
        serializer.is_valid(raise_exception=True)
        self.perform_update(serializer)
        
       
        instance.refresh_from_db()
        
        return Response(
            PaymentSerializer(instance).data,
            status=status.HTTP_200_OK
        )
    
    def patch(self, request, *args, **kwargs):
        return self.update(request, *args, **kwargs)
    
    def put(self, request, *args, **kwargs):
        return self.update(request, *args, **kwargs)


class PaymentStatsView(APIView):
    permission_classes = [IsOwner]

    def get(self, request):
        total = Payment.objects.count()
        paid = Payment.objects.filter(status='paid').count()
        pending = Payment.objects.filter(status='pending').count()
        
        from django.db.models import Sum
        total_amount = Payment.objects.aggregate(Sum('amount'))['amount__sum'] or 0
        paid_amount = Payment.objects.filter(status='paid').aggregate(Sum('amount'))['amount__sum'] or 0
        pending_amount = Payment.objects.filter(status='pending').aggregate(Sum('amount'))['amount__sum'] or 0

        return Response({
            "total_payments": total,
            "paid_count": paid,
            "pending_count": pending,
            "total_amount": float(total_amount),
            "paid_amount": float(paid_amount),
            "pending_amount": float(pending_amount)
        })
        
        
        