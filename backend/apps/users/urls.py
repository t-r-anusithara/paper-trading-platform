from django.urls import path

from .views import RegisterUserView, ProtectedTestView


urlpatterns = [

    path(
        "register/",
        RegisterUserView.as_view()
    ),

    path(
        "test-auth/",
        ProtectedTestView.as_view()
    )
]