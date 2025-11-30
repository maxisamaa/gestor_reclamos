# views_reclamos.py
from django.shortcuts import render, redirect, get_object_or_404
from django.views import View
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.urls import reverse_lazy
from .models import Reclamo
from .forms import ReclamoForm
from django.utils import timezone

# Vistas para administradores
class CrearReclamoView(LoginRequiredMixin, PermissionRequiredMixin, View):
    login_url = reverse_lazy('login')
    permission_required = 'reclamos.add_reclamo'

    def get(self, request):
        form = ReclamoForm()
        return render(request, 'crear.html', {'form': form})

    def post(self, request):
        form = ReclamoForm(request.POST)
        if form.is_valid():
            reclamo = form.save()  # ya toma el perfil seleccionado en el formulario
            return redirect('lista_reclamos')
        return render(request, 'crear.html', {'form': form})



class EditarReclamoView(LoginRequiredMixin, PermissionRequiredMixin, View):
    login_url = reverse_lazy('login')
    permission_required = 'reclamos.change_reclamo'

    def get(self, request, pk):
        if request.user.is_staff:
            reclamo = get_object_or_404(Reclamo, pk=pk)
        else:
            reclamo = get_object_or_404(Reclamo, pk=pk, perfil=request.user.perfil)
        form = ReclamoForm(instance=reclamo)
        return render(request, 'editar.html', {'form': form})

    def post(self, request, pk):
        if request.user.is_staff:
            reclamo = get_object_or_404(Reclamo, pk=pk)
        else:
            reclamo = get_object_or_404(Reclamo, pk=pk, perfil=request.user.perfil)
        form = ReclamoForm(request.POST, instance=reclamo)
        if form.is_valid():
            form.save()
            return redirect('lista_reclamos')
        return render(request, 'editar.html', {'form': form})


class EliminarReclamoView(LoginRequiredMixin, PermissionRequiredMixin, View):
    login_url = reverse_lazy('login')
    permission_required = 'reclamos.delete_reclamo'

    def post(self, request, pk):
        # los staff pueden eliminar cualquier reclamo
        if request.user.is_staff:
            reclamo = get_object_or_404(Reclamo, pk=pk)
        else:
            reclamo = get_object_or_404(Reclamo, pk=pk, perfil=request.user.perfil)
        reclamo.delete()
        return redirect('lista_reclamos')


# Vistas para usuarios normales
class ListaReclamosView(LoginRequiredMixin, View):
    login_url = reverse_lazy('login')

    def get(self, request):
        if request.user.is_staff:
            reclamos = Reclamo.objects.filter(resuelto=False)  # todos los reclamos pendientes
        else:
            reclamos = Reclamo.objects.filter(perfil=request.user.perfil, resuelto=False)  # solo los del usuario
        return render(request, 'lista.html', {'reclamos': reclamos})



class DetalleReclamoView(LoginRequiredMixin, View):
    login_url = reverse_lazy('login')

    def get(self, request, pk):
        if request.user.is_staff:
            reclamo = get_object_or_404(Reclamo, pk=pk)  # staff ve cualquier reclamo
        else:
            reclamo = get_object_or_404(Reclamo, pk=pk, perfil=request.user.perfil)  # usuario normal solo el suyo
        return render(request, 'detalle.html', {'reclamo': reclamo})


class ResolverReclamoView(LoginRequiredMixin, PermissionRequiredMixin, View):
    login_url = reverse_lazy('login')
    permission_required = 'reclamos.change_reclamo'

    def post(self, request, pk):
        if request.user.is_staff:
            reclamo = get_object_or_404(Reclamo, pk=pk)
        else:
            reclamo = get_object_or_404(Reclamo, pk=pk, perfil=request.user.perfil)
        reclamo.resuelto = True
        reclamo.fecha_resolucion = timezone.now() 
        reclamo.save()
        return redirect('lista_reclamos')



class ListaReclamosResueltosView(LoginRequiredMixin, View):
    login_url = reverse_lazy('login')

    def get(self, request):
        # Si el usuario es staff (superusuario o pertenece a grupo de administradores)
        if request.user.is_staff:
            reclamos = Reclamo.objects.filter(resuelto=True)
            
        else:
            reclamos = Reclamo.objects.filter(perfil=request.user.perfil, resuelto=True)
        return render(request, 'lista_resueltos.html', {'reclamos': reclamos})
    

class MisReclamosView(LoginRequiredMixin, View):
    def get(self, request):
        reclamos = Reclamo.objects.filter(perfil=request.user.perfil)
        return render(request, 'lista.html', {'reclamos': reclamos})
