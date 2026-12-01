from django.contrib import admin

from .models import Post


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
	list_display = ('title', 'author', 'featured', 'created_at')
	list_filter = ('featured', 'created_at')
	prepopulated_fields = {'slug': ('title',)}
