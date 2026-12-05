from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required

from .models import Cliente, Avaliacao, Dieta, Retorno
from .forms import ClienteForm, AvaliacaoForm, DietaForm, RetornoForm

from django.contrib.auth.decorators import user_passes_test


def apenas_nutricionista(view_func):
    def verificar_usuario(user):
        return user.is_authenticated and not Cliente.objects.filter(usuario=user).exists()

    return user_passes_test(verificar_usuario, login_url='login')(view_func)


def login_usuario(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        usuario = authenticate(request, username=username, password=password)

        if usuario is not None:
            login(request, usuario)

            if Cliente.objects.filter(usuario=usuario).exists():
                return redirect('inicio_cliente')

            return redirect('inicio')

        return render(request, 'core/login.html', {
            'erro': 'Usuário ou senha incorretos.'
        })

    return render(request, 'core/login.html')



def logout_usuario(request):
    logout(request)
    return redirect('login')

@apenas_nutricionista
def inicio(request):
    return render(request, 'core/inicio.html')

@apenas_nutricionista
def clientes(request):
    busca = request.GET.get('busca')

    if busca:
        lista_clientes = Cliente.objects.filter(nome__icontains=busca)
    else:
        lista_clientes = Cliente.objects.all()

    return render(request, 'core/clientes.html', {
        'clientes': lista_clientes
    })


@apenas_nutricionista
def cadastrar_cliente(request):
    if request.method == 'POST':
        form = ClienteForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('clientes')
    else:
        form = ClienteForm()

    return render(request, 'core/form_cliente.html', {
        'form': form,
        'edicao': False
    })


@apenas_nutricionista
def editar_cliente(request, id):
    cliente = Cliente.objects.get(id=id)

    if request.method == 'POST':
        form = ClienteForm(request.POST, instance=cliente)

        if form.is_valid():
            form.save()
            return redirect('clientes')
    else:
        form = ClienteForm(instance=cliente)

    return render(request, 'core/form_cliente.html', {
        'form': form,
        'edicao': True
    })

@apenas_nutricionista
def excluir_cliente(request, id):
    cliente = Cliente.objects.get(id=id)

    if request.method == 'POST':
        cliente.delete()
        return redirect('clientes')

    return render(request, 'core/excluir_cliente.html', {'cliente': cliente})

@apenas_nutricionista
def avaliacoes(request):
    lista_avaliacoes = Avaliacao.objects.all()

    return render(request, 'core/avaliacoes.html', {
        'avaliacoes': lista_avaliacoes
    })


@apenas_nutricionista
def cadastrar_avaliacao(request):
    if request.method == 'POST':
        form = AvaliacaoForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('avaliacoes')
    else:
        form = AvaliacaoForm()

    return render(request, 'core/form_avaliacao.html', {
        'form': form,
        'edicao': False
    })


@apenas_nutricionista
def editar_avaliacao(request, id):
    avaliacao = Avaliacao.objects.get(id=id)

    if request.method == 'POST':
        form = AvaliacaoForm(request.POST, instance=avaliacao)

        if form.is_valid():
            form.save()
            return redirect('avaliacoes')
    else:
        form = AvaliacaoForm(instance=avaliacao)

    return render(request, 'core/form_avaliacao.html', {
        'form': form,
        'edicao': True
    })
@apenas_nutricionista
def excluir_avaliacao(request, id):
    avaliacao = Avaliacao.objects.get(id=id)

    if request.method == 'POST':
        avaliacao.delete()
        return redirect('avaliacoes')

    return render(request, 'core/excluir_avaliacao.html', {
        'avaliacao': avaliacao
    })

@apenas_nutricionista
def dietas(request):
    lista_dietas = Dieta.objects.all()

    return render(request, 'core/dietas.html', {
        'dietas': lista_dietas
    })


@apenas_nutricionista
def cadastrar_dieta(request):
    if request.method == 'POST':
        form = DietaForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('dietas')
    else:
        form = DietaForm()

    return render(request, 'core/form_dieta.html', {
        'form': form,
        'edicao': False
    })


@apenas_nutricionista
def editar_dieta(request, id):
    dieta = Dieta.objects.get(id=id)

    if request.method == 'POST':
        form = DietaForm(request.POST, instance=dieta)

        if form.is_valid():
            form.save()
            return redirect('dietas')
    else:
        form = DietaForm(instance=dieta)

    return render(request, 'core/form_dieta.html', {
        'form': form,
        'edicao': True
    })

@apenas_nutricionista
def excluir_dieta(request, id):
    dieta = Dieta.objects.get(id=id)

    if request.method == 'POST':
        dieta.delete()
        return redirect('dietas')

    return render(request, 'core/excluir_dieta.html', {'dieta': dieta})

@apenas_nutricionista
def retornos(request):
    lista_retornos = Retorno.objects.all()

    return render(request, 'core/retornos.html', {
        'retornos': lista_retornos
    })


@apenas_nutricionista
def cadastrar_retorno(request):
    if request.method == 'POST':
        form = RetornoForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('retornos')
    else:
        form = RetornoForm()

    return render(request, 'core/form_retorno.html', {
        'form': form,
        'edicao': False
    })


@apenas_nutricionista
def editar_retorno(request, id):
    retorno = Retorno.objects.get(id=id)

    if request.method == 'POST':
        form = RetornoForm(request.POST, instance=retorno)

        if form.is_valid():
            form.save()
            return redirect('retornos')
    else:
        form = RetornoForm(instance=retorno)

    return render(request, 'core/form_retorno.html', {
        'form': form,
        'edicao': True
    })

@apenas_nutricionista
def excluir_retorno(request, id):
    retorno = Retorno.objects.get(id=id)

    if request.method == 'POST':
        retorno.delete()
        return redirect('retornos')

    return render(request, 'core/excluir_retorno.html', {
        'retorno': retorno
    })

@apenas_nutricionista
def historico_cliente(request, id):
    cliente = Cliente.objects.get(id=id)

    avaliacoes = cliente.avaliacao_set.all()
    dietas = cliente.dieta_set.all()
    retornos = cliente.retorno_set.all()

    return render(request, 'core/historico.html', {
        'cliente': cliente,
        'avaliacoes': avaliacoes,
        'dietas': dietas,
        'retornos': retornos
    })

@apenas_nutricionista
def relatorios(request):
    total_clientes = Cliente.objects.count()
    total_avaliacoes = Avaliacao.objects.count()
    total_dietas = Dieta.objects.count()
    total_retornos = Retorno.objects.count()

    contexto = {
        'total_clientes': total_clientes,
        'total_avaliacoes': total_avaliacoes,
        'total_dietas': total_dietas,
        'total_retornos': total_retornos,
    }

    return render(request, 'core/relatorios.html', contexto)