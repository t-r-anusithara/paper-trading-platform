from django.urls import path

from .views import MarketPriceView


urlpatterns = [

    path(
        "price/<str:ticker>/",
        MarketPriceView.as_view()
    )
]