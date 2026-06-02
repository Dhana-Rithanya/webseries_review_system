from django.contrib import admin
from .models import WebSeries, Review

class WebSeriesAdmin(admin.ModelAdmin):
    list_display = ('title', 'language', 'genre', 'rating', 'seasons', 'episodes')
    list_filter = ('language', 'genre')
    search_fields = ('title', 'description', 'director', 'cast')
    fieldsets = (
        ('Basic Information', {
            'fields': ('title', 'description', 'image', 'rating')
        }),
        ('Classification', {
            'fields': ('language', 'genre', 'theme', 'platform')
        }),
        ('Production Details', {
            'fields': ('director', 'cast', 'release_date', 'seasons', 'episodes')
        }),
    )

class ReviewAdmin(admin.ModelAdmin):
    list_display = ('series', 'user', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('content', 'user__username', 'series__title')

admin.site.register(WebSeries, WebSeriesAdmin)
admin.site.register(Review, ReviewAdmin)
