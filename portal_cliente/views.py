
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from core.models import Cliente, Avaliacao, Dieta, Retorno


@login_required(login_url='login')
def inicio_cliente(request):
    cliente = Cliente.objects.filter(usuario=request.user).first()

    if cliente is None:
        return redirect('inicio')

    # Informações do cliente
    avaliacoes = Avaliacao.objects.filter(
        cliente=cliente
    ).order_by('-data')

    dietas = Dieta.objects.filter(
        cliente=cliente
    ).order_by('-data_cadastro')

    retornos = Retorno.objects.filter(
        cliente=cliente
    ).order_by('-data')

    contexto = {
        'cliente': cliente,
        'avaliacoes': avaliacoes,
        'dietas': dietas,
        'retornos': retornos,
        'total_avaliacoes': avaliacoes.count(),
        'total_dietas': dietas.count(),
        'total_retornos': retornos.count(),
    }

    return render(
        request,
        'portal_cliente/inicio.html',
        contexto
    )
