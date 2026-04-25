from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('adminEmpresas', '0003_alter_empresaadmin_apellido_and_more'),
    ]

    operations = [
        migrations.AlterField(
            model_name='empresaadmin',
            name='contraseña',
            field=models.CharField(max_length=128),
        ),
    ]
