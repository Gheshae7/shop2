from django.contrib import admin
from .models import CompanyTimeline
# Register your models here.


@admin.register(CompanyTimeline)
class BlogCommentReactionAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "emoji",
        "is_active",
        "created_at",
        "updated_at",
    )
    list_filter = (
        "created_at",
        "updated_at",
        "is_active",
    )
    readonly_fields = (
        "updated_at",
        "created_at",
    )
    date_hierarchy = "created_at"
    search_fields = (
        "is_active",
        "title",
        "description",
    )
    list_editable = (
        "is_active",
    )