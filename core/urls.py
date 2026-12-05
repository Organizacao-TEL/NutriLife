
from django.urls import path
from . import views

urlpatterns = [
    # Login e acesso
    path('', views.login_usuario, name='login'),
    path('login/', views.login_usuario),
    path('logout/', views.logout_usuario, name='logout'),

    # Painel do nutricionista
    path('inicio/', views.inicio, name='inicio'),

    # Clientes
    path('clientes/', views.clientes, name='clientes'),
    path('clientes/cadastrar/', views.cadastrar_cliente, name='cadastrar_cliente'),
    path('clientes/editar/<int:id>/', views.editar_cliente, name='editar_cliente'),
    path('clientes/excluir/<int:id>/', views.excluir_cliente, name='excluir_cliente'),
    path('clientes/historico/<int:id>/', views.historico_cliente, name='historico_cliente'),

    # Avaliações
    path('avaliacoes/', views.avaliacoes, name='avaliacoes'),
    path('avaliacoes/cadastrar/', views.cadastrar_avaliacao, name='cadastrar_avaliacao'),
    path('avaliacoes/editar/<int:id>/', views.editar_avaliacao, name='editar_avaliacao'),
    path('avaliacoes/excluir/<int:id>/', views.excluir_avaliacao, name='excluir_avaliacao'),

    # Dietas
    path('dietas/', views.dietas, name='dietas'),
    path('dietas/cadastrar/', views.cadastrar_dieta, name='cadastrar_dieta'),
    path('dietas/editar/<int:id>/', views.editar_dieta, name='editar_dieta'),
    path('dietas/excluir/<int:id>/', views.excluir_dieta, name='excluir_dieta'),

    # Retornos
    path('retornos/', views.retornos, name='retornos'),
    path('retornos/cadastrar/', views.cadastrar_retorno, name='cadastrar_retorno'),
    path('retornos/editar/<int:id>/', views.editar_retorno, name='editar_retorno'),
    path('retornos/excluir/<int:id>/', views.excluir_retorno, name='excluir_retorno'),

    # Relatórios
    path('relatorios/', views.relatorios, name='relatorios'),
]
