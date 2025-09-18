from django.contrib import admin
from .models import Blog, Category, Tag, Comment

# Register your models here.


class BlogAdmin(admin.ModelAdmin):
    list_display = ("Title","Author","DateTime")

admin.site.register(Blog,BlogAdmin)
admin.site.register(Category)
admin.site.register(Tag)
admin.site.register(Comment)
