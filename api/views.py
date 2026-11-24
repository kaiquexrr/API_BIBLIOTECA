from .models import Livro,Emprestimo
from .serializers import LivroSerializer,EmprestimoSerializer
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.db.models import ProtectedError
# Create your views here.

class LivroListView(APIView):
    def get(self, request):
        livros = Livro.objects.all()
        serializer = LivroSerializer(livros, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = LivroSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors , status=status.HTTP_400_BAD_REQUEST)


class LivroDetailView(APIView):
    def get(self,request,pk):
        try:
            livro= Livro.objects.get(pk=pk)
        except Livro.DoesNotExist:
            return Response(status=status.HTTP_404_NOT_FOUND)
        serializer = LivroSerializer(livro)
        return Response(serializer.data)

    def put(self,request,pk):
        try:
            livro = Livro.objects.get(pk=pk)
        except Livro.DoesNotExist:
            return Response(status=status.HTTP_404_NOT_FOUND)
        serializer = LivroSerializer(livro,data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


    def delete(self,request,pk):
        try:
            livro = Livro.objects.get(pk=pk)
        except Livro.DoesNotExist:
            return Response(status=status.HTTP_404_NOT_FOUND)
        try:
            livro.delete()
        except ProtectedError:
            return Response({"detail": "Livro possui empréstimos vinculados e não pode ser apagado."},
            status=status.HTTP_409_CONFLICT)
        
        return Response(status=status.HTTP_204_NO_CONTENT)




class EmprestimoListView(APIView):

    def get(self,request):
        emprestimos = Emprestimo.objects.all()
        serializer = EmprestimoSerializer(emprestimos, many=True)
        return Response(serializer.data)

    def post(self,request):
        serializer = EmprestimoSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=status.HTTP_201_CREATED)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
        

class EmprestimoDetailView(APIView):

    def get(self,request,pk):
        try:
            emprestimo = Emprestimo.objects.get(pk=pk)
        except Emprestimo.DoesNotExist:
            return Response(status=status.HTTP_404_NOT_FOUND)
        serializer = EmprestimoSerializer(emprestimo)
        return Response(serializer.data)


    def put(self,request,pk):
        try: 
            emprestimo = Emprestimo.objects.get(pk=pk)
        except Emprestimo.DoesNotExist:
            return Response(status=status.HTTP_404_NOT_FOUND)
        serializer = EmprestimoSerializer(emprestimo,data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
            

    def delete(self,request,pk):
        try:
            emprestimo = Emprestimo.objects.get(pk=pk)
        except Emprestimo.DoesNotExist:
            return Response(status=status.HTTP_404_NOT_FOUND)
        emprestimo.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
