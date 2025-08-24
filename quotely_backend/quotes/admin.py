from django.contrib import admin
from .models import Quote


@admin.register(Quote)
class QuoteAdmin(admin.ModelAdmin):
    list_display = ('id', 'author', 'owner', 'created_at')
    search_fields = ('text', 'author', 'owner__username')