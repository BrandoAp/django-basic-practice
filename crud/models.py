from django.db import models

# Create your models here.
class Clientes(models.Model):
    nombre = models.CharField(max_length=15)
    apellido = models.CharField(max_length=15)
    email = models.EmailField(unique=True)
    telefono = models.CharField(max_length=8, unique=True)

    GENERO = {
        ("M", "Masculino"),
        ("F", "Femenino"),
        ("Otro", "Otro"),
    }

    genero = models.CharField(max_length=10, choices=GENERO, default=None)

    def __str__(self):
        return f"{self.nombre} {self.apellido}"

class Departamento(models.Model):
    nombre = models.CharField(max_length=20)
    descripcion = models.TextField()

    def __str__(self):
        return f"{self.nombre}"

class Colaborador(models.Model):
    nombre = models.CharField(max_length=15)
    apellido = models.CharField(max_length=15)
    email = models.EmailField(unique=True)
    cliente_asociado = models.ForeignKey(Clientes, on_delete=models.CASCADE)
    depto = models.ForeignKey(Departamento, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.nombre} {self.apellido}" 
