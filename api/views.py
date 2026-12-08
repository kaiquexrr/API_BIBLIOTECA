from .models import Livro,Emprestimo
from .serializers import LivroSerializer,EmprestimoSerializer
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.db.models import ProtectedError
from django.shortcuts import get_object_or_404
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
                {"detail": "Livro possui empréstimops vinculados e não pode ser apagado."}, status=status.HTTP_409_CONFLICT
            )
        return Response(status=status.HTTP_204_NO_CONTENT)            
        

class EmprestimoViewSet(viewsets.ModelViewSet):
    queryset = Emprestimo.objects.all()
    serializer_class = EmprestimoSerializer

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
        livro = get_object_or_404(Livro, pk=pk)
        serializer = LivroSerializer(livro)
        return Response(serializer.data)
    
    def put(self,request,pk):
        livro = get_object_or_404(Livro, pk=pk)
        serializer = LivroSerializer(livro, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


    def delete(self,request,pk):
        livro = get_object_or_404(Livro, pk=pk)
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
            emprestimo = get_object_or_404(Emprestimo, pk=pk)
            serializer = EmprestimoSerializer(emprestimo)
            return Response(serializer.data)

    def put(self,request,pk):
            emprestimo = get_object_or_404(Emprestimo, pk=pk)
            serializer = EmprestimoSerializer(emprestimo, data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
          
    def delete(self,request,pk):
        emprestimo = get_object_or_404(Emprestimo, pk=pk)
        emprestimo.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
