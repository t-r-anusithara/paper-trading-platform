from decimal import Decimal

from django.db import transaction
from django.core.paginator import Paginator

from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated

from apps.market_data.services import fetch_live_price
from apps.users.models import Profile
from apps.portfolio.models import Holding

from .models import Transaction
from .serializers import BuyOrderSerializer, SellOrderSerializer
from .serializers import TransactionHistorySerializer


class BuyStockView(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request):

        serializer = BuyOrderSerializer(data=request.data)

        if not serializer.is_valid():
            return Response(
                serializer.errors,
                status=status.HTTP_400_BAD_REQUEST
            )

        ticker = serializer.validated_data["ticker"]
        quantity = serializer.validated_data["quantity"]

        current_price = fetch_live_price(ticker)

        total_cost = Decimal(str(current_price)) * quantity

        with transaction.atomic():

            # lock user row
            profile = Profile.objects.select_for_update().get(
                user=request.user
            )

            # check sufficient balance
            if profile.simulated_cash < total_cost:
                return Response(
                    {
                        "error": "Insufficient funds"
                    },
                    status=status.HTTP_400_BAD_REQUEST
                )

            # deduct cash
            profile.simulated_cash -= total_cost
            profile.save()

            # create transaction record
            Transaction.objects.create(
                user=request.user,
                ticker=ticker,
                order_type="BUY",
                quantity=quantity,
                execution_price=current_price
            )

            # check existing holding
            existing_holding = Holding.objects.filter(
                user=request.user,
                ticker=ticker
            ).first()

            # update existing holding
            if existing_holding:

                old_quantity = existing_holding.quantity
                old_avg = existing_holding.average_buy_price

                total_quantity = old_quantity + quantity

                new_avg = (
                    (old_quantity * old_avg) +
                    (quantity * Decimal(str(current_price)))
                ) / total_quantity

                existing_holding.quantity = total_quantity
                existing_holding.average_buy_price = new_avg
                existing_holding.save()

            # create new holding
            else:

                Holding.objects.create(
                    user=request.user,
                    ticker=ticker,
                    quantity=quantity,
                    average_buy_price=current_price
                )

        return Response(
            {
                "message": "Stock purchased successfully",
                "ticker": ticker,
                "quantity": quantity
            },
            status=status.HTTP_201_CREATED
        )


class SellStockView(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request):

        serializer = SellOrderSerializer(data=request.data)

        if not serializer.is_valid():
            return Response(
                serializer.errors,
                status=status.HTTP_400_BAD_REQUEST
            )

        ticker = serializer.validated_data["ticker"]
        quantity = serializer.validated_data["quantity"]

        current_price = fetch_live_price(ticker)

        total_sale = Decimal(str(current_price)) * quantity

        with transaction.atomic():

            # lock holding row
            holding = Holding.objects.select_for_update().filter(
                user=request.user,
                ticker=ticker
            ).first()

            # verify holding exists
            if not holding:
                return Response(
                    {
                        "error": "You do not own this stock"
                    },
                    status=status.HTTP_400_BAD_REQUEST
                )

            # verify enough shares
            if holding.quantity < quantity:
                return Response(
                    {
                        "error": "Insufficient shares"
                    },
                    status=status.HTTP_400_BAD_REQUEST
                )

            # lock user profile row
            profile = Profile.objects.select_for_update().get(
                user=request.user
            )

            # increase cash after selling
            profile.simulated_cash += total_sale
            profile.save()

            # reduce quantity
            holding.quantity -= quantity

            # delete holding if all sold
            if holding.quantity == 0:
                holding.delete()
            else:
                holding.save()

            # create sell transaction record
            Transaction.objects.create(
                user=request.user,
                ticker=ticker,
                order_type="SELL",
                quantity=quantity,
                execution_price=current_price
            )

        return Response(
            {
                "message": "Stock sold successfully",
                "ticker": ticker,
                "quantity": quantity
            },
            status=status.HTTP_200_OK
        )
    
class TransactionHistoryView(APIView):

    permission_classes = [IsAuthenticated]


    def get(self, request):

        transactions = Transaction.objects.filter(

            user=request.user

        ).order_by("-timestamp")


        order_type = request.query_params.get(

            "type"
        )


        ticker = request.query_params.get(

            "ticker"
        )


        page = request.query_params.get(

            "page",

            1
        )


        # filter by BUY/SELL
        if order_type:

            transactions = transactions.filter(

                order_type=order_type.upper()
            )


        # filter by ticker
        if ticker:

            transactions = transactions.filter(

                ticker=ticker.upper()
            )


        # pagination
        paginator = Paginator(

            transactions,

            5
        )


        page_obj = paginator.get_page(

            page
        )


        serializer = TransactionHistorySerializer(

            page_obj,

            many=True
        )


        return Response({

            "page": page_obj.number,

            "total_pages": paginator.num_pages,

            "results": serializer.data
        })