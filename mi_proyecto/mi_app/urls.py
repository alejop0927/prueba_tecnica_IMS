from django.urls import path
from . import views

urlpatterns = [
    path('', views.login_view, name='login'),
    path('register/', views.register_view, name='register'),
    path('dashboard/', views.dashboard_view, name='dashboard'),
    path('logout/', views.logout_view, name='logout'),


    path('prestamos/', views.prestamos_view, name='prestamos'),

  
    path('finalizar_prestamo/<str:cedula_usuario>/', views.finalizar_prestamo_view, name='finalizar_prestamo'),
]
