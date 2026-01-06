from django.shortcuts import render, get_object_or_404
from .models import Pet, Adoption
from .adoption import AdoptionPet
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.http import HttpResponseRedirect
from django.contrib import messages 
from django.core.exceptions import ValidationError
from django.core.validators import validate_email
from .forms import PetForm
from django.contrib.auth.decorators import user_passes_test, login_required, user_passes_test
from django.core.mail import send_mail
from django.conf import settings

@login_required
def perfil_user(request):
    solicitudes = Adoption.objects.filter(user=request.user)

    return render(request, 'perfil_user.html', {'solicitudes':solicitudes})

def logout_user(request):

    logout(request)
    return HttpResponseRedirect('/')

def login_section(request):
    if request.method == 'POST':
        nombre = request.POST.get('nombre_usuario')
        contraseña = request.POST.get('contraseña')
        user = authenticate(request, username = nombre, password = contraseña)
        if user is not None:
            login(request, user)
            return HttpResponseRedirect('/')
        else:
            messages.error(request, "Sesion invalida, datos incorrectos.")
            
            return HttpResponseRedirect('/login')

    return render(request, '/layouts/index.html', {})

def loginuser(request):
    return render(request, 'login.html', {})
    
def register(request):
    pet = request.GET.get('flag', 0)

    return render(request, 'register.html', {'pet':pet})

def index(request):
    return render(request, 'layouts/index.html', {})

def is_staff(user):
    return user.is_staff

@user_passes_test(is_staff)
def manage_adoption(request):
    solicitudes = Adoption.objects.filter(status='pendiente')

    if request.method == 'POST':
        adoption_id = request.POST.get('adoption_id')
        action = request.POST.get('action')
        adoption = Adoption.objects.get(id=adoption_id)

        if action == 'aprobar':
            adoption.status = 'aprobada'
            adoption.pet.cantidad = 0  # La mascota ya no está disponible
            adoption.pet.save()

            # send_mail(
            #     'Tu solicitud de adopción ha sido aprobada',
            #     f'¡Felicidades! Tu solicitud para adoptar {adoption.pet.name} ha sido aprobada.',
            #     settings.EMAIL_HOST_USER,  # Remitente
            #     [adoption.user.email],  # Destinatario
            #     fail_silently=False,
            # )

        elif action == 'rechazar':
            adoption.status = 'rechazada'

            # send_mail(
            #     'Tu solicitud de adopción ha sido rechazada',
            #     f'Lamentablemente, tu solicitud para adoptar {adoption.pet.name} ha sido rechazada.',
            #     settings.EMAIL_HOST_USER,  # Remitente
            #     [adoption.user.email],  # Destinatario
            #     fail_silently=False,
            # )

        adoption.save()
        return HttpResponseRedirect('/manage_adoption')

    return render(request, 'manage_adoption.html', {'solicitudes': solicitudes})


@login_required
def adoption_pet(request):
    if request.method == 'POST':
        user = request.user
        id_Info = (request.POST.get('id_pet'))
        adoption_pet = Pet.objects.get(id=id_Info)

        razon_adopcion = request.POST.get('razon_adopcion')
        correo = request.POST.get('correo')
        telefono = request.POST.get('telefono')
        
        Adoption.objects.create(
            user=user, 
            pet=adoption_pet, 
            razon_adopcion=razon_adopcion,
            correo=correo,
            telefono=telefono,
            status='pendiente'
        )
            
        return HttpResponseRedirect('/')
    
    return render(request, 'adoption.html', {})

def adoption(request):
    if request.GET.get('flag', None):
        id_pet = int(request.GET.get('flag'))
        pet_Info = Pet.objects.get(id=id_pet)        

        return render(request, 'adoption.html', {'pet_Info':pet_Info})
    else :
        return render(request, 'adoption.html', {})

def is_superuser(user):
    return user.is_superuser

@user_passes_test(is_superuser)
def registrarMascota(request):
    if request.method == 'POST':
        form = PetForm(request.POST, request.FILES)  
        if form.is_valid():
            form.save()  
            print('MASCOTA REGISTRADA')
            return HttpResponseRedirect('/mascotas')  
    else:
        print('MASCOTA no REGISTRADA')
        form = PetForm()
    
    context = {'form': form}
    return render(request, 'registrarMascota.html', context)

def mascotas(request):
    instance_adoption = AdoptionPet()
    pets_data = instance_adoption.get_adoption()
    return render(request, 'mascotas.html', {'pets':pets_data})
    
def formacion(request):
    return render(request, 'formacion.html', {})

def estadisticas(request):
    return render(request, 'estadisticas.html', {})

def registerUser(request):

    if request.method == 'POST':
        name = request.POST.get('Nombre')
        apellido = request.POST.get('Apellido')
        nombre_usuario = request.POST.get('Nombre_usuario')
        correo = request.POST.get('Correo')
        contraseña = request.POST.get('Contraseña')
        confirmar_contraseña = request.POST.get('confirmar_Contraseña')
        id_pet = int(request.POST.get('id_pet'))
        

        # VALIDACION DEL FORMULARIO REGISTER

        if not name or not apellido or not nombre_usuario or not correo or not contraseña:
            messages.error(request, 'Todos los campos son obligatorios')
            return render(request, 'register.html')

        # CONTRASENA COINCIDE

        if contraseña != confirmar_contraseña:
            messages.error(request, "Las contraseñas no coinciden. Inténtalo de nuevo.")
            return render(request, 'register.html')
        
        # VALIDAR EMAIL

        try:
            validate_email(correo)
        except ValidationError:
            messages.error(request, "Por favor, introduce un correo valido.")
            return render(request, 'register.html')
        
        if User.objects.filter(username=nombre_usuario).exists():
            messages.error(request, "El nombre de usuario ya está en uso.")
            return render(request, 'register.html')
        
        if User.objects.filter(email=correo).exists():
            messages.error(request, "El correo electrónico ya está registrado.")
            return render(request, 'register.html')
        
        try:
            user = User.objects.create_user (
            first_name = name,
            last_name = apellido,
            username = nombre_usuario,
            email = correo,
            )

            user.set_password(contraseña)
            user.save()    

            login(request,user)
            # messages.success(request, "Registro exitoso. Bienvenido/a, " + user.first_name + "!")

            if id_pet == 0:
                return HttpResponseRedirect('/')
            else:
                return HttpResponseRedirect('/adoption/?flag=' + str(id_pet))

        except Exception as e:
            messages.error(request, f"Error al registrar el usuario: {e}")
            return render(request, 'register.html') 
        
    return render(request, 'register.html') 

    