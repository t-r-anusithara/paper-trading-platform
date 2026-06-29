from django.shortcuts import render

# Create your views here.
from rest_framework.views import APIView

from rest_framework.permissions import IsAuthenticated

from rest_framework.response import Response


from apps.users.models import Profile

from .models import Holding

from .serializers import HoldingSerializer
from decimal import Decimal
from apps.market_data.services import fetch_live_price

class PortfolioView(APIView):

    permission_classes = [IsAuthenticated]


    def get(self, request):

        profile = Profile.objects.get(

            user=request.user
        )


        holdings = Holding.objects.filter(

            user=request.user
        )


        holdings_data = HoldingSerializer(

            holdings,

            many=True
        ).data


        return Response({

            "cash": profile.simulated_cash,

            "holdings": holdings_data

        })
    
class PortfolioAnalyticsView(APIView):

    permission_classes = [IsAuthenticated]


    def get(self, request):

        profile = Profile.objects.get(
            user=request.user
        )

        holdings = Holding.objects.filter(
            user=request.user
        )

        portfolio_value = Decimal("0")

        unrealized_pnl = Decimal("0")


        for holding in holdings:

            current_price = Decimal(

                str(fetch_live_price(
                    holding.ticker
                ))
            )


            position_value = (

                current_price *

                holding.quantity
            )


            profit = (

                current_price

                -

                holding.average_buy_price
            ) * holding.quantity


            portfolio_value += position_value

            unrealized_pnl += profit


        total_account_value = (

            profile.simulated_cash

            +

            portfolio_value
        )


        return Response({

            "cash": profile.simulated_cash,

            "portfolio_value": portfolio_value,

            "unrealized_pnl": unrealized_pnl,

            "total_account_value": total_account_value
        })