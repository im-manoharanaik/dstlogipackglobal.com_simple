
from django.contrib import admin
from django.utils.html import format_html
from .models import SiteSetting


# =====================================
# DJANGO ADMIN BRANDING
# =====================================

admin.site.site_header = "DST LOGIPACK GLOBAL"
admin.site.site_title = "DST Logipack Admin Portal"
admin.site.index_title = "Website Management Dashboard"


# =====================================
# SITE SETTINGS ADMIN
# =====================================

@admin.register(SiteSetting)
class SiteSettingAdmin(admin.ModelAdmin):

    list_display = (
        "company_name",
        "logo_preview",
        "phone",
        "email",
        "updated_at",
    )

    readonly_fields = (
        "logo_preview",
        "updated_at",
    )

    fieldsets = (
        ("Company Branding", {
            "fields": (
                "company_name",
                "tagline",
                "logo",
                "logo_preview",
            )
        }),

        ("Contact Information", {
            "fields": (
                "phone",
                "whatsapp_number",
                "email",
                "address",
            )
        }),

        ("Website Information", {
            "fields": (
                "website_url",
                "website_display",
            )
        }),

        ("System Information", {
            "fields": (
                "updated_at",
            )
        }),
    )

    def logo_preview(self, obj):
        if obj and obj.logo:
            return format_html(
                '<img src="{}" style="max-height:70px; max-width:200px; object-fit:contain;" />',
                obj.logo.url
            )
        return "No logo uploaded"

    logo_preview.short_description = "Logo Preview"

    def has_add_permission(self, request):
        return not SiteSetting.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False
