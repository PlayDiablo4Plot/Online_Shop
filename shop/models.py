from django.db import models
from users.models import CustomerUser, Seller

# Create your models here.


class Category(models.Model):
    category_name = models.CharField(max_length=100)
    # наследованиеот самого себя 
    parent = models.ForeignKey(
        'self',
        on_delete=models.CASCADE,
        null=True,
        blank=True
    )

    def __str__(self):
        return self.category_name
    

class Product(models.Model):
    title = models.CharField(max_length=150)
    category_id = models.ForeignKey(
        Category, 
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    description = models.TextField()
    stock_units = models.PositiveBigIntegerField(default=0)
    seller_id = models.ForeignKey(Seller, on_delete=models.CASCADE)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    discount = models.PositiveIntegerField(default=0)


    @property
    def is_available(self):
        if self.stock_units > 0:
            return True
        else:
            return False

    def __str__(self):
        return self.title
    

class ProductImages(models.Model):
    product_id = models.ForeignKey(
        Product,  
        on_delete=models.CASCADE
    )
    image = models.ImageField(upload_to='Products/GalleryProduct/')
    is_main = models.BooleanField(default=False)

    def __str__(self):
        return f"Фото для товара: {self.product_id.title}"
    
    

class Cart(models.Model):
    user_id = models.ForeignKey(CustomerUser, on_delete=models.CASCADE)
    product_id = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveBigIntegerField(default=1)
    
   
    def total_price(self):
        return self.quantity * self.product_id.price - (self.product_id.price * self.product_id.discount)/100

    def __str__(self):
        return f"{self.user_id.username} - {self.product_id.title} * {self.quantity}: Total price {self.total_price}"
    



# Сделать возможным добавить несколько изображений к 
# ОДНОМУ товару + реализуйте поле, отвечающее за то,
# какая картинка у ТОВАРА является основной

# В модели заказа реализовать метод, который считает
# общую стоимость одного заказа

# В модели товара реализуйте метод, который проверяет 
# доступен ли товар для покупки (сделайте его через property)

# Расширьте модель товара и добавьте туда поле "Скидка"
# в соответсвие с этим у вас иземнится метод из второй задачи