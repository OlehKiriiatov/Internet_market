from django.shortcuts import render

def delivery(request):
    return render(request, 'orders/delivery.html')
def complited(request):
    return render(request, 'orders/complited.html')
def cart(request):
    return render(request, 'orders/cart.html')
