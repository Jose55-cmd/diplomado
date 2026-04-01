# models.py
from django.db import models

class Inscripcion(models.Model):
    # Usamos la cédula como clave primaria (PK)
    cedula = models.CharField(max_length=20, primary_key=True)
    nombres = models.CharField(max_length=30)
    apellidos = models.CharField(max_length=30)
    fecha_nacimiento = models.DateField()
    profesion = models.CharField(max_length=25)
    direccion = models.CharField(max_length=100)
    correo = models.EmailField()
    telefono = models.CharField(max_length=11)
    
    # Manejo de la foto
    foto = models.ImageField(upload_to='fotos_alumnos/')
    
    # Datos de pago
    monto = models.DecimalField(max_digits=10, decimal_places=2)
    referencia = models.CharField(max_length=12, unique=True)
    banco = models.CharField(max_length=50)
    
    fecha_registro = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.cedula} - {self.nombres} {self.apellidos}"