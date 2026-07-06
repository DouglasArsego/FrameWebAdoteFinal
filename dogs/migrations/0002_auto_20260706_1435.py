from django.db import migrations

def seed_dogs(apps, schema_editor):
    Dog = apps.get_model('dogs', 'Dog')
    initial_dogs = [
        {
            'name': 'Max',
            'breed': 'SRD (Vira-lata)',
            'age': '2 anos',
            'gender': 'Macho',
            'size': 'Médio',
            'image_url': '/static/images/max.png',
            'description': 'Max é um companheiro incrivelmente leal e ativo. Ele adora correr no parque, brincar com bolinhas e é excelente com crianças. Está sempre pronto para uma nova aventura e busca uma família amorosa que possa acompanhar sua energia contagiante.',
            'temperament': 'Brincalhão, Dócil, Inteligente',
            'vaccinated': True,
            'neutered': True,
        },
        {
            'name': 'Luna',
            'breed': 'Golden Retriever',
            'age': '3 anos',
            'gender': 'Fêmea',
            'size': 'Grande',
            'image_url': '/static/images/luna.png',
            'description': 'Luna é a definição de doçura. Muito calma, carinhosa e paciente, ela se adapta muito bem a ambientes familiares e convive perfeitamente com outros animais de estimação. Ela ama receber carinho na barriga e tirar sonecas à tarde.',
            'temperament': 'Carinhoso, Calmo, Sociável',
            'vaccinated': True,
            'neutered': True,
        },
        {
            'name': 'Thor',
            'breed': 'Pastor Alemão',
            'age': '4 anos',
            'gender': 'Macho',
            'size': 'Grande',
            'image_url': '/static/images/thor.png',
            'description': 'Thor é um cão muito inteligente, obediente e protetor. Ele tem um forte instinto de lealdade e é o guardião perfeito para sua casa. Gosta de desafios mentais, aprender novos truques e fazer caminhadas longas ao ar livre.',
            'temperament': 'Protetor, Leal, Inteligente',
            'vaccinated': True,
            'neutered': False,
        },
        {
            'name': 'Bella',
            'breed': 'Poodle',
            'age': '1 ano',
            'gender': 'Fêmea',
            'size': 'Pequeno',
            'image_url': '/static/images/bella.png',
            'description': 'Bella é uma cachorrinha cheia de energia e curiosidade. Apesar de seu tamanho compacto, ela tem uma grande personalidade. Ela adora explorar novos cheiros, brincar com brinquedos sonoros e é extremamente apegada aos seus tutores.',
            'temperament': 'Energético, Brincalhão, Curioso',
            'vaccinated': False,
            'neutered': True,
        }
    ]
    
    for dog_data in initial_dogs:
        Dog.objects.get_or_create(
            name=dog_data['name'],
            defaults=dog_data
        )

def remove_seeded_dogs(apps, schema_editor):
    Dog = apps.get_model('dogs', 'Dog')
    Dog.objects.filter(name__in=['Max', 'Luna', 'Thor', 'Bella']).delete()

class Migration(migrations.Migration):

    dependencies = [
        ('dogs', '0001_initial'),
    ]

    operations = [
        migrations.RunPython(seed_dogs, remove_seeded_dogs),
    ]
