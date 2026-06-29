from django.urls import path

from .views import VulnerableBuyView


urlpatterns = [

    path(

        "buy-vulnerable/",

        VulnerableBuyView.as_view()
    )
]