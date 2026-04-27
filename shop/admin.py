from django.contrib import admin
from .models import *

# Register your models here.

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    model = Category
    list_display = ('category_name',)

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    model = Product
    # Что показывается в общем списке товаров
    list_display = ('title', 'category_id', 'stock_units', 'price', 'seller_id',)
    # По каким категориям можно кликнуть что бы перейти в редактор
    list_display_links = ('title',)
    # Поля которые можно редоктировать в самомо тексте
    list_editable = ('stock_units', 'price',)
    # Боковые фильтры
    list_filter = ('category_id', 'seller_id', )
    # поиск по тексиу 
    search_fields = ('title',)
    # групировка полей внутри карточки товара
    fieldsets = (
        ('Основная информация', {
            'fields': ('title', 'category_id', 'description', 'seller_id')
        }),
        ('Ценообразование и склад', {
            'fields': ('stock_units', 'price', 'discount'),
            'classes': ('collapse',)
        })
    )


@admin.register(Cart)
class CartAdmin(admin.ModelAdmin):
    model = Cart
    list_display = ('user_id', 'product_id', 'quantity')
    list_editable = ('quantity',)

@admin.register(ProductImages)
class ProductImagesAdmin(admin.ModelAdmin):
    model = ProductImages
    list_display = ('product_id', 'image', 'is_main')



# Задачи:
# 
# Зарегистрировать админку для приложения Users
# Доделать админку для Cart, ProductImages
# 
# Создать 5 пользователей, из них 3 продавца
# ---
# Расширить админку для ProductAdmin, чтобы можно
# было создать продукт
# Создайте 5 продуктов в разных категориях
# 
# Загрузите по 2 фотографии для каждого продукта
# Сделать view для вывода продуктов