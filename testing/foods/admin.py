from django.contrib import admin

# Register your models here.
from .models import Food


class FoodAdmin(admin.ModelAdmin):
    list_display = ("name","foodType","price","rate")

admin.site.register(Food, FoodAdmin)
