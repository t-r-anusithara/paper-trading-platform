from rest_framework import serializers


class BuyOrderSerializer(serializers.Serializer):

    ticker = serializers.CharField(max_length=20)
    quantity = serializers.IntegerField()


class SellOrderSerializer(serializers.Serializer):

    ticker = serializers.CharField(max_length=20)
    quantity = serializers.IntegerField()

from .models import Transaction


class TransactionHistorySerializer(serializers.ModelSerializer):

    class Meta:

        model = Transaction

        fields = [

            "ticker",

            "order_type",

            "quantity",

            "execution_price",

            "timestamp"
        ]