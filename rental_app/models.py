from django.db import models

# Create your models here.
from django.db import models
from django.contrib.auth.models import User

class Car(models.Model):
    car_name = models.CharField(max_length=100)
    brand = models.CharField(max_length=100)
    model = models.CharField(max_length=50)
    year = models.IntegerField()
    rent_per_day = models.DecimalField(max_digits=10, decimal_places=2)
    image = models.ImageField(upload_to='cars/', default='default.jpg')
    availability = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.brand} {self.car_name} ({self.year})"

class Booking(models.Model):
    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Approved', 'Approved'),
        ('Cancelled', 'Cancelled'),
    ]
    # Links directly to Django's secure built-in user system
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    car = models.ForeignKey(Car, on_delete=models.CASCADE)
    start_date = models.DateField()
    end_date = models.DateField()
    total_amount = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Pending')

    def __str__(self):
        return f"Booking #{self.id} - {self.user.username} - {self.car.car_name}"