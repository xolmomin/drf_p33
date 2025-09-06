from django.contrib import admin

from apps.models import Category


@admin.register(Category)
class CategoryModelAdmin(admin.ModelAdmin):
    pass
