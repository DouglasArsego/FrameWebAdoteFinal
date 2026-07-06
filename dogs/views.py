from django.shortcuts import render, redirect, get_object_or_404
from django.conf import settings
from django.contrib import messages
from .models import Dog
from .forms import DogForm

def index(request):
    dogs = Dog.objects.all()
    is_offline = 'sqlite3' in settings.DATABASES['default']['ENGINE']
    return render(request, 'index.html', {
        'dogs': dogs,
        'is_offline': is_offline,
    })

def admin_dashboard(request):
    dogs = Dog.objects.all()
    is_offline = 'sqlite3' in settings.DATABASES['default']['ENGINE']
    
    # Métricas
    total_dogs = dogs.count()
    total_vaccinated = dogs.filter(vaccinated=True).count()
    total_neutered = dogs.filter(neutered=True).count()
    total_males = dogs.filter(gender='Macho').count()
    total_females = dogs.filter(gender='Fêmea').count()
    
    # Porcentagem de vacinados/castrados
    pct_vaccinated = round((total_vaccinated / total_dogs) * 100) if total_dogs > 0 else 0
    pct_neutered = round((total_neutered / total_dogs) * 100) if total_dogs > 0 else 0

    return render(request, 'admin_dashboard.html', {
        'dogs': dogs,
        'is_offline': is_offline,
        'stats': {
            'total': total_dogs,
            'vaccinated': total_vaccinated,
            'neutered': total_neutered,
            'males': total_males,
            'females': total_females,
            'pct_vaccinated': pct_vaccinated,
            'pct_neutered': pct_neutered,
        }
    })

def dog_create(request):
    if request.method == 'POST':
        form = DogForm(request.POST, request.FILES)
        if form.is_valid():
            dog = form.save()
            messages.success(request, f'Cãozinho "{dog.name}" cadastrado com sucesso!')
            return redirect('admin_dashboard')
        else:
            messages.error(request, 'Erro ao cadastrar cãozinho. Por favor, verifique os campos.')
    else:
        form = DogForm()
        
    return render(request, 'dog_form.html', {
        'form': form,
        'action': 'Cadastrar',
    })

def dog_update(request, pk):
    dog = get_object_or_404(Dog, pk=pk)
    if request.method == 'POST':
        form = DogForm(request.POST, request.FILES, instance=dog)
        if form.is_valid():
            form.save()
            messages.success(request, f'Perfil de "{dog.name}" atualizado com sucesso!')
            return redirect('admin_dashboard')
        else:
            messages.error(request, 'Erro ao atualizar cãozinho. Por favor, verifique os campos.')
    else:
        form = DogForm(instance=dog)
        
    return render(request, 'dog_form.html', {
        'form': form,
        'action': 'Editar',
        'dog': dog,
    })

def dog_delete(request, pk):
    dog = get_object_or_404(Dog, pk=pk)
    # Permite deleção direta por GET ou POST para simplificar a apresentação do aluno
    name = dog.name
    dog.delete()
    messages.success(request, f'Cãozinho "{name}" removido com sucesso.')
    return redirect('admin_dashboard')
