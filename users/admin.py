from django.contrib.auth.admin import UserAdmin
from django.contrib import admin
from .models import *


    
    
@admin.register(CustomerUser)
class CustomerUserAdmin(UserAdmin):
    model = CustomerUser
    list_display = ('username', 'email', 'role', 'phone_number')
    list_editable = ('role',)
    
    fieldsets = UserAdmin.fieldsets + (
        ('Доп. информация', {'fields': ('role', 'phone_number', 'photo')}),
    )
    
    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Доп. информация', {'fields': ('role', 'phone_number', 'photo', 'email')}),
    )

@admin.register(Seller)
class SellerAdmin(admin.ModelAdmin):
    model = Seller
    list_display = ('user', 'rating', 'balance')
    search_fields = ('user__username',)