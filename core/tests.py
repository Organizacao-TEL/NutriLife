from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from core.models import Cliente, Avaliacao, Dieta, Retorno


class AutenticacaoETesteDeAcesso(TestCase):
    def setUp(self):
        self.nutricionista = User.objects.create_user(
            username="nutricionista", password="SenhaForte123"
        )
        self.cliente_usuario = User.objects.create_user(
            username="cliente", password="SenhaForte123"
        )
        self.cliente = Cliente.objects.create(
            usuario=self.cliente_usuario,
            nome="Ana Cliente", idade=25, peso=60.0,
            altura=1.65, contato="84999990000"
        )

    def test_login_valido_redireciona_nutricionista_para_inicio(self):
        resposta = self.client.post(reverse("login"), {
            "username": "nutricionista",
            "password": "SenhaForte123",
        })
        self.assertRedirects(resposta, reverse("inicio"))

    def test_login_invalido_exibe_mensagem_de_erro(self):
        resposta = self.client.post(reverse("login"), {
            "username": "nutricionista",
            "password": "senha-errada",
        })
        self.assertEqual(resposta.status_code, 200)
        self.assertContains(resposta, "Usuário ou senha incorretos.")

    def test_login_de_cliente_redireciona_para_portal_do_cliente(self):
        resposta = self.client.post(reverse("login"), {
            "username": "cliente",
            "password": "SenhaForte123",
        })
        self.assertRedirects(resposta, reverse("inicio_cliente"))

    def test_usuario_nao_autenticado_e_redirecionado_ao_login(self):
        resposta = self.client.get(reverse("clientes"))
        self.assertRedirects(
            resposta, f"{reverse('login')}?next={reverse('clientes')}"
        )

    def test_cliente_nao_acessa_area_da_nutricionista(self):
        self.client.login(username="cliente", password="SenhaForte123")
        resposta = self.client.get(reverse("clientes"))
        self.assertRedirects(
            resposta, f"{reverse('login')}?next={reverse('clientes')}"
        )

    def test_logout_encaminha_para_login(self):
        self.client.login(username="nutricionista", password="SenhaForte123")
        resposta = self.client.get(reverse("logout"))
        self.assertRedirects(resposta, reverse("login"))


class TestesDeClientes(TestCase):
    def setUp(self):
        self.usuario = User.objects.create_user(
            username="nutricionista", password="SenhaForte123"
        )
        self.client.login(username="nutricionista", password="SenhaForte123")

    def test_cadastrar_cliente_com_dados_validos(self):
        resposta = self.client.post(reverse("cadastrar_cliente"), {
            "nome": "João da Silva", "idade": 30, "peso": 80,
            "altura": 1.75, "contato": "84988887777",
        })
        self.assertRedirects(resposta, reverse("clientes"))
        self.assertTrue(Cliente.objects.filter(nome="João da Silva").exists())

    def test_formulario_de_cliente_rejeita_campos_obrigatorios_vazios(self):
        resposta = self.client.post(reverse("cadastrar_cliente"), {
            "nome": "", "idade": "", "peso": "",
            "altura": "", "contato": "",
        })
        self.assertEqual(resposta.status_code, 200)
        self.assertEqual(Cliente.objects.count(), 0)

    def test_busca_de_cliente_por_nome_ignora_maiusculas(self):
        Cliente.objects.create(
            nome="Maria Oliveira", idade=22, peso=55,
            altura=1.60, contato="84988887777"
        )
        resposta = self.client.get(reverse("clientes"), {"busca": "mArIa"})
        self.assertContains(resposta, "Maria Oliveira")

    def test_editar_cliente_atualiza_dados(self):
        cliente = Cliente.objects.create(
            nome="João", idade=30, peso=80,
            altura=1.75, contato="84988887777"
        )
        resposta = self.client.post(
            reverse("editar_cliente", args=[cliente.id]),
            {"nome": "João Silva", "idade": 31, "peso": 81,
             "altura": 1.76, "contato": "84977776666"},
        )
        self.assertRedirects(resposta, reverse("clientes"))
        cliente.refresh_from_db()
        self.assertEqual(cliente.nome, "João Silva")
        self.assertEqual(cliente.idade, 31)

    def test_excluir_cliente_remove_registro(self):
        cliente = Cliente.objects.create(
            nome="João", idade=30, peso=80,
            altura=1.75, contato="84988887777"
        )
        resposta = self.client.post(
            reverse("excluir_cliente", args=[cliente.id])
        )
        self.assertRedirects(resposta, reverse("clientes"))
        self.assertFalse(Cliente.objects.filter(id=cliente.id).exists())


class TestesDeAvaliacoesDietasERetornos(TestCase):
    def setUp(self):
        self.usuario = User.objects.create_user(
            username="nutricionista", password="SenhaForte123"
        )
        self.client.login(username="nutricionista", password="SenhaForte123")
        self.cliente = Cliente.objects.create(
            nome="Ana", idade=25, peso=60,
            altura=1.65, contato="84999990000"
        )

    def test_cadastrar_avaliacao(self):
        resposta = self.client.post(reverse("cadastrar_avaliacao"), {
            "cliente": self.cliente.id, "peso": "59.50",
            "altura": "1.65", "cintura": "70.00",
            "quadril": "95.00", "observacoes": "Avaliação inicial",
        })
        self.assertRedirects(resposta, reverse("avaliacoes"))
        self.assertTrue(Avaliacao.objects.filter(cliente=self.cliente).exists())

    def test_editar_avaliacao(self):
        avaliacao = Avaliacao.objects.create(
            cliente=self.cliente, peso="60.00", altura=1.65
        )
        resposta = self.client.post(
            reverse("editar_avaliacao", args=[avaliacao.id]),
            {"cliente": self.cliente.id, "peso": "58.00",
             "altura": "1.65", "cintura": "", "quadril": "",
             "observacoes": "Atualizada"},
        )
        self.assertRedirects(resposta, reverse("avaliacoes"))
        avaliacao.refresh_from_db()
        self.assertEqual(str(avaliacao.peso), "58.00")

    def test_excluir_avaliacao(self):
        avaliacao = Avaliacao.objects.create(
            cliente=self.cliente, peso="60.00", altura=1.65
        )
        resposta = self.client.post(
            reverse("excluir_avaliacao", args=[avaliacao.id])
        )
        self.assertRedirects(resposta, reverse("avaliacoes"))
        self.assertFalse(Avaliacao.objects.filter(id=avaliacao.id).exists())

    def test_cadastrar_dieta(self):
        resposta = self.client.post(reverse("cadastrar_dieta"), {
            "cliente": self.cliente.id, "nome": "Plano alimentar",
            "descricao": "Descrição do plano alimentar",
        })
        self.assertRedirects(resposta, reverse("dietas"))
        self.assertTrue(Dieta.objects.filter(nome="Plano alimentar").exists())

    def test_editar_dieta(self):
        dieta = Dieta.objects.create(
            cliente=self.cliente, nome="Plano A", descricao="Descrição A"
        )
        resposta = self.client.post(
            reverse("editar_dieta", args=[dieta.id]),
            {"cliente": self.cliente.id, "nome": "Plano B",
             "descricao": "Descrição B"},
        )
        self.assertRedirects(resposta, reverse("dietas"))
        dieta.refresh_from_db()
        self.assertEqual(dieta.nome, "Plano B")

    def test_excluir_dieta(self):
        dieta = Dieta.objects.create(
            cliente=self.cliente, nome="Plano A", descricao="Descrição A"
        )
        resposta = self.client.post(
            reverse("excluir_dieta", args=[dieta.id])
        )
        self.assertRedirects(resposta, reverse("dietas"))
        self.assertFalse(Dieta.objects.filter(id=dieta.id).exists())

    def test_cadastrar_retorno(self):
        resposta = self.client.post(reverse("cadastrar_retorno"), {
            "cliente": self.cliente.id, "evolucao": "Boa evolução",
            "ajustes": "Manter plano", "observacoes": "Retorno mensal",
        })
        self.assertRedirects(resposta, reverse("retornos"))
        self.assertTrue(Retorno.objects.filter(cliente=self.cliente).exists())

    def test_editar_retorno(self):
        retorno = Retorno.objects.create(
            cliente=self.cliente, evolucao="Evolução inicial"
        )
        resposta = self.client.post(
            reverse("editar_retorno", args=[retorno.id]),
            {"cliente": self.cliente.id, "evolucao": "Evolução atualizada",
             "ajustes": "", "observacoes": ""},
        )
        self.assertRedirects(resposta, reverse("retornos"))
        retorno.refresh_from_db()
        self.assertEqual(retorno.evolucao, "Evolução atualizada")

    def test_excluir_retorno(self):
        retorno = Retorno.objects.create(
            cliente=self.cliente, evolucao="Evolução inicial"
        )
        resposta = self.client.post(
            reverse("excluir_retorno", args=[retorno.id])
        )
        self.assertRedirects(resposta, reverse("retornos"))
        self.assertFalse(Retorno.objects.filter(id=retorno.id).exists())

    def test_historico_exibe_registros_do_cliente(self):
        Avaliacao.objects.create(
            cliente=self.cliente, peso="60.00", altura=1.65
        )
        Dieta.objects.create(
            cliente=self.cliente, nome="Plano", descricao="Descrição"
        )
        Retorno.objects.create(cliente=self.cliente, evolucao="Evolução")
        resposta = self.client.get(
            reverse("historico_cliente", args=[self.cliente.id])
        )
        self.assertEqual(resposta.status_code, 200)
        self.assertEqual(len(resposta.context["avaliacoes"]), 1)
        self.assertEqual(len(resposta.context["dietas"]), 1)
        self.assertEqual(len(resposta.context["retornos"]), 1)

    def test_relatorios_apresentam_totais_cadastrados(self):
        Avaliacao.objects.create(
            cliente=self.cliente, peso="60.00", altura=1.65
        )
        Dieta.objects.create(
            cliente=self.cliente, nome="Plano", descricao="Descrição"
        )
        Retorno.objects.create(cliente=self.cliente, evolucao="Evolução")
        resposta = self.client.get(reverse("relatorios"))
        self.assertEqual(resposta.status_code, 200)
        self.assertEqual(resposta.context["total_clientes"], 1)
        self.assertEqual(resposta.context["total_avaliacoes"], 1)
        self.assertEqual(resposta.context["total_dietas"], 1)
        self.assertEqual(resposta.context["total_retornos"], 1)


class TestesDoPortalDoCliente(TestCase):
    def setUp(self):
        self.usuario = User.objects.create_user(
            username="cliente", password="SenhaForte123"
        )
        self.cliente = Cliente.objects.create(
            usuario=self.usuario, nome="Ana", idade=25, peso=60,
            altura=1.65, contato="84999990000"
        )
        self.outro_cliente = Cliente.objects.create(
            nome="Bruna", idade=28, peso=62,
            altura=1.68, contato="84988887777"
        )

    def test_portal_exibe_apenas_dados_do_cliente_logado(self):
        Avaliacao.objects.create(
            cliente=self.cliente, peso="60.00", altura=1.65
        )
        Avaliacao.objects.create(
            cliente=self.outro_cliente, peso="62.00", altura=1.68
        )
        Dieta.objects.create(
            cliente=self.cliente, nome="Minha dieta", descricao="Plano"
        )
        Dieta.objects.create(
            cliente=self.outro_cliente, nome="Outra dieta", descricao="Plano"
        )
        Retorno.objects.create(cliente=self.cliente, evolucao="Meu retorno")
        Retorno.objects.create(cliente=self.outro_cliente, evolucao="Outro retorno")

        self.client.login(username="cliente", password="SenhaForte123")
        resposta = self.client.get(reverse("inicio_cliente"))

        self.assertEqual(resposta.status_code, 200)
        self.assertEqual(resposta.context["total_avaliacoes"], 1)
        self.assertEqual(resposta.context["total_dietas"], 1)
        self.assertEqual(resposta.context["total_retornos"], 1)
        self.assertContains(resposta, "Minha dieta")
        self.assertNotContains(resposta, "Outra dieta")
