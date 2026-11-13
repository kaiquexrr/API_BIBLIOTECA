from django.db import models

# Create your models here.
class Livro(models.Model):
    titulo = models.CharField(max_length=100)
    autor = models.CharField(max_length=100)
    descricao = models.TextField()
    data_publicacao = models.DateField()
    editora = models.CharField(max_length=50)


    def __str__(self):
        return f'{self.titulo}, Criado por { self.autor}'




class Emprestimo(models.Model):
    livro = models.ForeignKey(Livro, on_delete=models.PROTECT)
    usuario = models.CharField(max_length=100)
    email = models.EmailField()
    data_emprestimo = models.DateField()
    data_devolucao = models.DateField(null=True,blank=True)


    def __str__(self):
        return f'Emprestimo de {self.livro} efetuado com sucesso pelo usuario {self.usuario}'