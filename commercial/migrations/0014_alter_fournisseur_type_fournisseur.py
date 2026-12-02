from django.db import migrations, models

TYPE_FUSIONNE = 'Matières premières et Emballages'
ANCIENS_TYPES = ('Matières premières', 'Emballages')


def fusionner_types(apps, schema_editor):
    """Les types « Matières premières » et « Emballages » n'existent plus :
    les fournisseurs concernés passent au type fusionné."""
    Fournisseur = apps.get_model('commercial', 'Fournisseur')
    Fournisseur.objects.filter(type_fournisseur__in=ANCIENS_TYPES).update(type_fournisseur=TYPE_FUSIONNE)


class Migration(migrations.Migration):

    dependencies = [
        ('commercial', '0013_remove_client_a_visiter_apres'),
    ]

    operations = [
        migrations.AlterField(
            model_name='fournisseur',
            name='type_fournisseur',
            field=models.CharField(
                blank=True,
                choices=[
                    ('Matières premières et Emballages', 'Matières premières et Emballages'),
                    ('Équipements', 'Équipements'),
                    ('Divers', 'Divers'),
                ],
                default='Matières premières et Emballages',
                max_length=50,
                null=True,
            ),
        ),
        # Pas de retour en arrière possible sur les données fusionnées.
        migrations.RunPython(fusionner_types, migrations.RunPython.noop),
    ]
