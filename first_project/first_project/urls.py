"""
URL configuration for first_project project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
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
from first_app import views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", views.index, name="index"),  # Trang chính
    path("about/", views.about, name="about"),
    path("login/", views.login_register_view, name="login"),
    path("checkout/", views.checkout, name="checkout"),
    path('remove/<int:product_id>/', views.remove_from_cart, name='remove_from_cart'),
    path('thankyou/', views.thankyou, name='thankyou'),
    path('place_order/', views.place_order, name='place_order'),
    path('logout/', views.logout_view, name='logout'),
    path("shop/", include("first_app.urls")),  # Chỉ include shop URLs
]

