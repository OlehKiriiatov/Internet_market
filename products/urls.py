from django.urls import path
from products.views import catalog

urlpatterns = [
    path('', catalog, name='catalog'),
]