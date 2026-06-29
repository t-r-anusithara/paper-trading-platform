from django.shortcuts import render

# Create your views here.
from rest_framework import status

from rest_framework.response import Response

from rest_framework.views import APIView


from .serializers import (

    UserRegistrationSerializer
)


class RegisterUserView(

    APIView
):

    def post(self, request):

        serializer = UserRegistrationSerializer(

            data=request.data
        )


        if serializer.is_valid():

            serializer.save()

            return Response(

                {

                    "message": "User created successfully"

                },

                status=status.HTTP_201_CREATED
            )


        return Response(

            serializer.errors,

            status=status.HTTP_400_BAD_REQUEST
        )
    
from rest_framework.permissions import IsAuthenticated


class ProtectedTestView(APIView):

    permission_classes = [

        IsAuthenticated
    ]


    def get(self, request):

        return Response({

            "message": "Authenticated successfully",

            "user": request.user.username
        })