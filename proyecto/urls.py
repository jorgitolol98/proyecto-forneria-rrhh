# proyecto/urls.py
from django.contrib import admin
from django.urls import path, include
from web.views import inicio, perfil
from core.views import prueba
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),

    # Rutas de 'web'
    path('', inicio, name='inicio'),
    path('inicio/', inicio, name='inicio'),
    path('perfil/', perfil, name='perfil'),

    # Rutas de 'core' (Prueba y el nuevo CRUD)
    path('prueba/', prueba, name='prueba'),
    path('app/', include('core.urls')), # <-- AÑADIMOS ESTA LÍNEA

    # URLs de Autenticación
    path('accounts/', include('django.contrib.auth.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)