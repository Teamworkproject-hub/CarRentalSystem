"""
URL configuration for car_rental_project project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
# CRITICAL IMPORTS FOR IMAGES:
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    # FIX: Removed the random '目でadmin' characters
    path('admin/', admin.site.urls),  # System default admin mount point
    
    path('', include('rental_app.urls')),  # Injects your application routes
]
# This line instructs Django to host your uploaded car photos when you're running locally
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)