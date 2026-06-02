from django.db import models
from django.contrib.auth.models import User

class WebSeries(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    language = models.CharField(max_length=100)
    genre = models.CharField(max_length=50, blank=True)
    rating = models.FloatField()
    image = models.ImageField(upload_to='series_images/', default='series_images/default.jpg')
    # Add a field for static image name
    static_image = models.CharField(max_length=255, blank=True, help_text="Name of image file in static/reviews/images folder")
    
    # New fields
    release_date = models.DateField(null=True, blank=True)
    director = models.CharField(max_length=100, blank=True)
    seasons = models.PositiveIntegerField(default=1)
    episodes = models.PositiveIntegerField(default=0)
    theme = models.CharField(max_length=100, blank=True)
    cast = models.TextField(blank=True, help_text="Enter cast members separated by commas")
    platform = models.CharField(max_length=50, blank=True, help_text="Streaming platform")

    def get_image_url(self):
        """Return the appropriate image URL (static or uploaded)"""
        if self.static_image:
            return f'reviews/images/{self.static_image}'
        elif self.image:
            return self.image.url
        else:
            return 'reviews/images/default.jpg'

    def __str__(self):
        return self.title

class Review(models.Model):
    series = models.ForeignKey(WebSeries, on_delete=models.CASCADE, related_name='reviews')
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"Review by {self.user.username} for {self.series.title}"
