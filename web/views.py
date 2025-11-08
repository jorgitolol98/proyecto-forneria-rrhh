# web/views.py
from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import PasswordChangeForm
from django.contrib.auth import update_session_auth_hash
from core.forms import UserEditForm, EmpleadoEditForm
from core.models import empleado # Importamos el modelo empleado

def inicio(request):
    return render(request, 'web/inicio.html')

@login_required # <-- 1. Solo usuarios logueados pueden ver esto
def perfil(request):
    # 2. Manejar el envío de formularios (POST)
    if request.method == 'POST':
        # Instanciamos los tres formularios con los datos enviados
        user_form = UserEditForm(request.POST, instance=request.user)
        
        # Debemos manejar el 'request.user.empleado'
        # Es posible que un usuario (ej. 'jorgito') no tenga un 'empleado' asociado.
        # Usamos un try-except para manejar esto.
        try:
            empleado_instance = request.user.empleado
        except empleado.DoesNotExist:
            empleado_instance = None # Si no existe, no podemos editarlo

        empleado_form = EmpleadoEditForm(request.POST, request.FILES, instance=empleado_instance)
        
        password_form = PasswordChangeForm(request.user, request.POST)

        # 3. Validar y guardar
        if 'update_profile' in request.POST: # Si el usuario guardó el perfil...
            if user_form.is_valid() and empleado_form.is_valid():
                user_form.save()
                if empleado_instance: # Solo guardar si el empleado existe
                    empleado_form.save()
                messages.success(request, '¡Tu perfil ha sido actualizado con éxito!')
                return redirect('perfil')

        elif 'change_password' in request.POST: # Si el usuario cambió la contraseña...
            if password_form.is_valid():
                user = password_form.save()
                # Importante: actualiza la sesión para que no se desloguee
                update_session_auth_hash(request, user) 
                messages.success(request, '¡Tu contraseña ha sido cambiada con éxito!')
                return redirect('perfil')
            else:
                messages.error(request, 'Por favor corrige los errores en el formulario de contraseña.')

    # 4. Mostrar los formularios vacíos o con datos (GET)
    else:
        user_form = UserEditForm(instance=request.user)
        
        try:
            empleado_instance = request.user.empleado
        except empleado.DoesNotExist:
            empleado_instance = None
            
        empleado_form = EmpleadoEditForm(instance=empleado_instance)
        password_form = PasswordChangeForm(request.user)

    # 5. Renderizar el template
    context = {
        'user_form': user_form,
        'empleado_form': empleado_form,
        'password_form': password_form
    }
    return render(request, 'web/perfil.html', context)