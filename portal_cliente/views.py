from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from core.models import Cliente

@login_required(login_url='login')
def inicio_cliente(request):
    cliente = Cliente.objects.get(usuario=request.user)

    return render(request, 'portal_cliente/inicio.html', {
        'cliente': cliente
    })