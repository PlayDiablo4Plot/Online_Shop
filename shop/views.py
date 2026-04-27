# Global
from django.shortcuts import render, redirect

# Local
from .models import *
from .forms import *


def add_product(request):
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)
        
        if form.is_valid():
            # Создаем объект продукта, но не сохраняем в БД (commit=False)
            product = form.save(commit=False)

            # достаём user-а  через request.user
            current_user = request.user

            # Достаем seller_id через фильтрацию по user у модели Seller
            seller_info = Seller.objects.get(user=current_user)
            
            # у объекта product выставляем поле seller_id"
            product.seller_id = seller_info

            # сохранение продукта
            product.save()

            image_file = form.cleaned_data.get('main_image')
            if image_file:
                ProductImages.objects.create(
                    product_id=product, 
                    image=image_file,
                    is_main=True
                )

            return redirect('shop:get_all_products')
    else:
        form = ProductForm()
        
    return render(request, 'add_product.html', {'form': form})



def get_all_products(request):
    all_products = Product.objects.all()
    return render(request, 'all_products.html', {'all_products': all_products})


def test():
    print('Hello World')



####################################################################################################
# Альтернативный споспоб

'''

def add_product(request):
    if request.method == 'POST':
        form = ProductForm(request.POST)
        if form.is_valid():
            product = form.save(commit=False)
            
            return redirect('shop:get_all_products')
    else:
        form = ProductForm()
    return render(request, 'add_product.html', {'form': form})



def get_all_products(request):
    if request.method == 'POST':
        ...
    else:
        all_products = Product.objects.all()
    return render(request, 'all_products.html', {'all_products': all_products})
    
    
    
    
    
def add_product(request):
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)
        
        if form.is_valid():
            title = form.cleaned_data['title']
            price = form.cleaned_data['price']
            seller = form.cleaned_data['seller']
            
            category = form.cleaned_data.get('category')
            description = form.cleaned_data.get('description')
            stock_units = form.cleaned_data.get('stock_units')
            discount = form.cleaned_data.get('discount')
            image_file = form.cleaned_data.get('main_image')

            product_instance = Product.objects.create(
                title=title,
                category_id=category,
                seller_id=seller,
                description=description,
                price=price,
                stock_units=stock_units,
                discount=discount
            )

            if image_file:
                ProductImages.objects.create(
                    product_id=product_instance, 
                    image=image_file,
                    is_main=True
                )


            return redirect('shop:get_all_products')
    else:
        form = ProductForm()
    
    return render(request, 'add_product.html', {'form': form})

'''


