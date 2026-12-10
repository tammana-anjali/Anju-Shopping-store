from django.urls import path
from . import views

urlpatterns = [
    path('',views.product_list, name='product_list'),
    path('login/', views.login_page, name='login'),
    path('register/', views.register_page, name='register'),
    path('cart/add/<int:product_id>/', views.add_to_cart, name='add_to_cart'),
    path('cart/', views.view_cart, name='view_cart'),
    path('cart/remove/<int:product_id>/', views.remove_from_cart, name='remove_from_cart'),
    path('checkout/', views.checkout, name='checkout'),
    path('order-history/',views.order_history, name='order_history',),
    path('cancel-order/<int:order_id>/', views.cancel_order, name='cancel_order'),
]  