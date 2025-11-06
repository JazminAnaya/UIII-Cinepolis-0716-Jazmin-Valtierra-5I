from django.contrib import admin
from .models import Sucursal, Sala, Pelicula

@admin.register(Sucursal)
class SucursalAdmin(admin.ModelAdmin):
    list_display = (
        'id_sucursal',
        'nombre_cine',
        'direccion',  
        'ciudad',
        'telefono',
        'numero_salas',
        'estado',
        'formatos'
    )
    search_fields = ('nombre_cine', 'ciudad', 'direccion')
    list_filter = ('estado', 'formatos')

# Opcional: registrar Sala y Pelicula (puedes comentarlos si no quieres verlos aún)
admin.site.register(Sala)
admin.site.register(Pelicula)
