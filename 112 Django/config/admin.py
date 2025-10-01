from django.contrib import admin
from .models import Post

admin.site.register(Post)

from django.contrib import admin
from .models import Status, Post

@admin.register(Status)
class StatusAdmin(admin.ModelAdmin):
    list_display = ("name", "description")

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ("title", "author", "status", "created_at")
    list_filter = ("status", "created_at")
    search_fields = ("title", "content")

    from django.contrib import admin
from .models import Post, Status

@admin.register(Status)
class StatusAdmin(admin.ModelAdmin):
    prepopulated_fields = {"slug": ("name",)}
    list_display = ("name", "slug")

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    prepopulated_fields = {"slug": ("title",)}
    list_display = ("title", "author", "status", "created_at")
    list_filter = ("status", "author")
    search_fields = ("title", "content")