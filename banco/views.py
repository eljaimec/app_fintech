import re                                  # re = herramienta para revisar textos
from django.shortcuts import render         # render = mostrar una página .html
from .models import Cuenta                   # traemos nuestro modelo Cuenta


# ---------- Funciones de ayuda (validaciones) ----------
# Las separamos para que el código quede ordenado y fácil de leer.
# Cada una devuelve True (válido) o False (no válido).

def usuario_valido(usuario):
    # Regla 1: debe medir entre 4 y 12 caracteres.
    if len(usuario) < 4 or len(usuario) > 12: 
        return False
    # Regla 2: solo letras, números y guion bajo (_).
    # El patrón r'^[A-Za-z0-9_]+$' significa justamente eso, de principio a fin.
    if not re.match(r'^[A-Za-z0-9_]+$', usuario):
        return False
    return True


def contrasena_valida(contrasena):
    if len(contrasena) < 8:                     # mínimo 8 caracteres
        return False
    if ' ' in contrasena:                       # no se permiten espacios
        return False
    if not re.search(r'[A-Z]', contrasena):     # debe tener una MAYÚSCULA
        return False
    if not re.search(r'[a-z]', contrasena):     # debe tener una minúscula
        return False
    if not re.search(r'[0-9]', contrasena):     # debe tener un número
        return False
    return True

# ---------- REQ-01: Registro ----------

def registro(request):
    # request = todo lo que llega desde el navegador.
    # request.method nos dice si la usuaria solo ABRIÓ la página (GET)
    # o si ENVIÓ el formulario con el botón (POST).
    if request.method == 'POST':

        # Tomamos lo que escribió. El texto 'usuario' es el name del <input>.
        # .strip() borra los espacios sobrantes al inicio y al final (sanitización).
        user = request.POST.get('usuario', '').strip()
        password = request.POST.get('contrasena', '').strip()
       
        # Todo bien -> creamos la cuenta en la base de datos con saldo 0.00.
        Cuenta.objects.create(usuario=user, contrasena=password, saldo=0.00)

        # Y mostramos un mensaje de éxito.
        return render(request, 'registro.html', {
            'exito': '¡Cuenta de ' + str(user) + ' creada con éxito! Ya puedes iniciar sesión.'
        })

    # Si fue GET (primera visita), solo mostramos el formulario vacío.
    return render(request, 'registro.html')

