# core/views.py
from django.shortcuts import render, redirect
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from .models import (
    departamento, cargo, empleado, contrato, 
    liquidacion, cuenta_bancaria
)
from .forms import (
    UserEditForm, EmpleadoEditForm, 
    EmpleadoUserCreationForm, EmpleadoCreationForm,
    ContratoForm, LiquidacionForm,
    CuentaBancariaForm
)
from django.contrib import messages
from django.http import HttpResponse
import openpyxl
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.db import transaction

# -----------------------------------------------------------------
# VISTAS CRUD (¡MODIFICADAS!)
# -----------------------------------------------------------------
def prueba(request):
    departamentos = departamento.objects.all()
    return render(request, 'core/templates/direccion/prueba.html', {'departamentos': departamentos})

# -----------------------------------------------------------------
# CRUD DE CARGOS (¡MODIFICADO!)
# -----------------------------------------------------------------
class CargoListView(LoginRequiredMixin, ListView):
    model = cargo
    template_name = 'core/cargo_list.html'
    context_object_name = 'cargos'
    # paginate_by = 10 # <-- Se elimina el paginado estático

    # --- ¡NUEVO! Define las opciones del paginador ---
    PAGINATOR_OPTIONS = [5, 10, 15, 30]

    # --- ¡NUEVO! Esta función hace el paginado dinámico ---
    def get_paginate_by(self, queryset):
        # El usuario elige el tamaño, (ej. ?page_size=5)
        # Por defecto, usamos 10 (el segundo ítem de la lista)
        page_size = self.request.GET.get('page_size', self.PAGINATOR_OPTIONS[1])
        if page_size not in map(str, self.PAGINATOR_OPTIONS):
            page_size = self.PAGINATOR_OPTIONS[1]
        return int(page_size)

    def get_queryset(self):
        queryset = super().get_queryset().order_by('id') 
        query = self.request.GET.get('q')
        if query: queryset = queryset.filter(Q(nombre__icontains=query) | Q(description__icontains=query))
        return queryset

    # --- ¡MODIFICADO! Enviamos las opciones al template ---
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['query'] = self.request.GET.get('q', '')
        
        # Enviamos el 'page_size' actual y las opciones
        current_page_size = str(self.get_paginate_by(self.object_list))
        context['current_page_size'] = current_page_size
        context['paginator_options'] = self.PAGINATOR_OPTIONS
        return context

# (El resto de vistas de Cargo... quedan igual)
class CargoCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    model = cargo
    template_name = 'core/cargo_form.html'
    fields = ['nombre', 'description']
    success_url = reverse_lazy('cargo_list')
    permission_required = 'core.add_cargo'
    def handle_no_permission(self):
        messages.error(self.request, 'No tienes permiso para añadir nuevos cargos.')
        return redirect('cargo_list')
class CargoUpdateView(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    model = cargo
    template_name = 'core/cargo_form.html'
    fields = ['nombre', 'description']
    success_url = reverse_lazy('cargo_list')
    permission_required = 'core.change_cargo'
    def handle_no_permission(self):
        messages.error(self.request, 'No tienes permiso para editar este cargo.')
        return redirect('cargo_list')
class CargoDeleteView(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    model = cargo
    template_name = 'core/cargo_confirm_delete.html'
    success_url = reverse_lazy('cargo_list')
    permission_required = 'core.delete_cargo'
    def handle_no_permission(self):
        messages.error(self.request, 'No tienes permiso para eliminar este cargo.')
        return redirect('cargo_list')

# -----------------------------------------------------------------
# CRUD DE DEPARTAMENTOS (¡MODIFICADO!)
# -----------------------------------------------------------------
class DepartamentoListView(LoginRequiredMixin, ListView):
    model = departamento
    template_name = 'core/departamento_list.html'
    context_object_name = 'departamentos'
    # paginate_by = 10 # <-- Se elimina el paginado estático

    # --- ¡NUEVO! Define las opciones del paginador ---
    PAGINATOR_OPTIONS = [5, 10, 15, 30]

    # --- ¡NUEVO! Esta función hace el paginado dinámico ---
    def get_paginate_by(self, queryset):
        page_size = self.request.GET.get('page_size', self.PAGINATOR_OPTIONS[1])
        if page_size not in map(str, self.PAGINATOR_OPTIONS):
            page_size = self.PAGINATOR_OPTIONS[1]
        return int(page_size)

    def get_queryset(self):
        queryset = super().get_queryset().order_by('id') 
        query = self.request.GET.get('q')
        if query: queryset = queryset.filter(Q(nombre__icontains=query) | Q(description__icontains=query))
        return queryset

    # --- ¡MODIFICADO! Enviamos las opciones al template ---
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['query'] = self.request.GET.get('q', '')
        
        current_page_size = str(self.get_paginate_by(self.object_list))
        context['current_page_size'] = current_page_size
        context['paginator_options'] = self.PAGINATOR_OPTIONS
        return context

# (El resto de vistas de Departamento... quedan igual)
class DepartamentoCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    model = departamento
    template_name = 'core/departamento_form.html'
    fields = ['nombre', 'description']
    success_url = reverse_lazy('departamento_list')
    permission_required = 'core.add_departamento'
    def handle_no_permission(self):
        messages.error(self.request, 'No tienes permiso para añadir nuevos departamentos.')
        return redirect('departamento_list')
class DepartamentoUpdateView(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    model = departamento
    template_name = 'core/departamento_form.html'
    fields = ['nombre', 'description']
    success_url = reverse_lazy('departamento_list')
    permission_required = 'core.change_departamento'
    def handle_no_permission(self):
        messages.error(self.request, 'No tienes permiso para editar este departamento.')
        return redirect('departamento_list')
class DepartamentoDeleteView(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    model = departamento
    template_name = 'core/departamento_confirm_delete.html'
    success_url = reverse_lazy('departamento_list')
    permission_required = 'core.delete_departamento'
    def handle_no_permission(self):
        messages.error(self.request, 'No tienes permiso para eliminar este departamento.')
        return redirect('departamento_list')

# -----------------------------------------------------------------
# CRUD DE EMPLEADOS (¡MODIFICADO!)
# -----------------------------------------------------------------
class EmpleadoListView(LoginRequiredMixin, ListView):
    model = empleado
    template_name = 'core/empleado_list.html'
    context_object_name = 'empleados'
    # paginate_by = 10 # <-- Se elimina el paginado estático
    PAGINATOR_OPTIONS = [5, 10, 15, 30]

    def get_paginate_by(self, queryset):
        page_size = self.request.GET.get('page_size', self.PAGINATOR_OPTIONS[1])
        if page_size not in map(str, self.PAGINATOR_OPTIONS):
            page_size = self.PAGINATOR_OPTIONS[1]
        return int(page_size)
    
    def get_queryset(self):
        queryset = super().get_queryset().select_related('user').order_by('user__first_name') 
        query = self.request.GET.get('q')
        if query:
            queryset = queryset.filter(Q(user__first_name__icontains=query) | Q(user__last_name__icontains=query) | Q(run__icontains=query) | Q(user__email__icontains=query))
        return queryset
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['query'] = self.request.GET.get('q', '')
        current_page_size = str(self.get_paginate_by(self.object_list))
        context['current_page_size'] = current_page_size
        context['paginator_options'] = self.PAGINATOR_OPTIONS
        return context
# (El resto de vistas de Empleado... quedan igual)
class EmpleadoCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    model = empleado
    template_name = 'core/empleado_form.html'
    form_class = EmpleadoCreationForm
    second_form_class = EmpleadoUserCreationForm
    success_url = reverse_lazy('empleado_list')
    permission_required = 'core.add_empleado'
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        if 'form' not in context: context['form'] = self.form_class(self.request.GET)
        if 'form2' not in context: context['form2'] = self.second_form_class(self.request.GET)
        return context
    def post(self, request, *args, **kwargs):
        form = self.form_class(request.POST)
        form2 = self.second_form_class(request.POST)
        try:
            with transaction.atomic():
                if form.is_valid() and form2.is_valid():
                    user = form2.save(commit=False)
                    user.set_password(form2.cleaned_data['password'])
                    user.save()
                    new_empleado = form.save(commit=False)
                    new_empleado.user = user
                    new_empleado.save()
                    messages.success(request, 'Empleado creado exitosamente.')
                    return redirect(self.success_url)
                else:
                    context = self.get_context_data(form=form, form2=form2)
                    messages.error(request, 'Error al crear el empleado. Revisa los campos.')
                    return self.render_to_response(context)
        except Exception as e:
            context = self.get_context_data(form=form, form2=form2)
            messages.error(request, f'Error al crear el empleado: {e}')
            return self.render_to_response(context)
    def handle_no_permission(self):
        messages.error(self.request, 'No tienes permiso para añadir nuevos empleados.')
        return redirect('empleado_list')
class EmpleadoUpdateView(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    model = empleado
    template_name = 'core/empleado_form_edit.html'
    fields = ['run', 'fono', 'nacionalidad']
    success_url = reverse_lazy('empleado_list')
    permission_required = 'core.change_empleado'
    def handle_no_permission(self):
        messages.error(self.request, 'No tienes permiso para editar este empleado.')
        return redirect('empleado_list')
class EmpleadoDeleteView(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    model = empleado
    template_name = 'core/empleado_confirm_delete.html'
    success_url = reverse_lazy('empleado_list')
    permission_required = 'core.delete_empleado'
    def handle_no_permission(self):
        messages.error(self.request, 'No tienes permiso para eliminar este empleado.')
        return redirect('empleado_list')

# -----------------------------------------------------------------
# CRUD DE CONTRATOS (¡MODIFICADO!)
# -----------------------------------------------------------------
class ContratoListView(LoginRequiredMixin, ListView):
    model = contrato
    template_name = 'core/contrato_list.html'
    context_object_name = 'contratos'
    # paginate_by = 10 # <-- Se elimina el paginado estático
    PAGINATOR_OPTIONS = [5, 10, 15, 30]

    def get_paginate_by(self, queryset):
        page_size = self.request.GET.get('page_size', self.PAGINATOR_OPTIONS[1])
        if page_size not in map(str, self.PAGINATOR_OPTIONS):
            page_size = self.PAGINATOR_OPTIONS[1]
        return int(page_size)

    def get_queryset(self):
        queryset = super().get_queryset().select_related('empleado__user', 'cargo', 'departamento').order_by('-fecha_inicio') 
        query = self.request.GET.get('q')
        if query:
            queryset = queryset.filter(Q(empleado__user__first_name__icontains=query) | Q(empleado__user__last_name__icontains=query) | Q(empleado__run__icontains=query) | Q(cargo__nombre__icontains=query) | Q(departamento__nombre__icontains=query))
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['query'] = self.request.GET.get('q', '')
        current_page_size = str(self.get_paginate_by(self.object_list))
        context['current_page_size'] = current_page_size
        context['paginator_options'] = self.PAGINATOR_OPTIONS
        return context
# (El resto de vistas de Contrato... quedan igual)
class ContratoCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    model = contrato
    form_class = ContratoForm
    template_name = 'core/contrato_form.html'
    success_url = reverse_lazy('contrato_list')
    permission_required = 'core.add_contrato'
    def handle_no_permission(self):
        messages.error(self.request, 'No tienes permiso para añadir nuevos contratos.')
        return redirect('contrato_list')
class ContratoUpdateView(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    model = contrato
    form_class = ContratoForm
    template_name = 'core/contrato_form.html'
    success_url = reverse_lazy('contrato_list')
    permission_required = 'core.change_contrato'
    def handle_no_permission(self):
        messages.error(self.request, 'No tienes permiso para editar este contrato.')
        return redirect('contrato_list')
class ContratoDeleteView(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    model = contrato
    template_name = 'core/contrato_confirm_delete.html'
    success_url = reverse_lazy('contrato_list')
    permission_required = 'core.delete_contrato'
    def handle_no_permission(self):
        messages.error(self.request, 'No tienes permiso para eliminar este contrato.')
        return redirect('contrato_list')

# -----------------------------------------------------------------
# CRUD DE LIQUIDACIONES (¡MODIFICADO!)
# -----------------------------------------------------------------
class LiquidacionListView(LoginRequiredMixin, ListView):
    model = liquidacion
    template_name = 'core/liquidacion_list.html'
    context_object_name = 'liquidaciones'
    # paginate_by = 10 # <-- Se elimina el paginado estático
    PAGINATOR_OPTIONS = [5, 10, 15, 30]

    def get_paginate_by(self, queryset):
        page_size = self.request.GET.get('page_size', self.PAGINATOR_OPTIONS[1])
        if page_size not in map(str, self.PAGINATOR_OPTIONS):
            page_size = self.PAGINATOR_OPTIONS[1]
        return int(page_size)

    def get_queryset(self):
        queryset = super().get_queryset().select_related('contrato__empleado__user').order_by('-periodo') 
        query = self.request.GET.get('q')
        if query:
            queryset = queryset.filter(Q(contrato__empleado__user__first_name__icontains=query) | Q(contrato__empleado__user__last_name__icontains=query) | Q(contrato__empleado__run__icontains=query) | Q(periodo__year__icontains=query) | Q(estado__icontains=query))
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['query'] = self.request.GET.get('q', '')
        current_page_size = str(self.get_paginate_by(self.object_list))
        context['current_page_size'] = current_page_size
        context['paginator_options'] = self.PAGINATOR_OPTIONS
        return context
# (El resto de vistas de Liquidacion... quedan igual)
class LiquidacionCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    model = liquidacion
    form_class = LiquidacionForm
    template_name = 'core/liquidacion_form.html'
    success_url = reverse_lazy('liquidacion_list')
    permission_required = 'core.add_liquidacion'
    def form_valid(self, form):
        liquidacion = form.save(commit=False)
        imponible = form.cleaned_data.get('imponible', 0)
        no_imponible = form.cleaned_data.get('no_imponible', 0)
        descuentos = form.cleaned_data.get('descuentos', 0)
        anticipo = form.cleaned_data.get('anticipo', 0)
        liquidacion.tributable = imponible
        liquidacion.liquido = (imponible + no_imponible) - descuentos - anticipo
        liquidacion.save()
        messages.success(self.request, 'Liquidación creada y calculada exitosamente.')
        return super().form_valid(form)
    def handle_no_permission(self):
        messages.error(self.request, 'No tienes permiso para añadir nuevas liquidaciones.')
        return redirect('liquidacion_list')
class LiquidacionUpdateView(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    model = liquidacion
    form_class = LiquidacionForm
    template_name = 'core/liquidacion_form.html'
    success_url = reverse_lazy('liquidacion_list')
    permission_required = 'core.change_liquidacion'
    def form_valid(self, form):
        liquidacion = form.save(commit=False)
        imponible = form.cleaned_data.get('imponible', 0)
        no_imponible = form.cleaned_data.get('no_imponible', 0)
        descuentos = form.cleaned_data.get('descuentos', 0)
        anticipo = form.cleaned_data.get('anticipo', 0)
        liquidacion.tributable = imponible
        liquidacion.liquido = (imponible + no_imponible) - descuentos - anticipo
        liquidacion.save()
        messages.success(self.request, 'Liquidación actualizada y recalculada exitosamente.')
        return super().form_valid(form)
    def handle_no_permission(self):
        messages.error(self.request, 'No tienes permiso para editar esta liquidación.')
        return redirect('liquidacion_list')
class LiquidacionDeleteView(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    model = liquidacion
    template_name = 'core/liquidacion_confirm_delete.html'
    success_url = reverse_lazy('liquidacion_list')
    permission_required = 'core.delete_liquidacion'
    def handle_no_permission(self):
        messages.error(self.request, 'No tienes permiso para eliminar esta liquidación.')
        return redirect('liquidacion_list')

# -----------------------------------------------------------------
# CRUD DE CUENTAS BANCARIAS (¡MODIFICADO!)
# -----------------------------------------------------------------
class CuentaBancariaListView(LoginRequiredMixin, ListView):
    model = cuenta_bancaria
    template_name = 'core/cuenta_bancaria_list.html'
    context_object_name = 'cuentas'
    # paginate_by = 10 # <-- Se elimina el paginado estático
    PAGINATOR_OPTIONS = [5, 10, 15, 30]

    def get_paginate_by(self, queryset):
        page_size = self.request.GET.get('page_size', self.PAGINATOR_OPTIONS[1])
        if page_size not in map(str, self.PAGINATOR_OPTIONS):
            page_size = self.PAGINATOR_OPTIONS[1]
        return int(page_size)

    def get_queryset(self):
        queryset = super().get_queryset().select_related('empleado__user').order_by('empleado__user__first_name') 
        query = self.request.GET.get('q')
        if query:
            queryset = queryset.filter(Q(empleado__user__first_name__icontains=query) | Q(empleado__user__last_name__icontains=query) | Q(empleado__run__icontains=query) | Q(banco__icontains=query))
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['query'] = self.request.GET.get('q', '')
        current_page_size = str(self.get_paginate_by(self.object_list))
        context['current_page_size'] = current_page_size
        context['paginator_options'] = self.PAGINATOR_OPTIONS
        return context
# (El resto de vistas de Cuenta... quedan igual)
class CuentaBancariaCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    model = cuenta_bancaria
    form_class = CuentaBancariaForm
    template_name = 'core/cuenta_bancaria_form.html'
    success_url = reverse_lazy('cuenta_list')
    permission_required = 'core.add_cuenta_bancaria'
    def handle_no_permission(self):
        messages.error(self.request, 'No tienes permiso para añadir nuevas cuentas.')
        return redirect('cuenta_list')
class CuentaBancariaUpdateView(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    model = cuenta_bancaria
    form_class = CuentaBancariaForm
    template_name = 'core/cuenta_bancaria_form.html'
    success_url = reverse_lazy('cuenta_list')
    permission_required = 'core.change_cuenta_bancaria'
    def handle_no_permission(self):
        messages.error(self.request, 'No tienes permiso para editar esta cuenta.')
        return redirect('cuenta_list')
class CuentaBancariaDeleteView(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    model = cuenta_bancaria
    template_name = 'core/cuenta_bancaria_confirm_delete.html'
    success_url = reverse_lazy('cuenta_list')
    permission_required = 'core.delete_cuenta_bancaria'
    def handle_no_permission(self):
        messages.error(self.request, 'No tienes permiso para eliminar esta cuenta.')
        return redirect('cuenta_list')

# -----------------------------------------------------------------
# VISTAS DE EXPORTACIÓN A EXCEL (Sin cambios)
# -----------------------------------------------------------------
@login_required
def export_cargos_excel(request):
    cargos = cargo.objects.all()
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Cargos"
    ws.append(['ID', 'Nombre del Cargo', 'Descripción'])
    for c in cargos: ws.append([c.id, c.nombre, c.description])
    response = HttpResponse(content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',)
    response['Content-Disposition'] = 'attachment; filename=reporte_cargos.xlsx'
    wb.save(response)
    return response
@login_required
def export_departamentos_excel(request):
    departamentos = departamento.objects.all()
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Departamentos"
    ws.append(['ID', 'Nombre del Departamento', 'Descripción'])
    for d in departamentos: ws.append([d.id, d.nombre, d.description])
    response = HttpResponse(content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',)
    response['Content-Disposition'] = 'attachment; filename=reporte_departamentos.xlsx'
    wb.save(response)
    return response
@login_required
def export_empleados_excel(request):
    empleados = empleado.objects.all().select_related('user')
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Empleados"
    ws.append(['ID', 'RUT', 'Nombre', 'Apellido', 'Email', 'Teléfono'])
    for e in empleados:
        ws.append([
            e.id, e.run, e.user.first_name,
            e.user.last_name, e.user.email, e.fono
        ])
    response = HttpResponse(content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',)
    response['Content-Disposition'] = 'attachment; filename=reporte_empleados.xlsx'
    wb.save(response)
    return response
@login_required
def export_contratos_excel(request):
    contratos = contrato.objects.all().select_related('empleado__user', 'cargo', 'departamento')
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Contratos"
    ws.append(['ID Empleado', 'RUT', 'Nombre Empleado', 'Cargo', 'Departamento', 'Fecha Inicio', 'Fecha Fin'])
    for c in contratos:
        ws.append([
            c.empleado.id, c.empleado.run, c.empleado.user.get_full_name(),
            c.cargo.nombre, c.departamento.nombre, c.fecha_inicio, c.fecha_fin
        ])
    response = HttpResponse(content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',)
    response['Content-Disposition'] = 'attachment; filename=reporte_contratos.xlsx'
    wb.save(response)
    return response
@login_required
def export_liquidaciones_excel(request):
    liquidaciones = liquidacion.objects.all().select_related('contrato__empleado__user')
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Liquidaciones"
    ws.append(['ID Empleado', 'Nombre Empleado', 'Período', 'Imponible', 'No Imponible', 'Descuentos', 'Anticipo', 'Líquido a Pagar', 'Estado'])
    for l in liquidaciones:
        ws.append([
            l.contrato.empleado.id, l.contrato.empleado.user.get_full_name(), l.periodo,
            l.imponible, l.no_imponible, l.descuentos, l.anticipo, l.liquido, l.get_estado_display()
        ])
    response = HttpResponse(content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',)
    response['Content-Disposition'] = 'attachment; filename=reporte_liquidaciones.xlsx'
    wb.save(response)
    return response
@login_required
def export_cuentas_excel(request):
    cuentas = cuenta_bancaria.objects.all().select_related('empleado__user')
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Cuentas Bancarias"
    ws.append(['ID Empleado', 'Nombre Empleado', 'RUT', 'Banco', 'Tipo Cuenta', 'Número Cuenta', 'Correo'])
    for c in cuentas:
        ws.append([
            c.empleado.id, c.empleado.user.get_full_name(), c.empleado.run,
            c.banco, c.tipo_cuenta, c.numero_cuenta, c.correo
        ])
    response = HttpResponse(content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',)
    response['Content-Disposition'] = 'attachment; filename=reporte_cuentas_bancarias.xlsx'
    wb.save(response)
    return response