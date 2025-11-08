# core/forms.py
from django import forms
from django.core.exceptions import ValidationError
from django.contrib.auth.models import User
# 1. AÑADIMOS 'cuenta_bancaria'
from .models import pago, empleado, contrato, turno_has_jornada, liquidacion, cuenta_bancaria

# --- Widget para que aparezca un calendario de fecha ---
class DateInput(forms.DateInput):
    input_type = 'date'

# -----------------------------------------------------------------
# (FORMULARIOS EXISTENTES)
# -----------------------------------------------------------------
class PagoForm(forms.ModelForm):
    # ... (código existente)
    class Meta:
        model = pago
        fields = "__all__"
        error_messages = { "monto": {"required": "El monto es obligatorio."}, "fecha_pago": {"required": "La fecha de pago es obligatoria."},}
    def clean_monto(self):
        monto = self.cleaned_data.get("monto")
        if monto is not None and monto <= 0: raise ValidationError("El monto debe ser mayor que cero.")
        return monto
    def clean_fecha_pago(self):
        fecha = self.cleaned_data.get("fecha_pago")
        if not fecha: raise ValidationError("La fecha de pago es obligatoria.")
        return fecha

class UserEditForm(forms.ModelForm):
    # ... (código existente)
    class Meta:
        model = User
        fields = ['first_name', 'last_name', 'email']
        labels = { 'first_name': 'Nombres', 'last_name': 'Apellidos', 'email': 'Correo Electrónico',}
        widgets = {
            'first_name': forms.TextInput(attrs={'class': 'form-control'}),
            'last_name': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
        }

class EmpleadoEditForm(forms.ModelForm):
    # ... (código existente)
    class Meta:
        model = empleado
        fields = ['fono', 'avatar']
        labels = { 'fono': 'Teléfono de contacto', 'avatar': 'Imagen de Perfil (Avatar)',}
        widgets = {
            'fono': forms.NumberInput(attrs={'class': 'form-control'}),
            'avatar': forms.ClearableFileInput(attrs={'class': 'form-control'}),
        }

class EmpleadoUserCreationForm(forms.ModelForm):
    # ... (código existente)
    password = forms.CharField(widget=forms.PasswordInput(attrs={'class': 'form-control'}), label="Contraseña")
    class Meta:
        model = User
        fields = ['username', 'password', 'first_name', 'last_name', 'email']
        labels = {'username': 'Nombre de Usuario (Login)','first_name': 'Nombres','last_name': 'Apellidos','email': 'Correo Electrónico'}
        widgets = {
            'username': forms.TextInput(attrs={'class': 'form-control'}),
            'first_name': forms.TextInput(attrs={'class': 'form-control'}),
            'last_name': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
        }

class EmpleadoCreationForm(forms.ModelForm):
    # ... (código existente)
    class Meta:
        model = empleado
        fields = ['run', 'fono', 'nacionalidad']
        labels = {'run': 'RUT (con guion)','fono': 'Teléfono','nacionalidad': 'Nacionalidad'}
        widgets = {
            'run': forms.TextInput(attrs={'class': 'form-control'}),
            'fono': forms.NumberInput(attrs={'class': 'form-control'}),
            'nacionalidad': forms.TextInput(attrs={'class': 'form-control'}),
        }

class ContratoForm(forms.ModelForm):
    # ... (código existente)
    class Meta:
        model = contrato
        fields = ['empleado', 'cargo', 'departamento', 'turno_has_jornada', 'fecha_inicio', 'fecha_fin', 'detalle_contrato']
        widgets = {
            'empleado': forms.Select(attrs={'class': 'form-control form-select'}),
            'cargo': forms.Select(attrs={'class': 'form-control form-select'}),
            'departamento': forms.Select(attrs={'class': 'form-control form-select'}),
            'turno_has_jornada': forms.Select(attrs={'class': 'form-control form-select'}),
            'fecha_inicio': DateInput(attrs={'class': 'form-control'}),
            'fecha_fin': DateInput(attrs={'class': 'form-control'}),
            'detalle_contrato': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }

class LiquidacionForm(forms.ModelForm):
    # ... (código existente)
    class Meta:
        model = liquidacion
        fields = ['contrato', 'periodo', 'fecha_pago', 'estado', 'imponible', 'no_imponible', 'descuentos', 'anticipo']
        labels = {
            'contrato': 'Contrato del Empleado', 'periodo': 'Período de Pago (ej. 01-10-2024)', 'fecha_pago': 'Fecha de Emisión del Pago',
            'estado': 'Estado de la Liquidación', 'imponible': 'Monto Imponible ($)', 'no_imponible': 'Monto No Imponible ($)',
            'descuentos': 'Descuentos Legales (AFP, Salud) ($)', 'anticipo': 'Anticipos ($)',
        }
        widgets = {
            'contrato': forms.Select(attrs={'class': 'form-control form-select'}),
            'periodo': DateInput(attrs={'class': 'form-control'}),
            'fecha_pago': DateInput(attrs={'class': 'form-control'}),
            'estado': forms.Select(attrs={'class': 'form-control form-select'}),
            'imponible': forms.NumberInput(attrs={'class': 'form-control'}),
            'no_imponible': forms.NumberInput(attrs={'class': 'form-control'}),
            'descuentos': forms.NumberInput(attrs={'class': 'form-control'}),
            'anticipo': forms.NumberInput(attrs={'class': 'form-control'}),
        }

# -----------------------------------------------------------------
# ¡NUEVO FORMULARIO PARA EL CRUD DE CUENTAS BANCARIAS!
# -----------------------------------------------------------------
class CuentaBancariaForm(forms.ModelForm):
    class Meta:
        model = cuenta_bancaria
        fields = ['empleado', 'banco', 'tipo_cuenta', 'numero_cuenta', 'correo']
        labels = {
            'empleado': 'Empleado Dueño de la Cuenta',
            'banco': 'Nombre del Banco',
            'tipo_cuenta': 'Tipo de Cuenta (ej. Vista, Corriente)',
            'numero_cuenta': 'Número de Cuenta',
            'correo': 'Correo electrónico asociado'
        }
        widgets = {
            'empleado': forms.Select(attrs={'class': 'form-control form-select'}),
            'banco': forms.TextInput(attrs={'class': 'form-control'}),
            'tipo_cuenta': forms.TextInput(attrs={'class': 'form-control'}),
            'numero_cuenta': forms.NumberInput(attrs={'class': 'form-control'}),
            'correo': forms.EmailInput(attrs={'class': 'form-control'}),
        }