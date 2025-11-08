# core/urls.py
from django.urls import path
from . import views

urlpatterns = [
    # URLs del CRUD de Cargos
    path('cargos/', views.CargoListView.as_view(), name='cargo_list'),
    path('cargos/crear/', views.CargoCreateView.as_view(), name='cargo_create'),
    path('cargos/<int:pk>/editar/', views.CargoUpdateView.as_view(), name='cargo_update'),
    path('cargos/<int:pk>/eliminar/', views.CargoDeleteView.as_view(), name='cargo_delete'),
    path('cargos/exportar/', views.export_cargos_excel, name='export_cargos_excel'),

    # URLs del CRUD de Departamentos
    path('departamentos/', views.DepartamentoListView.as_view(), name='departamento_list'),
    path('departamentos/crear/', views.DepartamentoCreateView.as_view(), name='departamento_create'),
    path('departamentos/<int:pk>/editar/', views.DepartamentoUpdateView.as_view(), name='departamento_update'),
    path('departamentos/<int:pk>/eliminar/', views.DepartamentoDeleteView.as_view(), name='departamento_delete'),
    path('departamentos/exportar/', views.export_departamentos_excel, name='export_departamentos_excel'),

    # URLs del CRUD de Empleados
    path('empleados/', views.EmpleadoListView.as_view(), name='empleado_list'),
    path('empleados/crear/', views.EmpleadoCreateView.as_view(), name='empleado_create'),
    path('empleados/<int:pk>/editar/', views.EmpleadoUpdateView.as_view(), name='empleado_update'),
    path('empleados/<int:pk>/eliminar/', views.EmpleadoDeleteView.as_view(), name='empleado_delete'),
    path('empleados/exportar/', views.export_empleados_excel, name='export_empleados_excel'), # <-- NUEVA

    # URLs del CRUD de Contratos
    path('contratos/', views.ContratoListView.as_view(), name='contrato_list'),
    path('contratos/crear/', views.ContratoCreateView.as_view(), name='contrato_create'),
    path('contratos/<int:pk>/editar/', views.ContratoUpdateView.as_view(), name='contrato_update'),
    path('contratos/<int:pk>/eliminar/', views.ContratoDeleteView.as_view(), name='contrato_delete'),
    path('contratos/exportar/', views.export_contratos_excel, name='export_contratos_excel'), # <-- NUEVA

    # URLs del CRUD de Liquidaciones
    path('liquidaciones/', views.LiquidacionListView.as_view(), name='liquidacion_list'),
    path('liquidaciones/crear/', views.LiquidacionCreateView.as_view(), name='liquidacion_create'),
    path('liquidaciones/<int:pk>/editar/', views.LiquidacionUpdateView.as_view(), name='liquidacion_update'),
    path('liquidaciones/<int:pk>/eliminar/', views.LiquidacionDeleteView.as_view(), name='liquidacion_delete'),
    path('liquidaciones/exportar/', views.export_liquidaciones_excel, name='export_liquidaciones_excel'), # <-- NUEVA

    # URLs del CRUD de Cuentas Bancarias
    path('cuentas/', views.CuentaBancariaListView.as_view(), name='cuenta_list'),
    path('cuentas/crear/', views.CuentaBancariaCreateView.as_view(), name='cuenta_create'),
    path('cuentas/<int:pk>/editar/', views.CuentaBancariaUpdateView.as_view(), name='cuenta_update'),
    path('cuentas/<int:pk>/eliminar/', views.CuentaBancariaDeleteView.as_view(), name='cuenta_delete'),
    path('cuentas/exportar/', views.export_cuentas_excel, name='export_cuentas_excel'), # <-- NUEVA
]