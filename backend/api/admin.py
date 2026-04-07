from django.contrib import admin
from .models import ChatSession, Message

@admin.register(ChatSession)
class ChatSessionAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'created_at', 'updated_at')
    list_filter = ('created_at',)
    search_fields = ('title',)
    readonly_fields = ('created_at', 'updated_at')
    ordering = ('-created_at',)


@admin.register(Message)
class MessageAdmin(admin.ModelAdmin):
    list_display = ('id', 'session', 'role', 'content_short', 'created_at')
    list_filter = ('role', 'created_at', 'session')
    search_fields = ('content',)
    readonly_fields = ('created_at',)
    ordering = ('session', 'created_at')

    def content_short(self, obj):
        """Show short preview of message content"""
        return (obj.content[:80] + '...') if len(obj.content) > 80 else obj.content
    content_short.short_description = 'Message'