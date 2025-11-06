from django.urls import path
from . import views

urlpatterns = [
    path('', views.inicio_cinepolis, name='inicio'),
    path('sucursal/agregar/', views.agregar_sucursal, name='agregar_sucursal'),
    path('sucursal/ver/', views.ver_sucursales, name='ver_sucursales'),
    path('sucursal/actualizar/<int:id_sucursal>/', views.actualizar_sucursal, name='actualizar_sucursal'),
    path('sucursal/realizar_actualizacion/<int:id_sucursal>/', views.realizar_actualizacion_sucursal, name='realizar_actualizacion_sucursal'),
    path('sucursal/borrar/<int:id_sucursal>/', views.borrar_sucursal, name='borrar_sucursal'),
]
