from rest_framework.test import APITestCase
from rest_framework import status

from .models import Livro, Emprestimo

# Create your tests here.

class EmprestimoTests(APITestCase):
    def setUp(self):
        self.livro = Livro.objects.create(
            titulo="Irmaos Karamazov",
            autor = "Dostoievski",
            descricao = "teste",
            data_publicacao = "1866-01-01",
            editora = "Editora 34",
        )

    def test_nao_empresta_livro_ja_emprestado(self):
        Emprestimo.objects.create(
            livro = self.livro,
            usuario = "maria",
            email = "maria@email.com",
        )

        dados ={
            "livro": self.livro.id,
            "usuario": "joao",
            "email": "joao@email.com",
        }

        resposta = self.client.post("/emprestimos/", dados, format="json")

        self.assertEqual(resposta.status_code, status.HTTP_400_BAD_REQUEST)


    def test_empresta_livro_ja_devolvido(self):
        Emprestimo.objects.create(
            livro=self.livro,
            usuario="maria",
            email="maria@email.com",
            data_devolucao= "2026-02-04",

        )

        dados = {
            "livro": self.livro.id,
            "usuario": "joao",
            "email": "joao@email.com",
        }

        resposta = self.client.post("/emprestimos/", dados, format="json")

        self.assertEqual(resposta.status_code, status.HTTP_201_CREATED)