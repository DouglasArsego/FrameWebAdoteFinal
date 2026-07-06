from django.db import models

class Dog(models.Model):
    SIZE_CHOICES = [
        ('Pequeno', 'Pequeno'),
        ('Médio', 'Médio'),
        ('Grande', 'Grande'),
    ]
    
    GENDER_CHOICES = [
        ('Macho', 'Macho'),
        ('Fêmea', 'Fêmea'),
    ]

    name = models.CharField(max_length=100, verbose_name="Nome")
    breed = models.CharField(max_length=100, verbose_name="Raça")
    age = models.CharField(max_length=50, verbose_name="Idade")
    gender = models.CharField(max_length=20, choices=GENDER_CHOICES, verbose_name="Gênero")
    size = models.CharField(max_length=20, choices=SIZE_CHOICES, verbose_name="Porte")
    image = models.ImageField(upload_to='dogs/', null=True, blank=True, verbose_name="Foto (Upload)")
    image_url = models.URLField(max_length=500, null=True, blank=True, verbose_name="Ou URL da Foto")
    description = models.TextField(verbose_name="Descrição / História")
    temperament = models.CharField(max_length=255, verbose_name="Temperamentos", help_text="Separe por vírgula (ex: Dócil, Brincalhão)")
    vaccinated = models.BooleanField(default=False, verbose_name="Vacinado")
    neutered = models.BooleanField(default=False, verbose_name="Castrado")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-id']
        verbose_name = "Cão"
        verbose_name_plural = "Cães"

    def __str__(self):
        return self.name

    def get_temperament_list(self):
        if self.temperament:
            return [t.strip() for t in self.temperament.split(',')]
        return []

    def get_image_url(self):
        if self.image:
            return self.image.url
        if self.image_url:
            return self.image_url
        return '/static/images/default-dog.png'

    def get_gender_class(self):
        if self.gender == 'Macho':
            return 'gender-macho'
        elif self.gender == 'Fêmea':
            return 'gender-femea'
        return ''

    def get_size_class(self):
        if self.size == 'Pequeno':
            return 'size-pequeno'
        elif self.size == 'Médio':
            return 'size-medio'
        elif self.size == 'Grande':
            return 'size-grande'
        return ''

    def get_age_class(self):
        import re
        age_str = self.age.lower()
        if 'mes' in age_str or 'mês' in age_str:
            return 'age-filhote'
        
        # Procura por números na string de idade
        match = re.search(r'\d+', age_str)
        if match:
            val = int(match.group())
            if 'ano' in age_str and val <= 2:
                return 'age-filhote'
        return 'age-adulto'
