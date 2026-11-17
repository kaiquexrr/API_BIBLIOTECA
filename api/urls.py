from django.urls import path
from .views import LivroListView

urlpatterns = [
    path('livros/', LivroListView.as_view()),
]