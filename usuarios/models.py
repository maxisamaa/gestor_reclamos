from django.db import models
from django.contrib.auth.models import User

# Modelo de perfil extendido para el usuario
class PerfilUsuario(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='perfil')
    def __str__(self):
        return self.user.username 

