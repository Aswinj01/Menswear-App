from django.contrib import admin
from .models import *

class ProductAdmin(admin.ModelAdmin):
  list_display = (
        'product_name',
        'original_price',
        'offer_price',
        'stock',
        'is_available'
    )
  prepopulated_fields = {'slug': ('product_name',)}

admin.site.register(Product, ProductAdmin)
