from django.db import models

# Create your models here.
from django.db import models

from django.contrib.auth.models import User


class Holding(models.Model):

    user = models.ForeignKey(

        User,

        on_delete=models.CASCADE
    )


    ticker = models.CharField(

        max_length=20
    )


    quantity = models.IntegerField()


    average_buy_price = models.DecimalField(

        max_digits=20,

        decimal_places=2
    )


    def __str__(self):

        return f"{self.user.username} owns {self.ticker}"