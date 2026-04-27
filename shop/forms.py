from django import forms
from django.core.exceptions import ValidationError
from .models import *

class ProductForm(forms.ModelForm):
    main_image = forms.ImageField(label='Главное фото товара', required=False)
    
    class Meta:
        model = Product
        fields =  '__all__' ## берет все поля из класса
        exclude = ['seller_id']  ## берет все поля кроме указанного


    def clean_price(self):
            price = self.cleaned_data.get('price')
            
            if price is not None and price <= 0:
                raise ValidationError("Цена должна быть больше нуля.")
            
            return price

    def clean_stock_units(self):
            stock_units = self.cleaned_data.get('stock_units')
            
            if stock_units is not None and stock_units <= 0:
                raise ValidationError("Количество должно быть больше нуля.")
            
            return stock_units
        
    def clean_description(self):
            description = self.cleaned_data.get('description')
            
            if not description or len(description) < 50:
                raise ValidationError("Внесите описание.")
            
            return description
    



####################################################################################################
# Альтернативный споспоб

'''
class ProductForm(forms.Form):
    class Meta:
        model = Product
        fields =  '__all__' ## берет все поля из класса
        exlude = ['seller_id']  ## берет все поля кроме указанного
        
        
        
        
        
class ProductForm(forms.Form):
    title = forms.CharField(max_length=255, label='Название товара')
    catry = forms.ModelChoiceField(queryset=Category.objects.all(), label='Категория')
    seller = forms.ModelChoiceField(queryset=Seller.objects.all(), label='Продавец')
    description = forms.CharField(widget=forms.Textarea, label='Описание')
    price = forms.DecimalField(max_digits=10, decimal_places=2, label='Цена')
    stock_units = forms.IntegerField(label='Количество на складе')
    discount = forms.IntegerField(initial=0, label='Скидка (%)')
    main_image = forms.ImageField(label='Главное фото товара', required=False)


'''
    
