from django.shortcuts import render

# Create your views here.
from rest_framework.views import APIView
from rest_framework.response import Response

from .services import fetch_live_price


class MarketPriceView(APIView):

    def get(self, request, ticker):

        price = fetch_live_price(ticker)

        return Response({

            "ticker": ticker,

            "price": price
        })