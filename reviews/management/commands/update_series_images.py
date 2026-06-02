from django.core.management.base import BaseCommand
from reviews.models import WebSeries
import os
from django.conf import settings

class Command(BaseCommand):
    help = 'Updates series with static images from the static folder'

    def handle(self, *args, **options):
        # Get all series
        series_list = WebSeries.objects.all()
        
        # Get list of image files in the static folder
        static_path = os.path.join(settings.BASE_DIR, 'reviews', 'static', 'reviews', 'images')
        image_files = [f for f in os.listdir(static_path) if f.endswith(('.jpg', '.png', '.jpeg', '.gif'))]
        
        self.stdout.write(f"Found {len(image_files)} images in static folder")
        
        # Map series titles to image files (case insensitive partial match)
        updated_count = 0
        for series in series_list:
            title_lower = series.title.lower()
            
            # Try to find a matching image
            for img_file in image_files:
                # Remove extension and convert to lowercase for comparison
                img_name = os.path.splitext(img_file)[0].lower()
                
                # Check if image name contains series title or vice versa
                if img_name in title_lower or title_lower in img_name:
                    series.static_image = img_file
                    series.save()
                    updated_count += 1
                    self.stdout.write(f"Updated {series.title} with image {img_file}")
                    break
        
        self.stdout.write(self.style.SUCCESS(f'Successfully updated {updated_count} series with static images'))

