from django.db import migrations, models
import django.db.models.deletion

def forwards_func(apps, schema_editor):
    # Clear any existing reviews to avoid potential issues
    Review = apps.get_model("reviews", "Review")
    Review.objects.all().delete()

class Migration(migrations.Migration):

    dependencies = [
        ('reviews', '0004_auto_20250529_1258'),
    ]

    operations = [
        migrations.RunPython(forwards_func),
        migrations.AlterField(
            model_name='review',
            name='series',
            field=models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='reviews', to='reviews.webseries'),
        ),
        migrations.AlterField(
            model_name='review',
            name='content',
            field=models.TextField(help_text='Your review content'),
        ),
    ]