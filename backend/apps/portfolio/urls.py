from django.urls import path

from .views import PortfolioView, PortfolioAnalyticsView


urlpatterns = [

    path(

        "",

        PortfolioView.as_view()
    ),
    path(

        "analytics/",

        PortfolioAnalyticsView.as_view()
    )
]