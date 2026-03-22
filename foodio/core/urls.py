from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('index.html', views.index, name='index_html'),
    path('menu.html', views.menu, name='menu'),
    path('cart.html', views.cart, name='cart'),
    path('login.html', views.login_view, name='login'),
    path('signup.html', views.signup, name='signup'),
    path('payment.html', views.payment, name='payment'),
    path('order-confirmation.html', views.order_confirmation, name='order_confirmation'),
]
