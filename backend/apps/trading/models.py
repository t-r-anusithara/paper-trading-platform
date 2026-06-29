from django.db import models

# Create your models here.
from django.db import models

from django.contrib.auth.models import User


class Transaction(models.Model):

    BUY = "BUY"

    SELL = "SELL"


    ORDER_CHOICES = [

        (BUY, "Buy"),

        (SELL, "Sell")
    ]


    user = models.ForeignKey(

        User,

        on_delete=models.CASCADE
    )


    ticker = models.CharField(

        max_length=20
    )


    order_type = models.CharField(

        max_length=10,

        choices=ORDER_CHOICES
    )


    quantity = models.IntegerField()


    execution_price = models.DecimalField(

        max_digits=20,

        decimal_places=2
    )


    timestamp = models.DateTimeField(

        auto_now_add=True
    )


    def __str__(self):

        return f"{self.user.username} {self.order_type} {self.ticker}"