from django.db import models

# Create your models here.
from django.contrib.auth.models import User

from django.db import models


class Profile(models.Model):

    user = models.OneToOneField(

        User,

        on_delete=models.CASCADE
    )

    simulated_cash = models.DecimalField(

        max_digits=20,

        decimal_places=2,

        default=1000000.00
    )

    created_at = models.DateTimeField(

        auto_now_add=True
    )


    def __str__(self):

        return self.user.username