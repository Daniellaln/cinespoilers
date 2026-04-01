from django.db import models

class Movie(models.Model):
    title = models.CharField(max_length=255)
    synopsis = models.TextField(blank=True)
    release_date = models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-release_date"]
        verbose_name = "Movie"
        verbose_name_plural = "Movies"

    def __str__(self):
        return self.title