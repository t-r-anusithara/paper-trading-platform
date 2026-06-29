from django.urls import path

from .views import BuyStockView, SellStockView
from .views import TransactionHistoryView

urlpatterns = [
    path("buy/", BuyStockView.as_view()),
    path("sell/", SellStockView.as_view()),
    path("history/", TransactionHistoryView.as_view())
]