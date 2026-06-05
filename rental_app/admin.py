from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Car, Booking

# Registering models instantly unlocks full CRUD controls in a clean UI
admin.site.register(Car)
admin.site.register(Booking)