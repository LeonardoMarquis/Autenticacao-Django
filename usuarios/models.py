from django.db import models

#from django.contrib.auth.models import AbstractBaseUser # AbstractBaseUser é muito mais basico, desemcorpado que o AbstractUser
from django.contrib.auth.models import AbstractUser, BaseUserManager

# o User manager tem os metodos para salvar o nosso user no BD, independente se estamos usando o User manager padrao ou outra versao dele

class UsuarioManager(BaseUserManager):
    use_in_migrations = True    # para indicar que isso aqui vai sim virar tabela no banco de dados

    def _create_user(self, email, password, **extra_fields):
        if not email:
            raise ValueError('O email deve ser informado!')
        email = self.normalize_email(email) # para padronizar os emails, sem ç, sem acentos e com letrar minusculas
        user = self.model(email=email, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_user(self, email, password=None, **extra_fields): #extra fields é para passar outros campos que a gente queira, como nome, sobrenome, etc
        # extra_fields.setdefault('is_staff', True) # vamos deixar true so quando o nosso usuario confirmar no email dele que ele é dono desse email
        extra_fields.setdefault('is_superuser', False)
        return self._create_user(email, password, **extra_fields)
    
    def create_superuser(self, email, password, **extra_fields):
        extra_fields.setdefault('is_superuser', True)
        extra_fields.setdefault('is_staff', True)

        if extra_fields.get('is_superuser') != True:
            raise ValueError('O superusuario deve ter is_superuser=True.')
        
        return self.create_user(email, password, **extra_fields)


class CustomUsuario(AbstractUser):
    email = models.EmailField('E-mail', unique=True) # como o mode de entrar é o email, e queremeos que cada email esteja atrelado a uma
    # unica conta, entao tem que colocar unique=True para ser dado como unico
    fone = models.CharField('Telefone', max_length=15)
    is_staff = models.BooleanField('Membro da equipe', default=True)

    username = None
    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['first_name', 'last_name', 'fone']

    def __str__(self):
        return self.email
    
    objects = UsuarioManager()
