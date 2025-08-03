from django.urls import path
from .views import *

urlpatterns = [
    # Customer paths
    path('', customer_list_view, name='customerlist'),
    path('create/', customer_view, name='customer_create'),
    path('update/<int:pk>/', customer_view, name='customer_update'),
    path('delete/<int:pk>/', customer_delete_view, name='customer_delete'),

    # Order paths
    path('order/<int:customer_id>/', order_list_view, name='orderlist'),
    path('order/update/<int:pk>/', order_create_View, name='order_update'),
    path('order/create/<int:customer_id>/', order_create_View, name='order_create'),
    path('order/delete/<int:pk>/', order_delete_view, name='order_delete'),
]
