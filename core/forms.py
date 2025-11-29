from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User, Group
from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout, Row, Column, Submit, HTML
from crispy_forms.bootstrap import Field

class ContactForm(forms.Form):
    name = forms.CharField(
        label='Nombre',
        max_length=100,
        required=True,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Tu nombre completo'
        })
    )
    
    email = forms.EmailField(
        label='Correo Electrónico',
        required=True,
        widget=forms.EmailInput(attrs={
            'class': 'form-control',
            'placeholder': 'tu@email.com'
        })
    )
    
    subject = forms.CharField(
        label='Asunto',
        max_length=200,
        required=True,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': '¿Sobre qué quieres contactarnos?'
        })
    )
    
    message = forms.CharField(
        label='Mensaje',
        required=True,
        widget=forms.Textarea(attrs={
            'class': 'form-control',
            'rows': 6,
            'placeholder': 'Escribe tu mensaje aquí...'
        })
    )
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper()
        self.helper.layout = Layout(
            Row(
                Column('name', css_class='form-group col-md-6 mb-3'),
                Column('email', css_class='form-group col-md-6 mb-3'),
                css_class='form-row'
            ),
            Field('subject', css_class='mb-3'),
            Field('message', css_class='mb-3'),
            Submit('submit', 'Enviar Mensaje', css_class='btn btn-steam btn-lg w-100')
        )
        self.helper.form_method = 'post'
        self.helper.form_class = 'needs-validation'

class EditorRegistrationForm(UserCreationForm):
    email = forms.EmailField(required=True, label='Correo Electrónico')
    first_name = forms.CharField(max_length=30, required=True, label='Nombre')
    last_name = forms.CharField(max_length=30, required=True, label='Apellido')
    
    class Meta:
        model = User
        fields = ('username', 'first_name', 'last_name', 'email', 'password1', 'password2')
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper()
        self.helper.layout = Layout(
            Field('username', css_class='mb-3'),
            Row(
                Column('first_name', css_class='form-group col-md-6 mb-3'),
                Column('last_name', css_class='form-group col-md-6 mb-3'),
                css_class='form-row'
            ),
            Field('email', css_class='mb-3'),
            Field('password1', css_class='mb-3'),
            Field('password2', css_class='mb-3'),
            Submit('submit', 'Registrarse como Editor', css_class='btn btn-steam btn-lg w-100')
        )
        self.helper.form_method = 'post'
    
    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data['email']
        user.first_name = self.cleaned_data['first_name']
        user.last_name = self.cleaned_data['last_name']
        if commit:
            user.save()
            group, created = Group.objects.get_or_create(name='Editor')
            if created:
                from django.contrib.auth.models import Permission
                from django.contrib.contenttypes.models import ContentType
                from games.models import Game
                
                content_type = ContentType.objects.get_for_model(Game)
                permissions = Permission.objects.filter(
                    content_type=content_type,
                    codename__in=['add_game', 'change_game', 'view_game']
                )
                group.permissions.set(permissions)
                group.save()
            
            user.groups.add(group)
            user.is_staff = True
            user.save()
        return user

class ModeratorRegistrationForm(UserCreationForm):
    email = forms.EmailField(required=True, label='Correo Electrónico')
    first_name = forms.CharField(max_length=30, required=True, label='Nombre')
    last_name = forms.CharField(max_length=30, required=True, label='Apellido')
    
    class Meta:
        model = User
        fields = ('username', 'first_name', 'last_name', 'email', 'password1', 'password2')
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper()
        self.helper.layout = Layout(
            Field('username', css_class='mb-3'),
            Row(
                Column('first_name', css_class='form-group col-md-6 mb-3'),
                Column('last_name', css_class='form-group col-md-6 mb-3'),
                css_class='form-row'
            ),
            Field('email', css_class='mb-3'),
            Field('password1', css_class='mb-3'),
            Field('password2', css_class='mb-3'),
            Submit('submit', 'Registrarse como Moderador', css_class='btn btn-steam btn-lg w-100')
        )
        self.helper.form_method = 'post'
    
    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data['email']
        user.first_name = self.cleaned_data['first_name']
        user.last_name = self.cleaned_data['last_name']
        if commit:
            user.save()
            group, created = Group.objects.get_or_create(name='Moderador')
            if created:
                from django.contrib.auth.models import Permission
                from django.contrib.contenttypes.models import ContentType
                from games.models import Game
                
                content_type = ContentType.objects.get_for_model(Game)
                permissions = Permission.objects.filter(
                    content_type=content_type,
                    codename__in=['view_game', 'change_game', 'delete_game']
                )
                group.permissions.set(permissions)
                group.save()
            
            user.groups.add(group)
            user.is_staff = True
            user.save()
        return user

