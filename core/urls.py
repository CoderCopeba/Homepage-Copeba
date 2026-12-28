from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('creditos/', views.creditos, name='creditos'),
    path('ahorro/', views.ahorro, name='ahorro'),
    path('agencias/', views.agencias, name='agencias'),
    path('visa/', views.visa, name='visa'),
    path('quienes-somos/', views.nosotros, name='nosotros'),
    path('asociate/', views.asociate, name='asociate'),
    path('sin-conexion/', views.sin_conexion, name='sin_conexion'),
    path('sw.js', views.service_worker, name='sw'),
]
