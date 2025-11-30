from django.db import models
from django.contrib.auth.models import User
from usuarios.models import PerfilUsuario


class Reclamo(models.Model):
    perfil = models.ForeignKey(PerfilUsuario, on_delete=models.CASCADE, related_name='reclamos')
    titulo = models.CharField(max_length=200)
    descripcion = models.TextField()
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    resuelto = models.BooleanField(default=False)
    fecha_resolucion = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return f"Reclamo: {self.titulo} ({self.perfil.user.username})"