from django.contrib import admin
from django.urls import path, include
from . import views

urlpatterns = [
    path('login/', views.loginuser, name='login'),
    path('logout_user/', views.logout_user, name='logout'),
    path('register/', views.register, name='Register'),
    path('', views.index, name='Index'),
    path('adoption/', views.adoption, name='Adoption'),
    path('estadisticas/', views.estadisticas, name='estadisticas'),
    path('mascotas/', views.mascotas, name='Mascotas'),
    path('formacion/', views.formacion, name='formacion'),
    path('registeruser/', views.registerUser, name='RegisterUser'),
    path('login_section/', views.login_section, name ='loginSection'),
    path('perfil/', views.perfil_user, name='perfil'),
    path('adoption_pet/', views.adoption_pet, name='adoption_pet'),
    path('registrarMascota/', views.registrarMascota, name='registrarMascota'),
    path('manage_adoption/', views.manage_adoption, name='manage_adoption'),
]



