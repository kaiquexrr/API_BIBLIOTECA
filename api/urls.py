from rest_framework.routers  import DefaultRouter
from .views import LivroViewSet, EmprestimoViewSet

router = DefaultRouter()
router.register('livros', LivroViewSet)
router.register('emprestimos', EmprestimoViewSet)


urlpatterns = router.urls