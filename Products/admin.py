from django import forms
from django.contrib import admin
from .models import *

class ProductAdmin(admin.ModelAdmin):
  list_display = (
        'product_name',
        'original_price',
        'offer_price',
        'is_available'
    )
  prepopulated_fields = {'slug': ('product_name',)}

class ProductVariationForm(forms.ModelForm):
    class Meta:
        model = ProductVariation
        fields = '__all__'
        widgets = {
            'sizes': forms.CheckboxSelectMultiple(),  # ✅ checkboxes for sizes
        }

class ProductVariationAdmin(admin.ModelAdmin):
    form = ProductVariationForm
    list_display = ('product', 'stock', 'is_active')

admin.site.register(Product, ProductAdmin)
admin.site.register(ProductVariation, ProductVariationAdmin)
admin.site.register(Size)
