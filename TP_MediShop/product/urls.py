from django.urls import path
from . import views

urlpatterns = [
    path('products/', views.get_products),
    path('products/new/', views.new_product),
    path('products/<int:pk>/', views.get_product),
    path('products/<int:pk>/update/', views.update_product),
    path('products/<int:pk>/delete/', views.delete_product),
]