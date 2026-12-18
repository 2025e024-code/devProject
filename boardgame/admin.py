
from django.contrib import admin
from .models import GameEvent, EventDate, Availability, Invitation


@admin.register(GameEvent)
class GameEventAdmin(admin.ModelAdmin):
    list_display = ('title', 'game_name', 'organizer', 'location', 'created_at')
    search_fields = ('title', 'game_name', 'location')


@admin.register(EventDate)
class EventDateAdmin(admin.ModelAdmin):
    list_display = ('event', 'date')
    list_filter = ('date',)


@admin.register(Availability)
class AvailabilityAdmin(admin.ModelAdmin):
    list_display = ('event_date', 'user', 'time_slot', 'status')
    list_filter = ('time_slot', 'status')


@admin.register(Invitation)
class InvitationAdmin(admin.ModelAdmin):
    list_display = ('event', 'inviter', 'invited_user', 'status')
    list_filter = ('status',)
