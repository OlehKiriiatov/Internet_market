from django.urls import path
from orders.views import delivery,cart,complited

urlpatterns = [
    path('cart/', cart, name='cart'),
    path('delivery/', delivery, name='delivery'),
    path('complited/', complited, name='complited'),
]