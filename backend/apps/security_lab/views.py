from decimal import Decimal

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework import status

from apps.users.models import Profile
from apps.portfolio.models import Holding
from apps.trading.models import Transaction

from .serializers import VulnerableBuySerializer
from apps.market_data.services import fetch_live_price


class VulnerableBuyView(APIView):

    permission_classes = [IsAuthenticated]


    def post(self, request):

        serializer = VulnerableBuySerializer(

            data=request.data
        )


        if not serializer.is_valid():

            return Response(

                serializer.errors,

                status=status.HTTP_400_BAD_REQUEST
            )


        ticker = serializer.validated_data[
            "ticker"
        ]

        quantity = serializer.validated_data[
            "quantity"
        ]

        # attacker sends price, but backend ignores it

        real_price = fetch_live_price(
            ticker
        )


        total_cost = Decimal(
            str(real_price)
        ) * quantity

        profile = Profile.objects.get(

            user=request.user
        )


        if profile.simulated_cash < total_cost:

            return Response(

                {
                    "error": "Insufficient funds"
                },

                status=400
            )


        # deduct cash using attacker price
        profile.simulated_cash -= total_cost

        profile.save()


        Transaction.objects.create(

            user=request.user,

            ticker=ticker,

            order_type="BUY",

            quantity=quantity,

            execution_price=real_price
        )


        existing = Holding.objects.filter(

            user=request.user,

            ticker=ticker
        ).first()


        if existing:

            existing.quantity += quantity

            existing.save()

        else:

            Holding.objects.create(

                user=request.user,

                ticker=ticker,

                quantity=quantity,

                average_buy_price=real_price
            )


        return Response({

            "message": "Bought stock",

            "paid": real_price
        })