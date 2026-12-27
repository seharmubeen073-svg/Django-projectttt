from django.contrib import admin
from .models import Product, ContactMessage, Category

admin.site.register(Product)
admin.site.register(ContactMessage)
admin.site.register(Category)