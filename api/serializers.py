from rest_framework import serializers
from .models import Livro, Emprestimo

class LivroSerializer(serializers.ModelSerializer):
    class Meta:
        model = Livro
        fields = (['id','titulo','autor','descricao','data_publicacao','editora'])


class EmprestimoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Emprestimo
        fields = (['id','livro','usuario','email','data_emprestimo','data_devolucao'])