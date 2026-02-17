from django.contrib.auth.forms import UserCreationForm, UserChangeForm
# formularios de criacao de usuario e de alteracao de usuario

from .models import CustomUsuario

class CustomUsuarioCreateForm(UserCreationForm):
    class Meta:
        model = CustomUsuario
        fields = ('email', 'first_name', 'last_name', 'fone')

    def save(self, commit=True):
        user = super().save(commit=False)

        user.email = self.cleaned_data['email']
        if commit:
            user.save()
        return user
    
    def clean_username(self):
        return self.cleaned_data.get('email')
    
class CustomUsuarioChangeForm(UserChangeForm):
    class Meta:
        model = CustomUsuario
        fields = ('first_name', 'last_name', 'fone')
