from rest_framework import serializers
from .models import Payment
import uuid


class PaymentSerializer(serializers.ModelSerializer):
    username = serializers.CharField(source='user.username', read_only=True)
    
    class Meta:
        model = Payment
        fields = ['id', 'user', 'username', 'amount', 'status', 'transaction_id', 'created_at']
        read_only_fields = ['id', 'user', 'status', 'transaction_id', 'created_at']
        
    def validate_amount(self, value):
        if value is None:
            raise serializers.ValidationError("Amount cannot be null")
        if value < 1:
            raise serializers.ValidationError("Please enter a valid amount")
        return value
   
    def create(self, validated_data):
        user = self.context['request'].user   
        payment = Payment.objects.create(
            user=user,
            amount=validated_data['amount'],
            status="pending",   
            transaction_id=str(uuid.uuid4())
        )
        return payment


class PaymentStatusUpdateSerializer(serializers.ModelSerializer):
    """Serializer for updating payment status (Owner only)"""
    
    class Meta:
        model = Payment
        fields = ['status'] 
        
    def validate_status(self, value):
        if value not in ['paid', 'pending']:
            raise serializers.ValidationError("Invalid status. Must be 'paid' or 'pending'")
        return value