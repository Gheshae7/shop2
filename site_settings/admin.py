from django.contrib import admin
from .models import FooterBox, FooterLink, SiteSettings, QuestionAnswer, Feature, Ticker, HeroSection, SpecialOffer, QuickSearch, HelpCard
# Register your models here.


class FooterLinkInlineStackedInline(admin.StackedInline):
    model = FooterLink
    extra = 1


@admin.register(FooterBox)
class FooterBoxAdmin(admin.ModelAdmin):
    list_display = ("name", "is_active", "updated_at", "created_at",)
    list_filter = ("created_at", "updated_at", "is_active",)
    list_editable = ("is_active",)
    readonly_fields = ("updated_at", "created_at",)
    date_hierarchy = "created_at"
    search_fields = ("name", "is_active",)
    inlines = (FooterLinkInlineStackedInline,)
    
    
@admin.register(FooterLink)
class FooterLinkAdmin(admin.ModelAdmin):
    list_display = ("name", "footer_box__name", "url", "is_active", "updated_at", "created_at",)
    list_filter = ("created_at", "updated_at", "is_active",)
    list_editable = ("is_active",)
    readonly_fields = ("updated_at", "created_at",)
    date_hierarchy = "created_at"
    search_fields = ("name", "is_active", "footer_box__name")
    
    
@admin.register(SiteSettings)
class SiteSettingsAdmin(admin.ModelAdmin):
    list_display = ("name", "is_active", "updated_at", "created_at",)
    list_filter = ("created_at", "updated_at", "is_active",)
    list_editable = ("is_active",)
    readonly_fields = ("updated_at", "created_at",)
    date_hierarchy = "created_at"
    search_fields = ("name", "is_active",)
    
    
@admin.register(QuestionAnswer)
class QuestionAnswerAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "question",
        "product__name",
        "position",
        "is_active",
        "emoji",
        "updated_at",
        "created_at",
    )
    list_filter = (
        "created_at",
        "updated_at",
        "is_active",
        "position",
    )
    readonly_fields = (
        "updated_at",
        "created_at",
    )
    date_hierarchy = "created_at"
    search_fields = (
        "question",
        "answer",
        "emoji",
        "position",
        "product__name"
    )
    list_editable = (
        "position",
    )


@admin.register(Feature)
class FeatureAdmin(admin.ModelAdmin):
    list_display = (
        "pk",
        "emoji",
        "position",
        "is_active",
        "updated_at",
        "created_at",
    )
    list_filter = (
        "created_at",
        "updated_at",
        "is_active",
        "emoji",
    )
    readonly_fields = (
        "updated_at",
        "created_at",
    )
    date_hierarchy = "created_at"
    list_editable = ("emoji", "position")
    search_fields = (
        "title",
        "description",
        "emojy",
    )
  
  
@admin.register(Ticker)
class TickerAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "is_active",
        "updated_at",
        "created_at",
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
        "title",
    )
     
     
@admin.register(HeroSection)
class HeroSectionAdmin(admin.ModelAdmin):
    list_display = (
        "short_title",
        "id",
        "is_active",
        "btn_text",
        "updated_at",
        "created_at",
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
        "btn_text",
        "short_title",
        "main_title",
    )
    list_editable = (
        "is_active",
    )
    

@admin.register(SpecialOffer)
class SpecialOfferAdmin(admin.ModelAdmin):
    list_display = (
        "main_title",
        "id",
        "is_active",
        "btn_text",
        "updated_at",
        "created_at",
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
        "btn_text",
        "short_title",
        "main_title",
    )
    list_editable = (
        "is_active",
    )
    

@admin.register(QuickSearch)
class QuickSearchAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "priority",
        "emoji",
        "is_active",
        "updated_at",
        "created_at",
    )
    list_filter = (
        "created_at",
        "updated_at",
        "is_active",
        "priority",
    )
    readonly_fields = (
        "updated_at",
        "created_at",
    )
    date_hierarchy = "created_at"
    search_fields = (
        "is_active",
        "priority",
        "title",
    )
    list_editable = (
        "is_active",
        "priority",
        "emoji",
    )
    
    
@admin.register(HelpCard)
class HelpCardAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "emoji",
        "hidden_text",
        "is_active",
        "updated_at",
        "created_at",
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
        "emoji",
        "hidden_text",
    )
    list_editable = (
        "is_active",
        "hidden_text",
        "emoji",
    )    
