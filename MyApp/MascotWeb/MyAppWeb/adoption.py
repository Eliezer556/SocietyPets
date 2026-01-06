from .models import Pet
from django.http import JsonResponse

class AdoptionPet():
    def get_adoption(self):
        pets = Pet.objects.filter(cantidad=1)
        return pets
     