from django.urls import path
from .views import LivroListView, LivroDetailView

urlpatterns = [
    path('livros/', LivroListView.as_view()),
    path('livros/<int:pk>/',LivroDetailView.as_view()),
]