from django.contrib import admin
from .models import Post
admin.site.site_header = "MindBharta administration"

@admin.register(Post)
# Register your models here.
class PostAdmin(admin.ModelAdmin):
    list_display = ['title','content','image','created_at','updated_at']
