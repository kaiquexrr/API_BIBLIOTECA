from .models import Livro,Emprestimo
from .serializers import LivroSerializer,EmprestimoSerializer
from rest_framework.response import Response
from rest_framework import status
from django.db.models import ProtectedError
from rest_framework import viewsets
# Create your views here.

class LivroViewSet(viewsets.ModelViewSet):
    queryset = Livro.objects.all()
    serializer_class = LivroSerializer

    def destroy(self, request, *args, **kwargs):
        livro = self.get_object()
        try:
            livro.delete()
        except ProtectedError:
            return Response(
                {"detail": "Livro possui empréstimos vinculados e não pode ser apagado."}, status=status.HTTP_409_CONFLICT
            )
        return Response(status=status.HTTP_204_NO_CONTENT)            
        

class EmprestimoViewSet(viewsets.ModelViewSet):
    queryset = Emprestimo.objects.all()
    serializer_class = EmprestimoSerializer
