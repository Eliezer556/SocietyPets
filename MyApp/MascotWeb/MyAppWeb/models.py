from django.db import models
from django.contrib.auth.models import User
# Create your models here.


class Pet(models.Model):

    SEXO_CHOICES = [
        ('M', 'Macho'),
        ('H', 'Hembra'),
    ]

    name = models.CharField(max_length=50)
    raza = models.CharField(max_length=50)
    sexo = models.CharField(max_length=1, choices=SEXO_CHOICES)
    cantidad = models.IntegerField()
    edad = models.IntegerField()
    img = models.ImageField(upload_to='mascotas', null=True, blank=True)
    description = models.TextField(max_length=200)

    def __str__(self):
        return self.name
    
class Adoption(models.Model):

    STATUS_CHOICES = [
        ('pendiente', 'Pendiente'),
        ('aprobada', 'Aprobada'),
        ('rechazada', 'Rechazada'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    pet = models.ForeignKey('Pet', on_delete=models.CASCADE)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='pendiente')
    razon_adopcion = models.TextField(max_length=500, default='No especificada')
    correo = models.EmailField(default='X')
    telefono = models.CharField(max_length=15, default='no especficado')
    date = models.DateTimeField(null=True, blank=True)


    