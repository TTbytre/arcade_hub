from django.conf import settings
from django.db import models


class GameScore(models.Model):
    GAME_CHOICES = [
        ('reaction', 'Реакция (мс)'),
        ('math', 'Быстрый счёт (очки)'),
    ]

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='game_scores',
    )
    game = models.CharField(max_length=20, choices=GAME_CHOICES)
    score = models.IntegerField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.user.username} — {self.get_game_display()}: {self.score}"