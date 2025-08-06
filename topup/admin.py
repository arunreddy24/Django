from django.contrib import admin
from .models import Game, TopUpProduct, TopUpOrder


@admin.register(Game)
class GameAdmin(admin.ModelAdmin):
    list_display = ['name', 'game_id', 'is_active', 'created_at']
    list_filter = ['is_active', 'created_at']
    search_fields = ['name', 'game_id']
    ordering = ['-created_at']


@admin.register(TopUpProduct)
class TopUpProductAdmin(admin.ModelAdmin):
    list_display = ['name', 'game', 'price', 'in_game_currency', 'created_at']
    list_filter = ['game', 'created_at']
    search_fields = ['name', 'game__name']
    ordering = ['-created_at']


@admin.register(TopUpOrder)
class TopUpOrderAdmin(admin.ModelAdmin):
    list_display = ['id', 'user_email', 'product', 'status', 'created_at']
    list_filter = ['status', 'created_at', 'product__game']
    search_fields = ['user_email', 'product__name']
    ordering = ['-created_at']
    readonly_fields = ['created_at', 'updated_at']
