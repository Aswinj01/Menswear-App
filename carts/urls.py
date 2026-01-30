from django.urls import path
from . import views

urlpatterns = [
  path('cart/', views.cart, name='cart'),
  path('add/<int:product_id>/', views.add_cart, name='add_cart'),
  path('remove/<int:item_id>/', views.remove_cart, name='remove_cart'),
  path('decrease/<int:item_id>/', views.decrease_cart, name='decrease_cart'),

]


