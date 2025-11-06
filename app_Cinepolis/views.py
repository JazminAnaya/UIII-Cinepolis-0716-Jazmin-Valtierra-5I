from django.shortcuts import render, redirect, get_object_or_404
from .models import Sucursal

def inicio_cinepolis(request):
    return render(request, 'inicio.html')

def agregar_sucursal(request):
    if request.method == 'POST':
        # obtener datos del POST sin validación (según indicación)
        nombre = request.POST.get('nombre_cine')
        direccion = request.POST.get('direccion')
        ciudad = request.POST.get('ciudad')
        telefono = request.POST.get('telefono')
        numero_salas = request.POST.get('numero_salas') or 0
        estado = request.POST.get('estado') or 'activo'
        formatos = request.POST.get('formatos') or 'tradicional'

        suc = Sucursal(
            nombre_cine=nombre,
            direccion=direccion,
            ciudad=ciudad,
            telefono=telefono,
            numero_salas=int(numero_salas),
            estado=estado,
            formatos=formatos
        )
        suc.save()
        return redirect('ver_sucursales')

    return render(request, 'sucursal/agregar_sucursal.html')

def ver_sucursales(request):
    sucursales = Sucursal.objects.all()
    return render(request, 'sucursal/ver_sucursales.html', {'sucursales': sucursales})

def actualizar_sucursal(request, id_sucursal):
    suc = get_object_or_404(Sucursal, pk=id_sucursal)
    return render(request, 'sucursal/actualizar_sucursal.html', {'sucursal': suc})

def realizar_actualizacion_sucursal(request, id_sucursal):
    suc = get_object_or_404(Sucursal, pk=id_sucursal)
    if request.method == 'POST':
        suc.nombre_cine = request.POST.get('nombre_cine')
        suc.direccion = request.POST.get('direccion')
        suc.ciudad = request.POST.get('ciudad')
        suc.telefono = request.POST.get('telefono')
        suc.numero_salas = int(request.POST.get('numero_salas') or suc.numero_salas)
        suc.estado = request.POST.get('estado') or suc.estado
        suc.formatos = request.POST.get('formatos') or suc.formatos
        suc.save()
        return redirect('ver_sucursales')
    # si alguien entra por GET redirigimos al formulario de edición
    return redirect('actualizar_sucursal', id_sucursal=id_sucursal)

def borrar_sucursal(request, id_sucursal):
    suc = get_object_or_404(Sucursal, pk=id_sucursal)
    if request.method == 'POST':
        suc.delete()
        return redirect('ver_sucursales')
    return render(request, 'sucursal/borrar_sucursal.html', {'sucursal': suc})
