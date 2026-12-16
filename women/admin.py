from django.contrib import admin

from .models import Category, Women


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')
    list_display_links = ('id', 'name')
    search_fields = ('name',)


@admin.register(Women)
class WomenAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'cat', 'is_published', 'time_create')
    list_display_links = ('id', 'title')
    list_filter = ('is_published', 'cat')
    search_fields = ('title', 'content')
    list_select_related = ('cat',)
