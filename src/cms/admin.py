from django.contrib import admin
from .models import BlockBanner, Promo, Gallery, SEO
from django.utils.html import format_html

@admin.register(BlockBanner)
class BlockBannerAdmin(admin.ModelAdmin):
    list_display = ('url', 'text')


