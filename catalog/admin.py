
from django.contrib import admin
from .models import Category, Tool


# Customize Django Admin Branding
admin.site.site_header = "UseWise Administration"
admin.site.site_title = "UseWise Admin"
admin.site.index_title = "Welcome to UseWise Dashboard"


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug')
    search_fields = ('name', 'slug')
    prepopulated_fields = {'slug': ('name',)}
    ordering = ('name',)


@admin.register(Tool)
class ToolAdmin(admin.ModelAdmin):
    list_display = (
        'name',
        'category',
        'is_featured',
        'created_at',
    )

    list_filter = ('category', 'is_featured')
    search_fields = (
        'name',
        'slug',
        'short_description',
    )

    prepopulated_fields = {'slug': ('name',)}

    list_editable = ('is_featured',)

    readonly_fields = ('created_at',)

    ordering = ('name',)
