from django.urls import path, include 

urlpatterns = [
    path('api/', include('clientes.urls')), # Incluye las URLs de la aplicación clientes
    path('api/', include('productos.urls')), # Incluye las URLs de la aplicación productos
]
