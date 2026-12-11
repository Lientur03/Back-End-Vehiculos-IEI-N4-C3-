from django.shortcuts import render, redirect
from django.http import JsonResponse
from django.views.generic import ListView, CreateView, UpdateView, DetailView, DeleteView
from django.urls import reverse_lazy
from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin

from rest_framework import viewsets
from .models import (
    Perfil, Administrador, Supervisor, Cliente, Vehiculos, Estado,
    Gestion, Operacion, Datos, Antecedentes, Excepcionales, Reglas,
    Consultas, Reportes, Indicador, Tendencias, Actividad, Publica, Privada
)

from .serializer import (
    ActividadSerializer,
    AdministradorSerializer,
    AntecedentesSerializer,
    ClienteSerializer,
    ConsultasSerializer,
    DatosSerializer,
    EstadoSerializer,
    ExcepcionalesSerializer,
    GestionSerializer,
    IndicadorSerializer,
    OperacionSerializer,
    PerfilSerializer,
    PrivadaSerializer,
    PublicaSerializer,
    ReglasSerializer,
    ReportesSerializer,
    SupervisorSerializer,
    TendenciasSerializer,
    VehiculosSerializer,
)

# --- API RESTful: 19 ViewSets ---
class ActividadViewSet(viewsets.ModelViewSet):
    queryset = Actividad.objects.all()
    serializer_class = ActividadSerializer


class AdministradorViewSet(viewsets.ModelViewSet):
    queryset = Administrador.objects.all()
    serializer_class = AdministradorSerializer


class AntecedentesViewSet(viewsets.ModelViewSet):
    queryset = Antecedentes.objects.all()
    serializer_class = AntecedentesSerializer


class ClienteViewSet(viewsets.ModelViewSet):
    queryset = Cliente.objects.all()
    serializer_class = ClienteSerializer


class ConsultasViewSet(viewsets.ModelViewSet):
    queryset = Consultas.objects.all()
    serializer_class = ConsultasSerializer


class DatosViewSet(viewsets.ModelViewSet):
    queryset = Datos.objects.all()
    serializer_class = DatosSerializer


class EstadoViewSet(viewsets.ModelViewSet):
    queryset = Estado.objects.all()
    serializer_class = EstadoSerializer


class ExcepcionalesViewSet(viewsets.ModelViewSet):
    queryset = Excepcionales.objects.all()
    serializer_class = ExcepcionalesSerializer


class GestionViewSet(viewsets.ModelViewSet):
    queryset = Gestion.objects.all()
    serializer_class = GestionSerializer


class IndicadorViewSet(viewsets.ModelViewSet):
    queryset = Indicador.objects.all()
    serializer_class = IndicadorSerializer


class OperacionViewSet(viewsets.ModelViewSet):
    queryset = Operacion.objects.all()
    serializer_class = OperacionSerializer


class PerfilViewSet(viewsets.ModelViewSet):
    queryset = Perfil.objects.all()
    serializer_class = PerfilSerializer


class PrivadaViewSet(viewsets.ModelViewSet):
    queryset = Privada.objects.all()
    serializer_class = PrivadaSerializer


class PublicaViewSet(viewsets.ModelViewSet):
    queryset = Publica.objects.all()
    serializer_class = PublicaSerializer


class ReglasViewSet(viewsets.ModelViewSet):
    queryset = Reglas.objects.all()
    serializer_class = ReglasSerializer


class ReportesViewSet(viewsets.ModelViewSet):
    queryset = Reportes.objects.all()
    serializer_class = ReportesSerializer


class SupervisorViewSet(viewsets.ModelViewSet):
    queryset = Supervisor.objects.all()
    serializer_class = SupervisorSerializer


class TendenciasViewSet(viewsets.ModelViewSet):
    queryset = Tendencias.objects.all()
    serializer_class = TendenciasSerializer


class VehiculosViewSet(viewsets.ModelViewSet):
    queryset = Vehiculos.objects.all()
    serializer_class = VehiculosSerializer


from django.contrib.auth.models import Group

from . import models as mod
from . import serializer as ser
from . import forms as fo

# ==========================================
# API RESTful ViewSets, ListView, CreateView, UpdateView, DetailView y DeleteView (Unidad 3)
# ==========================================

# ==========================================
# Clase base para cambio de estado booleano vía POST / fetch
# ==========================================
class BaseCambiarEstadoView(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    fields = []
    raise_exception = True

    def post(self, request, *args, **kwargs):
        self.object = self.get_object()
        for field_name, value in request.POST.items():
            if field_name in ("csrfmiddlewaretoken",):
                continue
            if hasattr(self.object, field_name):
                field = self.object._meta.get_field(field_name)
                if field.get_internal_type() == "BooleanField":
                    setattr(self.object, field_name, str(value).lower() in ("true", "1", "on"))
        self.object.save()
        if request.headers.get("X-Requested-With") == "XMLHttpRequest":
            return JsonResponse({"ok": True})
        return redirect(request.META.get("HTTP_REFERER", "/"))


# === Vista de registro y manejo de sesión === #
def registro(request):
    if request.method == 'POST':
        form = fo.UsuarioRegistroForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "Registro Exitoso. ¡Bienvenido!")
            return redirect('/')
        else:
            messages.error(request, "No ha sido posible Registrarlo. Por favor revise el formulario.")
    else:
        form = fo.UsuarioRegistroForm()
    return render(request, 'registration/registro.html', {'form': form})

# === Vista Pública de Bienvenida === #
def index(request):
    contexto = {}
    if request.user.is_authenticated:
        if 'mensaje_bienvenida' not in request.session:
            request.session['mensaje_bienvenida'] = f"¡Bienvenido, {request.user.username}!"
        contexto['mensaje_bienvenida'] = request.session.get('mensaje_bienvenida')

    return render(request, 'index.html', contexto)

# === Mixin base y Vistas de Grupos === #
class VistaPermisoMixin(LoginRequiredMixin, PermissionRequiredMixin):
    raise_exception = True


class GrupoBaseMixin(VistaPermisoMixin):
    model = Group


class ListadoGrupos(GrupoBaseMixin, ListView):
    permission_required = "auth.view_group"
    template_name = "grupos/lista_grupos.html"
    context_object_name = "grupos"

class DetalleGrupo(GrupoBaseMixin, DetailView):
    permission_required = "auth.view_group"
    template_name = "grupos/detalle_grupo.html"

class CrearGrupo(GrupoBaseMixin, CreateView):
    permission_required = "auth.add_group"
    form_class = fo.FormularioGrupo
    template_name = "grupos/crear_formulario_grupo.html"
    success_url = reverse_lazy("listar_grupos")

class ActualizarGrupo(GrupoBaseMixin, UpdateView):
    permission_required = "auth.change_group"
    form_class = fo.FormularioGrupo
    template_name = "grupos/editar_grupo.html"
    success_url = reverse_lazy("listar_grupos")


class EliminarGrupo(GrupoBaseMixin, DeleteView):
    permission_required = "auth.delete_group"
    template_name = "grupos/eliminar_grupo.html"
    success_url = reverse_lazy("listar_grupos")

# ============
# 1. ACTIVIDAD
# ============
class ActividadListView(VistaPermisoMixin, ListView):
    model = mod.Actividad
    permission_required = "vehiculos.view_actividad"
    template_name = 'vehiculos/Actividad/listar_actividades.html'
    context_object_name = 'actividades'

class ActividadCreateView(VistaPermisoMixin, CreateView):
    form_class = fo.ActividadForm
    model = mod.Actividad
    permission_required = "vehiculos.add_actividad"
    success_url = reverse_lazy('listar_actividades')
    template_name = 'vehiculos/Actividad/crear_actividad.html'

class ActividadUpdateView(VistaPermisoMixin, UpdateView):
    model = mod.Actividad
    form_class = fo.ActividadForm
    permission_required = "vehiculos.change_actividad"
    template_name = 'vehiculos/Actividad/editar_actividad.html'
    success_url = reverse_lazy('listar_actividades')

class ActividadDetailView(VistaPermisoMixin, DetailView):
    model = mod.Actividad
    permission_required = "vehiculos.view_actividad"
    template_name = 'vehiculos/Actividad/detalle_actividad.html'

class CambiarActividadHabilitadoView(BaseCambiarEstadoView):
    model = mod.Actividad
    permission_required = "vehiculos.change_actividad"

class ActividadDeleteView(VistaPermisoMixin, DeleteView):
    model = mod.Actividad
    permission_required = "vehiculos.delete_actividad"
    template_name = 'vehiculos/Actividad/eliminar_actividad.html'
    success_url = reverse_lazy('listar_actividades')

# ================
# 2. ADMINISTRADOR
# ================
class AdministradorListView(VistaPermisoMixin, ListView):
    model = mod.Administrador
    permission_required = "vehiculos.view_administrador"
    template_name = 'vehiculos/Administrador/listar_administradores.html'
    context_object_name = 'administradores'

class AdministradorCreateView(VistaPermisoMixin, CreateView):
    form_class = fo.AdministradorForm
    model = mod.Administrador
    permission_required = "vehiculos.add_administrador"
    success_url = reverse_lazy('listar_administradores')
    template_name = 'vehiculos/Administrador/crear_administrador.html'

class AdministradorUpdateView(VistaPermisoMixin, UpdateView):
    model = mod.Administrador
    form_class = fo.AdministradorForm
    permission_required = "vehiculos.change_administrador"
    template_name = 'vehiculos/Administrador/editar_administrador.html'
    success_url = reverse_lazy('listar_administradores')

class AdministradorDetailView(VistaPermisoMixin, DetailView):
    model = mod.Administrador
    permission_required = "vehiculos.view_administrador"
    template_name = 'vehiculos/Administrador/detalle_administrador.html'

class CambiarAdministradorHabilitadoView(BaseCambiarEstadoView):
    model = mod.Administrador
    permission_required = "vehiculos.change_administrador"

class AdministradorDeleteView(VistaPermisoMixin, DeleteView):
    model = mod.Administrador
    permission_required = "vehiculos.delete_administrador"
    template_name = 'vehiculos/Administrador/eliminar_administrador.html'
    success_url = reverse_lazy('listar_administradores')

# ===============
# 3. ANTECEDENTES
# ===============
class AntecedentesListView(VistaPermisoMixin, ListView):
    model = mod.Antecedentes
    permission_required = "vehiculos.view_antecedentes"
    template_name = 'vehiculos/Antecedentes/listar_antecedentes.html'
    context_object_name = 'antecedentes'

class AntecedentesCreateView(VistaPermisoMixin, CreateView):
    form_class = fo.AntecedentesForm
    model = mod.Antecedentes
    permission_required = "vehiculos.add_antecedentes"
    success_url = reverse_lazy('listar_antecedentes')
    template_name = 'vehiculos/Antecedentes/crear_antecedente.html'

class AntecedentesUpdateView(VistaPermisoMixin, UpdateView):
    model = mod.Antecedentes
    form_class = fo.AntecedentesForm
    permission_required = "vehiculos.change_antecedentes"
    template_name = 'vehiculos/Antecedentes/editar_antecedente.html'
    success_url = reverse_lazy('listar_antecedentes')

class AntecedentesDetailView(VistaPermisoMixin, DetailView):
    model = mod.Antecedentes
    permission_required = "vehiculos.view_antecedentes"
    template_name = 'vehiculos/Antecedentes/detalle_antecedente.html'

class CambiarAntecedentesHabilitadoView(BaseCambiarEstadoView):
    model = mod.Antecedentes
    permission_required = "vehiculos.change_antecedentes"

class AntecedentesDeleteView(VistaPermisoMixin, DeleteView):
    model = mod.Antecedentes
    permission_required = "vehiculos.delete_antecedentes"
    template_name = 'vehiculos/Antecedentes/eliminar_antecedente.html'
    success_url = reverse_lazy('listar_antecedentes')

# ==========
# 4. CLIENTE
# ==========
class ClienteListView(VistaPermisoMixin, ListView):
    model = mod.Cliente
    permission_required = "vehiculos.view_cliente"
    template_name = 'vehiculos/Cliente/listar_clientes.html'
    context_object_name = 'clientes'

class ClienteCreateView(VistaPermisoMixin, CreateView):
    form_class = fo.ClienteForm
    model = mod.Cliente
    permission_required = "vehiculos.add_cliente"
    success_url = reverse_lazy('listar_clientes')
    template_name = 'vehiculos/Cliente/crear_cliente.html'

class ClienteUpdateView(VistaPermisoMixin, UpdateView):
    model = mod.Cliente
    form_class = fo.ClienteForm
    permission_required = "vehiculos.change_cliente"
    template_name = 'vehiculos/Cliente/editar_cliente.html'
    success_url = reverse_lazy('listar_clientes')

class ClienteDetailView(VistaPermisoMixin, DetailView):
    model = mod.Cliente
    permission_required = "vehiculos.view_cliente"
    template_name = 'vehiculos/Cliente/detalle_cliente.html'

class CambiarClienteHabilitadoView(BaseCambiarEstadoView):
    model = mod.Cliente
    permission_required = "vehiculos.change_cliente"

class ClienteDeleteView(VistaPermisoMixin, DeleteView):
    model = mod.Cliente
    permission_required = "vehiculos.delete_cliente"
    template_name = 'vehiculos/Cliente/eliminar_cliente.html'
    success_url = reverse_lazy('listar_clientes')

# ============
# 5. CONSULTAS
# ============
class ConsultasListView(VistaPermisoMixin, ListView):
    model = mod.Consultas
    permission_required = "vehiculos.view_consultas"
    template_name = 'vehiculos/Consultas/listar_consultas.html'
    context_object_name = 'consultas'

class ConsultasCreateView(VistaPermisoMixin, CreateView):
    form_class = fo.ConsultasForm
    model = mod.Consultas
    permission_required = "vehiculos.add_consultas"
    success_url = reverse_lazy('listar_consultas')
    template_name = 'vehiculos/Consultas/crear_consulta.html'

class ConsultasUpdateView(VistaPermisoMixin, UpdateView):
    model = mod.Consultas
    form_class = fo.ConsultasForm
    permission_required = "vehiculos.change_consultas"
    template_name = 'vehiculos/Consultas/editar_consulta.html'
    success_url = reverse_lazy('listar_consultas')

class ConsultasDetailView(VistaPermisoMixin, DetailView):
    model = mod.Consultas
    permission_required = "vehiculos.view_consultas"
    template_name = 'vehiculos/Consultas/detalle_consulta.html'

class CambiarConsultasHabilitadoView(BaseCambiarEstadoView):
    model = mod.Consultas
    permission_required = "vehiculos.change_consultas"

class ConsultasDeleteView(VistaPermisoMixin, DeleteView):
    model = mod.Consultas
    permission_required = "vehiculos.delete_consultas"
    template_name = 'vehiculos/Consultas/eliminar_consulta.html'
    success_url = reverse_lazy('listar_consultas')

# ========
# 6. DATOS
# ========
class DatosListView(VistaPermisoMixin, ListView):
    model = mod.Datos
    permission_required = "vehiculos.view_datos"
    template_name = 'vehiculos/Datos/listar_datos.html'
    context_object_name = 'datos'

class DatosCreateView(VistaPermisoMixin, CreateView):
    form_class = fo.DatosForm
    model = mod.Datos
    permission_required = "vehiculos.add_datos"
    success_url = reverse_lazy('listar_datos')
    template_name = 'vehiculos/Datos/crear_dato.html'

class DatosUpdateView(VistaPermisoMixin, UpdateView):
    model = mod.Datos
    form_class = fo.DatosForm
    permission_required = "vehiculos.change_datos"
    template_name = 'vehiculos/Datos/editar_dato.html'
    success_url = reverse_lazy('listar_datos')

class DatosDetailView(VistaPermisoMixin, DetailView):
    model = mod.Datos
    permission_required = "vehiculos.view_datos"
    template_name = 'vehiculos/Datos/detalle_dato.html'

class CambiarDatosHabilitadoView(BaseCambiarEstadoView):
    model = mod.Datos
    permission_required = "vehiculos.change_datos"

class DatosDeleteView(VistaPermisoMixin, DeleteView):
    model = mod.Datos
    permission_required = "vehiculos.delete_datos"
    template_name = 'vehiculos/Datos/eliminar_dato.html'
    success_url = reverse_lazy('listar_datos')

# =========
# 7. ESTADO
# =========
class EstadoListView(VistaPermisoMixin, ListView):
    model = mod.Estado
    permission_required = "vehiculos.view_estado"
    template_name = 'vehiculos/Estado/listar_estados.html'
    context_object_name = 'estados'

class EstadoCreateView(VistaPermisoMixin, CreateView):
    form_class = fo.EstadoForm
    model = mod.Estado
    permission_required = "vehiculos.add_estado"
    success_url = reverse_lazy('listar_estados')
    template_name = 'vehiculos/Estado/crear_estado.html'

class EstadoUpdateView(VistaPermisoMixin, UpdateView):
    model = mod.Estado
    form_class = fo.EstadoForm
    permission_required = "vehiculos.change_estado"
    template_name = 'vehiculos/Estado/editar_estado.html'
    success_url = reverse_lazy('listar_estados')

class EstadoDetailView(VistaPermisoMixin, DetailView):
    model = mod.Estado
    permission_required = "vehiculos.view_estado"
    template_name = 'vehiculos/Estado/detalle_estado.html'

class CambiarEstadoHabilitadoView(BaseCambiarEstadoView):
    model = mod.Estado
    permission_required = "vehiculos.change_estado"

class EstadoDeleteView(VistaPermisoMixin, DeleteView):
    model = mod.Estado
    permission_required = "vehiculos.delete_estado"
    template_name = 'vehiculos/Estado/eliminar_estado.html'
    success_url = reverse_lazy('listar_estados')

# ================
# 8. EXCEPCIONALES
# ================
class ExcepcionalesListView(VistaPermisoMixin, ListView):
    model = mod.Excepcionales
    permission_required = "vehiculos.view_excepcionales"
    template_name = 'vehiculos/Excepcionales/listar_excepcionales.html'
    context_object_name = 'excepcionales'

class ExcepcionalesCreateView(VistaPermisoMixin, CreateView):
    form_class = fo.ExcepcionalesForm
    model = mod.Excepcionales
    permission_required = "vehiculos.add_excepcionales"
    success_url = reverse_lazy('listar_excepcionales')
    template_name = 'vehiculos/Excepcionales/crear_excepcional.html'

class ExcepcionalesUpdateView(VistaPermisoMixin, UpdateView):
    model = mod.Excepcionales
    form_class = fo.ExcepcionalesForm
    permission_required = "vehiculos.change_excepcionales"
    template_name = 'vehiculos/Excepcionales/editar_excepcional.html'
    success_url = reverse_lazy('listar_excepcionales')

class ExcepcionalesDetailView(VistaPermisoMixin, DetailView):
    model = mod.Excepcionales
    permission_required = "vehiculos.view_excepcionales"
    template_name = 'vehiculos/Excepcionales/detalle_excepcional.html'

class CambiarExcepcionalesHabilitadoView(BaseCambiarEstadoView):
    model = mod.Excepcionales
    permission_required = "vehiculos.change_excepcionales"

class ExcepcionalesDeleteView(VistaPermisoMixin, DeleteView):
    model = mod.Excepcionales
    permission_required = "vehiculos.delete_excepcionales"
    template_name = 'vehiculos/Excepcionales/eliminar_excepcional.html'
    success_url = reverse_lazy('listar_excepcionales')

# ==========
# 9. GESTION
# ==========
class GestionListView(VistaPermisoMixin, ListView):
    model = mod.Gestion
    permission_required = "vehiculos.view_gestion"
    template_name = 'vehiculos/Gestion/listar_gestiones.html'
    context_object_name = 'gestiones'

class GestionCreateView(VistaPermisoMixin, CreateView):
    form_class = fo.GestionForm
    model = mod.Gestion
    permission_required = "vehiculos.add_gestion"
    success_url = reverse_lazy('listar_gestiones')
    template_name = 'vehiculos/Gestion/crear_gestion.html'

class GestionUpdateView(VistaPermisoMixin, UpdateView):
    model = mod.Gestion
    form_class = fo.GestionForm
    permission_required = "vehiculos.change_gestion"
    template_name = 'vehiculos/Gestion/editar_gestion.html'
    success_url = reverse_lazy('listar_gestiones')

class GestionDetailView(VistaPermisoMixin, DetailView):
    model = mod.Gestion
    permission_required = "vehiculos.view_gestion"
    template_name = 'vehiculos/Gestion/detalle_gestion.html'

class CambiarGestionHabilitadoView(BaseCambiarEstadoView):
    model = mod.Gestion
    permission_required = "vehiculos.change_gestion"

class GestionDeleteView(VistaPermisoMixin, DeleteView):
    model = mod.Gestion
    permission_required = "vehiculos.delete_gestion"
    template_name = 'vehiculos/Gestion/eliminar_gestion.html'
    success_url = reverse_lazy('listar_gestiones')

# =============
# 10. INDICADOR
# =============
class IndicadorListView(VistaPermisoMixin, ListView):
    model = mod.Indicador
    permission_required = "vehiculos.view_indicador"
    template_name = 'vehiculos/Indicador/listar_indicadores.html'
    context_object_name = 'indicadores'

class IndicadorCreateView(VistaPermisoMixin, CreateView):
    form_class = fo.IndicadorForm
    model = mod.Indicador
    permission_required = "vehiculos.add_indicador"
    success_url = reverse_lazy('listar_indicadores')
    template_name = 'vehiculos/Indicador/crear_indicador.html'

class IndicadorUpdateView(VistaPermisoMixin, UpdateView):
    model = mod.Indicador
    form_class = fo.IndicadorForm
    permission_required = "vehiculos.change_indicador"
    template_name = 'vehiculos/Indicador/editar_indicador.html'
    success_url = reverse_lazy('listar_indicadores')

class IndicadorDetailView(VistaPermisoMixin, DetailView):
    model = mod.Indicador
    permission_required = "vehiculos.view_indicador"
    template_name = 'vehiculos/Indicador/detalle_indicador.html'

class CambiarIndicadorHabilitadoView(BaseCambiarEstadoView):
    model = mod.Indicador
    permission_required = "vehiculos.change_indicador"

class IndicadorDeleteView(VistaPermisoMixin, DeleteView):
    model = mod.Indicador
    permission_required = "vehiculos.delete_indicador"
    template_name = 'vehiculos/Indicador/eliminar_indicador.html'
    success_url = reverse_lazy('listar_indicadores')

# =============
# 11. OPERACION
# =============
class OperacionListView(VistaPermisoMixin, ListView):
    model = mod.Operacion
    permission_required = "vehiculos.view_operacion"
    template_name = 'vehiculos/Operacion/listar_operaciones.html'
    context_object_name = 'operaciones'

class OperacionCreateView(VistaPermisoMixin, CreateView):
    form_class = fo.OperacionForm
    model = mod.Operacion
    permission_required = "vehiculos.add_operacion"
    success_url = reverse_lazy('listar_operaciones')
    template_name = 'vehiculos/Operacion/crear_operacion.html'

class OperacionUpdateView(VistaPermisoMixin, UpdateView):
    model = mod.Operacion
    form_class = fo.OperacionForm
    permission_required = "vehiculos.change_operacion"
    template_name = 'vehiculos/Operacion/editar_operacion.html'
    success_url = reverse_lazy('listar_operaciones')

class OperacionDetailView(VistaPermisoMixin, DetailView):
    model = mod.Operacion
    permission_required = "vehiculos.view_operacion"
    template_name = 'vehiculos/Operacion/detalle_operacion.html'

class CambiarOperacionHabilitadoView(BaseCambiarEstadoView):
    model = mod.Operacion
    permission_required = "vehiculos.change_operacion"

class OperacionDeleteView(VistaPermisoMixin, DeleteView):
    model = mod.Operacion
    permission_required = "vehiculos.delete_operacion"
    template_name = 'vehiculos/Operacion/eliminar_operacion.html'
    success_url = reverse_lazy('listar_operaciones')

# ==========
# 12. PERFIL
# ==========
class PerfilListView(VistaPermisoMixin, ListView):
    model = mod.Perfil
    permission_required = "vehiculos.view_perfil"
    template_name = 'vehiculos/Perfil/listar_perfiles.html'
    context_object_name = 'perfiles'

class PerfilCreateView(VistaPermisoMixin, CreateView):
    form_class = fo.PerfilForm
    model = mod.Perfil
    permission_required = "vehiculos.add_perfil"
    success_url = reverse_lazy('listar_perfiles')
    template_name = 'vehiculos/Perfil/crear_perfil.html'

class PerfilUpdateView(VistaPermisoMixin, UpdateView):
    model = mod.Perfil
    form_class = fo.PerfilForm
    permission_required = "vehiculos.change_perfil"
    template_name = 'vehiculos/Perfil/editar_perfil.html'
    success_url = reverse_lazy('listar_perfiles')

class PerfilDetailView(VistaPermisoMixin, DetailView):
    model = mod.Perfil
    permission_required = "vehiculos.view_perfil"
    template_name = 'vehiculos/Perfil/detalle_perfil.html'

class CambiarPerfilHabilitadoView(BaseCambiarEstadoView):
    model = mod.Perfil
    permission_required = "vehiculos.change_perfil"

class PerfilDeleteView(VistaPermisoMixin, DeleteView):
    model = mod.Perfil
    permission_required = "vehiculos.delete_perfil"
    template_name = 'vehiculos/Perfil/eliminar_perfil.html'
    success_url = reverse_lazy('listar_perfiles')

# ===========
# 13. PRIVADA
# ===========
class PrivadaListView(VistaPermisoMixin, ListView):
    model = mod.Privada
    permission_required = "vehiculos.view_privada"
    template_name = 'vehiculos/Privada/listar_privadas.html'
    context_object_name = 'privadas'

class PrivadaCreateView(VistaPermisoMixin, CreateView):
    form_class = fo.PrivadaForm
    model = mod.Privada
    permission_required = "vehiculos.add_privada"
    success_url = reverse_lazy('listar_privadas')
    template_name = 'vehiculos/Privada/crear_privada.html'

class PrivadaUpdateView(VistaPermisoMixin, UpdateView):
    model = mod.Privada
    form_class = fo.PrivadaForm
    permission_required = "vehiculos.change_privada"
    template_name = 'vehiculos/Privada/editar_privada.html'
    success_url = reverse_lazy('listar_privadas')

class PrivadaDetailView(VistaPermisoMixin, DetailView):
    model = mod.Privada
    permission_required = "vehiculos.view_privada"
    template_name = 'vehiculos/Privada/detalle_privada.html'

class CambiarPrivadaHabilitadoView(BaseCambiarEstadoView):
    model = mod.Privada
    permission_required = "vehiculos.change_privada"

class PrivadaDeleteView(VistaPermisoMixin, DeleteView):
    model = mod.Privada
    permission_required = "vehiculos.delete_privada"
    template_name = 'vehiculos/Privada/eliminar_privada.html'
    success_url = reverse_lazy('listar_privadas')

# ===========
# 14. PUBLICA
# ===========
class PublicaListView(VistaPermisoMixin, ListView):
    model = mod.Publica
    permission_required = "vehiculos.view_publica"
    template_name = 'vehiculos/Publica/listar_publicas.html'
    context_object_name = 'publicas'

class PublicaCreateView(VistaPermisoMixin, CreateView):
    form_class = fo.PublicaForm
    model = mod.Publica
    permission_required = "vehiculos.add_publica"
    success_url = reverse_lazy('listar_publicas')
    template_name = 'vehiculos/Publica/crear_publica.html'

class PublicaUpdateView(VistaPermisoMixin, UpdateView):
    model = mod.Publica
    form_class = fo.PublicaForm
    permission_required = "vehiculos.change_publica"
    template_name = 'vehiculos/Publica/editar_publica.html'
    success_url = reverse_lazy('listar_publicas')

class PublicaDetailView(VistaPermisoMixin, DetailView):
    model = mod.Publica
    permission_required = "vehiculos.view_publica"
    template_name = 'vehiculos/Publica/detalle_publica.html'

class CambiarPublicaHabilitadoView(BaseCambiarEstadoView):
    model = mod.Publica
    permission_required = "vehiculos.change_publica"

class PublicaDeleteView(VistaPermisoMixin, DeleteView):
    model = mod.Publica
    permission_required = "vehiculos.delete_publica"
    template_name = 'vehiculos/Publica/eliminar_publica.html'
    success_url = reverse_lazy('listar_publicas')

# ==========
# 15. REGLAS
# ==========
class ReglasListView(VistaPermisoMixin, ListView):
    model = mod.Reglas
    permission_required = "vehiculos.view_reglas"
    template_name = 'vehiculos/Reglas/listar_reglas.html'
    context_object_name = 'reglas'

class ReglasCreateView(VistaPermisoMixin, CreateView):
    form_class = fo.ReglasForm
    model = mod.Reglas
    permission_required = "vehiculos.add_reglas"
    success_url = reverse_lazy('listar_reglas')
    template_name = 'vehiculos/Reglas/crear_reglas.html'

class ReglasUpdateView(VistaPermisoMixin, UpdateView):
    model = mod.Reglas
    form_class = fo.ReglasForm
    permission_required = "vehiculos.change_reglas"
    template_name = 'vehiculos/Reglas/editar_reglas.html'
    success_url = reverse_lazy('listar_reglas')

class ReglasDetailView(VistaPermisoMixin, DetailView):
    model = mod.Reglas
    permission_required = "vehiculos.view_reglas"
    template_name = 'vehiculos/Reglas/detalle_reglas.html'

class CambiarReglasHabilitadoView(BaseCambiarEstadoView):
    model = mod.Reglas
    permission_required = "vehiculos.change_reglas"

class ReglasDeleteView(VistaPermisoMixin, DeleteView):
    model = mod.Reglas
    permission_required = "vehiculos.delete_reglas"
    template_name = 'vehiculos/Reglas/eliminar_regla.html'
    success_url = reverse_lazy('listar_reglas')

# ============
# 16. REPORTES
# ============
class ReportesListView(VistaPermisoMixin, ListView):
    model = mod.Reportes
    permission_required = "vehiculos.view_reportes"
    template_name = 'vehiculos/Reportes/listar_reportes.html'
    context_object_name = 'reportes'

class ReportesCreateView(VistaPermisoMixin, CreateView):
    form_class = fo.ReportesForm
    model = mod.Reportes
    permission_required = "vehiculos.add_reportes"
    success_url = reverse_lazy('listar_reportes')
    template_name = 'vehiculos/Reportes/crear_reporte.html'

class ReportesUpdateView(VistaPermisoMixin, UpdateView):
    model = mod.Reportes
    form_class = fo.ReportesForm
    permission_required = "vehiculos.change_reportes"
    template_name = 'vehiculos/Reportes/editar_reporte.html'
    success_url = reverse_lazy('listar_reportes')

class ReportesDetailView(VistaPermisoMixin, DetailView):
    model = mod.Reportes
    permission_required = "vehiculos.view_reportes"
    template_name = 'vehiculos/Reportes/detalle_reporte.html'

class CambiarReportesHabilitadoView(BaseCambiarEstadoView):
    model = mod.Reportes
    permission_required = "vehiculos.change_reportes"

class ReportesDeleteView(VistaPermisoMixin, DeleteView):
    model = mod.Reportes
    permission_required = "vehiculos.delete_reportes"
    template_name = 'vehiculos/Reportes/eliminar_reporte.html'
    success_url = reverse_lazy('listar_reportes')

# ==============
# 17. SUPERVISOR
# ==============
class SupervisorListView(VistaPermisoMixin, ListView):
    model = mod.Supervisor
    permission_required = "vehiculos.view_supervisor"
    template_name = 'vehiculos/Supervisor/listar_supervisores.html'
    context_object_name = 'supervisores'

class SupervisorCreateView(VistaPermisoMixin, CreateView):
    form_class = fo.SupervisorForm
    model = mod.Supervisor
    permission_required = "vehiculos.add_supervisor"
    success_url = reverse_lazy('listar_supervisores')
    template_name = 'vehiculos/Supervisor/crear_supervisor.html'

class SupervisorUpdateView(VistaPermisoMixin, UpdateView):
    model = mod.Supervisor
    form_class = fo.SupervisorForm
    permission_required = "vehiculos.change_supervisor"
    template_name = 'vehiculos/Supervisor/editar_supervisor.html'
    success_url = reverse_lazy('listar_supervisores')

class SupervisorDetailView(VistaPermisoMixin, DetailView):
    model = mod.Supervisor
    permission_required = "vehiculos.view_supervisor"
    template_name = 'vehiculos/Supervisor/detalle_supervisor.html'

class CambiarSupervisorHabilitadoView(BaseCambiarEstadoView):
    model = mod.Supervisor
    permission_required = "vehiculos.change_supervisor"

class SupervisorDeleteView(VistaPermisoMixin, DeleteView):
    model = mod.Supervisor
    permission_required = "vehiculos.delete_supervisor"
    template_name = 'vehiculos/Supervisor/eliminar_supervisor.html'
    success_url = reverse_lazy('listar_supervisores')

# ==============
# 18. TENDENCIAS
# ==============
class TendenciasListView(VistaPermisoMixin, ListView):
    model = mod.Tendencias
    permission_required = "vehiculos.view_tendencias"
    template_name = 'vehiculos/Tendencias/listar_tendencias.html'
    context_object_name = 'tendencias'

class TendenciasCreateView(VistaPermisoMixin, CreateView):
    form_class = fo.TendenciasForm
    model = mod.Tendencias
    permission_required = "vehiculos.add_tendencias"
    success_url = reverse_lazy('listar_tendencias')
    template_name = 'vehiculos/Tendencias/crear_tendencia.html'

class TendenciasUpdateView(VistaPermisoMixin, UpdateView):
    model = mod.Tendencias
    form_class = fo.TendenciasForm
    permission_required = "vehiculos.change_tendencias"
    template_name = 'vehiculos/Tendencias/editar_tendencia.html'
    success_url = reverse_lazy('listar_tendencias')

class TendenciasDetailView(VistaPermisoMixin, DetailView):
    model = mod.Tendencias
    permission_required = "vehiculos.view_tendencias"
    template_name = 'vehiculos/Tendencias/detalle_tendencia.html'

class CambiarTendenciasHabilitadoView(BaseCambiarEstadoView):
    model = mod.Tendencias
    permission_required = "vehiculos.change_tendencias"

class TendenciasDeleteView(VistaPermisoMixin, DeleteView):
    model = mod.Tendencias
    permission_required = "vehiculos.delete_tendencias"
    template_name = 'vehiculos/Tendencias/eliminar_tendencia.html'
    success_url = reverse_lazy('listar_tendencias')

# =============
# 19. VEHICULOS
# =============
class VehiculosListView(VistaPermisoMixin, ListView):
    model = mod.Vehiculos
    permission_required = "vehiculos.view_vehiculos"
    template_name = 'vehiculos/Vehiculos/listar_vehiculos.html'
    context_object_name = 'vehiculos'

class VehiculosCreateView(VistaPermisoMixin, CreateView):
    form_class = fo.VehiculosForm
    model = mod.Vehiculos
    permission_required = "vehiculos.add_vehiculos"
    success_url = reverse_lazy('listar_vehiculos')
    template_name = 'vehiculos/Vehiculos/crear_vehiculo.html'

class VehiculosUpdateView(VistaPermisoMixin, UpdateView):
    model = mod.Vehiculos
    form_class = fo.VehiculosForm
    permission_required = "vehiculos.change_vehiculos"
    template_name = 'vehiculos/Vehiculos/editar_vehiculo.html'
    success_url = reverse_lazy('listar_vehiculos')

class VehiculosDetailView(VistaPermisoMixin, DetailView):
    model = mod.Vehiculos
    permission_required = "vehiculos.view_vehiculos"
    template_name = 'vehiculos/Vehiculos/detalle_vehiculo.html'

class CambiarVehiculosHabilitadoView(BaseCambiarEstadoView):
    model = mod.Vehiculos
    permission_required = "vehiculos.change_vehiculos"

class VehiculosDeleteView(VistaPermisoMixin, DeleteView):
    model = mod.Vehiculos
    permission_required = "vehiculos.delete_vehiculos"
    template_name = 'vehiculos/Vehiculos/eliminar_vehiculo.html'
    success_url = reverse_lazy('listar_vehiculos')