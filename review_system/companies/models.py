from django.db import models
from django.core.validators import MaxValueValidator, MinValueValidator
from django.contrib.auth.models import User

# For updating the average rating when a review is added or deleted, use signals
# https://docs.djangoproject.com/en/6.1/topics/signals/
class Company(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True)

    image = models.ImageField()
    name = models.CharField(max_length=25)
    
    motto = models.CharField(max_length=50, blank=True, null=True)
    description = models.TextField()

    website = models.URLField(max_length=255, blank=True, null=True)

    rating = models.DecimalField(
        default=10.0,
        validators=[MinValueValidator(0.0), MaxValueValidator(10.0)],
        max_digits=3,
        decimal_places=1,
    )

    updated = models.DateTimeField(auto_now=True)
    created = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name