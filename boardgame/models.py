
import uuid
from django.db import models
from django.conf import settings


class GameEvent(models.Model):
    title = models.CharField(max_length=100)
    game_name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    location = models.CharField(max_length=200, blank=True)
    postal_code = models.CharField(max_length=10, blank=True)

    organizer = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='organized_events'
    )

    invite_token = models.UUIDField(
        default=uuid.uuid4,
        unique=True,
        editable=False
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class EventDate(models.Model):
    event = models.ForeignKey(
        GameEvent,
        on_delete=models.CASCADE,
        related_name='event_dates'
    )
    date = models.DateField()

    class Meta:
        unique_together = ('event', 'date')
        ordering = ['date']

    def __str__(self):
        return f'{self.event.title} - {self.date}'


class Availability(models.Model):

    class TimeSlot(models.TextChoices):
        MORNING = 'morning', '上午'
        AFTERNOON = 'afternoon', '下午'
        EVENING = 'evening', '晚上'

    class Status(models.TextChoices):
        AVAILABLE = 'available', '有空'
        UNAVAILABLE = 'unavailable', '没空'
        MAYBE = 'maybe', '未确定'

    event_date = models.ForeignKey(
        EventDate,
        on_delete=models.CASCADE,
        related_name='availabilities'
    )

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )

    time_slot = models.CharField(
        max_length=20,
        choices=TimeSlot.choices
    )

    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.MAYBE
    )

    class Meta:
        unique_together = ('event_date', 'user', 'time_slot')

    def __str__(self):
        return f'{self.user} - {self.event_date} - {self.time_slot}'


class Invitation(models.Model):

    class Status(models.TextChoices):
        PENDING = 'pending', '待邀请'
        ACCEPTED = 'accepted', '已接受'
        DECLINED = 'declined', '已拒绝'

    event = models.ForeignKey(
        GameEvent,
        on_delete=models.CASCADE,
        related_name='invitations'
    )

    inviter = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='sent_invitations'
    )

    invited_user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name='received_invitations'
    )

    invited_email = models.EmailField(blank=True)

    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.PENDING
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'Invitation: {self.event.title}'
