from django.urls import path
from . import views

app_name = 'ordenes'

urlpatterns = [
    path('', views.lista_evaluaciones, name='lista'),

    path('crear/', views.crear_evaluacion, name='crear'),

    path('editar/<int:pk>/', views.editar_evaluacion, name='editar'),

    path('eliminar/<int:pk>/', views.eliminar_evaluacion, name='eliminar'),
]
