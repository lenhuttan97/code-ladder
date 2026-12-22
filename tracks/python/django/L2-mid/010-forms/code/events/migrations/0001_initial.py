
from django.db import migrations, models


class Migration(migrations.Migration):

    initial = True

    dependencies = [
    ]

    operations = [
        migrations.CreateModel(
            name='Event',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('name', models.CharField(max_length=80, verbose_name='tên')),
                ('starts_on', models.DateField(verbose_name='ngày bắt đầu')),
                ('ends_on', models.DateField(verbose_name='ngày kết thúc')),
                ('seats', models.PositiveIntegerField(verbose_name='số chỗ')),
                ('is_featured', models.BooleanField(default=False, verbose_name='nổi bật')),
            ],
        ),
    ]
