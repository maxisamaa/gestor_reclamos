# como cree manualmente los perfiles de staff1 y staff2 que tienen permitido 
# agregar,eliminar ,editar y ver los reclamos ( el crud completo) 
# debo adjudicarles un perfil manualmente , los perfiles que se registren en la plataforma
# seran automaticamente perfiles del grupo usuarios normales en terminos de los permisos , por lo que 
# solo podran editar si el reclamo esta o no resuelto , o ver el reclamo . 

from django.contrib.auth.models import User
from reclamos.models import PerfilUsuario

# Para staff1
user1 = User.objects.get(username='staff1')
PerfilUsuario.objects.get_or_create(user=user1)

# Para staff2
user2 = User.objects.get(username='staff2')
PerfilUsuario.objects.get_or_create(user=user2)