from django.shortcuts import render, get_object_or_404
from .models import Product, ProductVariation
from .models import Category, Product



def category_products(request, category_slug):
    category = get_object_or_404(Category, slug=category_slug)

    products = Product.objects.filter(
        category=category,
        is_available=True
    )

    # Attach stock from ProductVariation
    for product in products:
        variation = ProductVariation.objects.filter(
            product=product,
            is_active=True
        ).first()

        product.stock = variation.stock if variation else 0

    context = {
        'category': category,
        'products': products,
    }

    return render(request, 'products/products.html', context)



# Products/views.py

from django.shortcuts import render, get_object_or_404
from .models import Product, ProductVariation

def product_detail(request, category_slug, product_slug):
    product = get_object_or_404(
        Product,
        category__slug=category_slug,
        slug=product_slug,
        is_available=True
    )

    variation = ProductVariation.objects.filter(
        product=product,
        is_active=True
    ).first()

    sizes = variation.sizes.all() if variation else []
    stock = variation.stock if variation else 0

    context = {
        'product': product,
        'sizes': sizes,
        'stock': stock,
        'variation': variation,
    }

    return render(request, 'products/product_detail.html', context)
