# views.py
from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Inscripcion

def registrar_alumno(request):
    if request.method == 'POST':
        try:
            # Combinar prefijo y número de cédula
            prefijo = request.POST.get('ci_prefix')
            cedula_num = request.POST.get('cedula')
            cedula_final = f"{prefijo}{cedula_num}"

            # Crear instancia del modelo con los datos del formulario
            nueva_inscripcion = Inscripcion(
                cedula=cedula_final,
                nombres=request.POST.get('nombres'),
                apellidos=request.POST.get('apellidos'),
                fecha_nacimiento=request.POST.get('fecha_nacimiento'),
                profesion=request.POST.get('profesion'),
                direccion=request.POST.get('direccion'),
                correo=request.POST.get('correo'),
                telefono=request.POST.get('telefono'),
                foto=request.FILES.get('fotoAlumno'), # Archivo importante
                monto=request.POST.get('monto'),
                referencia=request.POST.get('referencia'),
                banco=request.POST.get('banco')
            )
            nueva_inscripcion.save()
            
            messages.success(request, "¡Registro completado exitosamente!")
            return redirect('inicio') # Cambia esto a tu URL de éxito

        except Exception as e:
            messages.error(request, f"Error al procesar el registro: {e}")

    return render(request, 'bienvenida.html')