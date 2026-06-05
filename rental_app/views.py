from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import login, authenticate, logout
from django.contrib import messages
from .models import Car, Booking
from datetime import datetime

def home(request):
    # Fetch all available cars using the clean Django ORM syntax
    cars = Car.objects.filter(availability=True)
    return render(request, 'home.html', {'cars': cars})

def register_user(request):
    if request.method == 'POST':
        # Grab data from incoming POST payload
        u_name = request.POST['username']
        email = request.POST['email']
        pass_w = request.POST['password']
        
        if User.objects.filter(username=u_name).exists():
            messages.error(request, "Username is already taken.")
            return redirect('register')
            
        # Creates user account and safely hashes the password behind the scenes
        user = User.objects.create_user(username=u_name, email=email, password=pass_w)
        login(request, user)
        messages.success(request, "Registration successful!")
        return redirect('customer_dashboard')
    return render(request, 'register.html')

def customer_dashboard(request):
    if not request.user.is_authenticated:
        return redirect('login')
        
    # Fetch data specific to the logged-in customer
    my_bookings = Booking.objects.filter(user=request.user)
    available_cars = Car.objects.filter(availability=True)
    
    context = {
        'bookings': my_bookings,
        'cars': available_cars
    }
    return render(request, 'customer_dashboard.html', context)

def book_car(request):
    if request.method == 'POST' and request.user.is_authenticated:
        car_id = request.POST['car_id']
        start_str = request.POST['start_date']
        end_str = request.POST['end_date']
        
        start_date = datetime.strptime(start_str, '%Y-%m-%d').date()
        end_date = datetime.strptime(end_str, '%Y-%m-%d').date()
        days = (end_date - start_date).days
        
        car = Car.objects.get(id=car_id)
        total_bill = car.rent_per_day * days
        
        # Save structural database record
        Booking.objects.create(
            user=request.user,
            car=car,
            start_date=start_date,
            end_date=end_date,
            total_amount=total_bill,
            status='Approved'
        )
        
        # Update asset tracking state flag
        car.availability = False
        car.save()
        
        messages.success(request, "Reservation successfully recorded!")
    return redirect('customer_dashboard')