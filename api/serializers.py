from rest_framework import serializers
from .models import Livro, Emprestimo

class LivroSerializer(serializers.ModelSerializer):
    class Meta:
        model = Livro
        fields = (['id','titulo','autor','descricao','data_publicacao','editora'])


class EmprestimoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Emprestimo
        fields = ['id','livro','usuario','email','data_emprestimo','data_devolucao']


    def validate(self,data):
        livro = data['livro']
        em_aberto = Emprestimo.objects.filter(livro=livro, data_devolucao__isnull=True
        )

        if self.instance:
            em_aberto = em_aberto.exclude(pk=self.instance.pk)

        if em_aberto.exists():
            raise serializers.ValidationError('O livro selecionado ja está emprestado.')
        return data 