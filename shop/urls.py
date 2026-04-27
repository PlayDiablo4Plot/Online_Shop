from django.urls import path
from .views import *

app_name = 'shop'

urlpatterns = [
    path('add_product/', add_product, name='add_product'),
    path('all_products/', get_all_products, name='get_all_products'),
]