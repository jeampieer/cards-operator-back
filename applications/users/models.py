# django
from django.contrib.auth.models import AbstractBaseUser, PermissionsMixin
from django.db import models
import uuid
# manager
from applications.users.managers.user import UserManager
from applications.utils.custom_managers import ApplicationsManager

# local
from applications.utils.models import TimeStampModel

def logo_path(instance, filename):
    """Genera ruta para el archivo"""
    ext = filename.split('.')[-1]
    name = instance.name
    filename = f'{uuid.uuid4()}.{ext}'

    return f'logo/{name}/{filename}'

class Company(TimeStampModel):
    name = models.CharField("nombre", max_length=128)
    ruc = models.CharField("ruc", max_length=32, null=True, blank=True)  
    short_name = models.CharField("nombre corto", max_length=128, null=True, blank=True)
    logo = models.FileField("logo", upload_to=logo_path, blank=True, null=True)
    
    state = models.BooleanField(default=True)

    class Meta:
        verbose_name = "Empresa"
        verbose_name_plural = 'Empresas'

    def __str__(self):
        return self.name

class Area(TimeStampModel):
    name = models.CharField("nombre", max_length=128)    
    state = models.BooleanField(default=True)

    class Meta:
        verbose_name = "Área"
        verbose_name_plural = 'Áreas'

    def __str__(self):
        return self.name
    
class Guard(TimeStampModel):
    name = models.CharField("nombre", max_length=128)    
    state = models.BooleanField(default=True)

    class Meta:
        verbose_name = "Guardia"
        verbose_name_plural = 'Guardias'

    def __str__(self):
        return self.name

class User(AbstractBaseUser, PermissionsMixin, TimeStampModel):
    """ Modelo para la creacion de usuarios """

    class Role(models.TextChoices):
        ADMIN = 'ADMIN', 'Admin'
        DRIVER = 'DRIVER', 'Conductor'
        STAFF = 'STAFF', 'Staff'
        WORKER = 'WORKER', 'Trabajador'
        SUPERVISOR = 'SUPERVISOR', 'Supervisor'

    username = models.CharField('username', max_length=30, unique=True)
    email = models.EmailField('correo electronico', blank=True, null=True)
    dni = models.CharField('dni', max_length=12, blank=True, null=True, unique=True)
    first_name = models.CharField('nombres', max_length=70, blank=True, null=True)
    last_name = models.CharField('apellido paterno', max_length=70, blank=True, null=True)
    middle_name = models.CharField('apellido materno', max_length=70, blank=True, null=True)
    avatar = models.ImageField(upload_to='users', blank=True, null=True)
    phone = models.CharField('telefono', max_length=50, blank=True, null=True)
    address = models.CharField('direccion', max_length=250, blank=True, null=True)
    role = models.CharField(max_length=30, choices=Role.choices, default=Role.WORKER)
    area = models.ForeignKey(Area, on_delete=models.PROTECT, null=True, blank=True)
    guard = models.ForeignKey(Guard, on_delete=models.PROTECT, null=True, blank=True)
    company = models.ForeignKey(Company, on_delete=models.PROTECT, null=True, blank=True)
    position = models.CharField("puesto", max_length=124, blank=True, null=True)

    # Managers
    objects = UserManager()
    object = ApplicationsManager()
    
    is_staff = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    
    state = models.BooleanField(default=True)

    USERNAME_FIELD = 'username'
    REQUIRED_FIELDS = ['email']

    def __str__(self):
        return self.username

    def get_short_name(self):
        return self.username

    def get_full_name(self):
        return "%s" % self.username

class Sponsor(TimeStampModel):
    area = models.ForeignKey(
        Area,
        verbose_name='area',
        on_delete=models.CASCADE,
    )
    user = models.ForeignKey(
        User,
        verbose_name='usuario',
        on_delete=models.CASCADE,
    )
    state = models.BooleanField(default=True)

    class Meta:
        verbose_name = 'Sponsor'
        verbose_name_plural = 'Sponsors'
        unique_together = ('area', 'user',)

    def __str__(self) -> str:
        return str(self.id) + '-' + self.user.first_name + '-' + self.area.name
    


class OperatorSupervisor(TimeStampModel):
    operator = models.ForeignKey(
        User,
        verbose_name='operator',
        on_delete=models.CASCADE,
        related_name='supervised_operators'
    )
    supervisor = models.ForeignKey(
        User,
        verbose_name='supervisor',
        on_delete=models.CASCADE,
        related_name='supervised_supervisors'
    )
    state = models.BooleanField(default=True)

    class Meta:
        verbose_name = 'OperatorSupervisor'
        verbose_name_plural = 'OperatorSupervisors'

    def __str__(self) -> str:
        return str(self.id) + '-' + self.operator.first_name + '-' + self.supervisor.first_name


