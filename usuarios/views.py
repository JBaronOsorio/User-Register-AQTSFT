from django.shortcuts import render, redirect
from .models import Usuario


def crear_usuario(request):
    mensaje = ""

    if request.method == 'POST':
        nombre = request.POST.get('nombre_usuario')

        if nombre and nombre.strip():
            Usuario.objects.create(nombre_usuario=nombre)
            return redirect('crear_usuario')
        else:
            mensaje = "El nombre de usuario no puede estar vacío."

    usuarios = Usuario.objects.all()

    return render(request, 'usuarios/formulario.html', {
        'mensaje': mensaje,
        'usuarios': usuarios
    })


