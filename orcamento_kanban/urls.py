from django.urls import path
from . import views

urlpatterns = [
    path('', views.kanban_view, name='kanban_home'),
    path('api/orcamentos/', views.api_orcamentos, name='api_orcamentos'),
    path('api/orcamentos/<int:orcamento_id>/', views.api_orcamento_detalhe, name='api_orcamento_detalhe'),
]
