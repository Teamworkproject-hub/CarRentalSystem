from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('', views.home, name='home'),
    path('register/', views.register_user, name='register'),
    path('dashboard/', views.customer_dashboard, name='customer_dashboard'),
    path('book/', views.book_car, name='book_car'),
    
    # Use Django's pre-made built-in structural login/logout views to save time
    path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='home'), name='logout'),
]