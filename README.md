# 📌 Sistema de Gestión de Reclamos – Django

Este proyecto es una aplicación web desarrollada con Django que tiene dos tipos de usuarios , unos son los usuarios staff a los que se les permite crear, visualizar , editar , eliminar y resolver reclamos, estos tienen la facultad de asignar a que usuario existente le corresponde resolver cada reclamo ademas de que los usuarios staff pueden ver todos los reclamos ingresados  , mientras que los usuarios con rol regular pueden ver los reclamos adjudicados a ellos por algun usuario staff y resolverlos. Incluye autenticación, perfiles extendidos, control de permisos, navegación dinámica y filtrado según el tipo de usuario . Todo el funcionamiento sigue el patrón MVT de Django, utilizando un archivo base.html que sirve como plantilla principal para las demás vistas.

## 🧱 Estructura del Proyecto

El proyecto está organizado dentro de un directorio principal que contiene la configuración global (settings.py, urls.py, asgi.py, wsgi.py). La aplicación **reclamos** incluye los modelos, vistas, formularios y URLs relacionadas al manejo de reclamos, mientras que el módulo **usuarios** administra el registro, login, logout y la creación automática del modelo extendido PerfilUsuario mediante una relación OneToOne con el modelo User. También existe una carpeta **templates** donde se encuentra el archivo base.html y las plantillas extendidas, además de una carpeta **static** que contiene los estilos, scripts e imágenes utilizados en la interfaz.

##  Gestión de Usuarios

El sistema utiliza un perfil extendido asociado automáticamente a cada usuario registrado. El modelo PerfilUsuario se declara así:

```python
class PerfilUsuario(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='perfil')

    def __str__(self):
        return self.user.username
```
##  Modelo de reclamo 
```python
class Reclamo(models.Model):
    titulo = models.CharField(max_length=200)
    descripcion = models.TextField()
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    fecha_resolucion = models.DateTimeField(null=True, blank=True)
    resuelto = models.BooleanField(default=False)
    perfil = models.ForeignKey(PerfilUsuario, on_delete=models.CASCADE)

    def __str__(self):
        return self.titulo
```
## Usuarios staff y regulares 
### aqui puedes observar los usuarios con permisos de staff y los que tienen permisos regulares 

```python
#-------usuarios staff------#
#user:maxi pass:pass123456
#user:staff1 pass:pass123456
#user:staff2 pass:pass123456
#-------- usuarios regulares-----#
#user:maria pass:1234
#user:pedro pass:1234
#user:juan pass:1234
# cabe destacar que cualquier usuario nuevo que se registre tendra permisos regulares , cree dos grupos de permisos en el admin de django , con nombres "staff1"y"normales"
```