from django.contrib import admin
from .models import Product, Order, ContactQuery

# Register your models here.


admin.site.register(Product)
admin.site.register(Order)
admin.site.register(ContactQuery)