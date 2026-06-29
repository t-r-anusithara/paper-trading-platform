from rest_framework import serializers


class VulnerableBuySerializer(serializers.Serializer):

    ticker = serializers.CharField(
        max_length=20
    )

    quantity = serializers.IntegerField()

    price = serializers.DecimalField(

        max_digits=20,

        decimal_places=2
    )