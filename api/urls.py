from django.urls import path
from .views import LivroListView, LivroDetailView,EmprestimoListView,EmprestimoDetailView   

urlpatterns = [
    path('livros/', LivroListView.as_view()),
    path('livros/<int:pk>/',LivroDetailView.as_view()),
    path('emprestimos/',EmprestimoListView.as_view()),
    path('emprestimos/<int:pk>/',EmprestimoDetailView.as_view()),
]