from django import forms
from django.contrib.auth.models import User
from .models import Profile
from main.models import SchoolClass


class RegisterForm(forms.ModelForm):
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={'placeholder': 'Пароль'})
    )
    username = forms.CharField(
        widget=forms.TextInput(attrs={'placeholder': 'Username'})
    )
    role = forms.ChoiceField(choices=Profile.ROLE_CHOICES)
    school_class = forms.ModelChoiceField(
        queryset=SchoolClass.objects.all(),
        required=False
    )

    class Meta:
        model = User
        fields = ['username', 'password', 'role', 'school_class']

    def clean(self):
        cleaned_data = super().clean()
        role = cleaned_data.get('role')
        school_class = cleaned_data.get('school_class')

        if role == 'student' and school_class is None:
            self.add_error('school_class', 'Выберите класс для ученика.')

        return cleaned_data