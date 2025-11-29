from django.views.generic import TemplateView
from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import login
from django.core.mail import send_mail
from django.conf import settings
from .forms import ContactForm, EditorRegistrationForm, ModeratorRegistrationForm

class HomeView(TemplateView):
    template_name = 'core/pages/home.html'

class AboutView(TemplateView):
    template_name = 'core/pages/about.html'

class GalleryView(TemplateView):
    template_name = 'core/pages/gallery.html'

class FAQView(TemplateView):
    template_name = 'core/pages/faq.html'

def contact_view(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            try:
                send_mail(
                    subject=f'Contacto Steam Games: {form.cleaned_data["subject"]}',
                    message=f'''
Nombre: {form.cleaned_data["name"]}
Email: {form.cleaned_data["email"]}
Asunto: {form.cleaned_data["subject"]}

Mensaje:
{form.cleaned_data["message"]}
                    ''',
                    from_email=settings.DEFAULT_FROM_EMAIL,
                    recipient_list=[settings.CONTACT_EMAIL],
                    fail_silently=False,
                )
                messages.success(request, '¡Gracias por tu mensaje! Te contactaremos pronto.')
            except Exception as e:
                messages.error(request, f'Error al enviar el mensaje: {str(e)}')
            return redirect('core:contact')
    else:
        form = ContactForm()
    
    return render(request, 'core/pages/contact.html', {'form': form})

def register_editor(request):
    if request.method == 'POST':
        form = EditorRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, f'¡Bienvenido {user.username}! Te has registrado como Editor.')
            return redirect('core:home')
    else:
        form = EditorRegistrationForm()
    
    return render(request, 'core/pages/register.html', {
        'form': form,
        'user_type': 'Editor',
        'description': 'Regístrate como Editor para agregar y editar juegos en el catálogo.'
    })

def register_moderator(request):
    if request.method == 'POST':
        form = ModeratorRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, f'¡Bienvenido {user.username}! Te has registrado como Moderador.')
            return redirect('core:home')
    else:
        form = ModeratorRegistrationForm()
    
    return render(request, 'core/pages/register.html', {
        'form': form,
        'user_type': 'Moderador',
        'description': 'Regístrate como Moderador para gestionar y moderar el contenido del catálogo.'
    })