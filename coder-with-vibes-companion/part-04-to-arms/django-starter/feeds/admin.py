from django.contrib import admin

from .models import Feed, FeedItem, Subscriber


@admin.register(Feed)
class FeedAdmin(admin.ModelAdmin):
    list_display = ("name", "url", "created_at")
    search_fields = ("name", "url")


@admin.register(Subscriber)
class SubscriberAdmin(admin.ModelAdmin):
    list_display = ("email", "is_active", "created_at", "last_digest_sent_at")
    list_filter = ("is_active",)
    search_fields = ("email",)


@admin.register(FeedItem)
class FeedItemAdmin(admin.ModelAdmin):
    list_display = ("feed", "external_id", "fetched_at")
    list_filter = ("feed",)
    readonly_fields = ("raw_data",)
