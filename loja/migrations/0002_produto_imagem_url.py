from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("loja", "0001_initial"),
    ]

    operations = [
        migrations.AddField(
            model_name="produto",
            name="imagem_url",
            field=models.URLField(blank=True, help_text="Usado quando não há imagem enviada", max_length=500, verbose_name="link da imagem"),
        ),
    ]
