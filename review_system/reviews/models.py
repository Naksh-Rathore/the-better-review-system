from django.db import models
from django.core.validators import MaxLengthValidator, MaxValueValidator, MinValueValidator
from django.contrib.auth.models import User

from companies.models import Company

class Review(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    company = models.ForeignKey(Company, on_delete=models.CASCADE)

    title = models.CharField(max_length=50)
    body = models.TextField(max_length=255, validators=[MaxLengthValidator(255)])

    rating = models.DecimalField(
        default=10.0,
        validators=[MinValueValidator(0.0), MaxValueValidator(10.0)],
        max_digits=3,
        decimal_places=1,
    )