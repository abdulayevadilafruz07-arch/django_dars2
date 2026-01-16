from django.db import models

# Create your models here.

class Car(models.Model):
    FUEL_CHOICES = [
        ('benzin', 'Benzin'),
        ('dizel', 'Dizel'),
        ('elektr', 'Elektr'),
        ('gibrid', 'Gibrid'),
    ]


    brand = models.CharField(max_length=100)
    model = models.CharField(max_length=100)
    year = models.IntegerField()
    price = models.DecimalField(max_digits=12, decimal_places=2)
    color = models.CharField(max_length=50)
    mileage = models.IntegerField(help_text="Yurgan masofa (km)")
    fuel_type = models.CharField(max_length=20, choices=FUEL_CHOICES)
    transmission = models.CharField(max_length=50)
    engine_capacity = models.DecimalField(max_digits=3, decimal_places=1, help_text="Dvigatel hajmi (litr)")
    vin_code = models.CharField(max_length=17, unique=True, blank=True, null=True)
    description = models.TextField(blank=True, null=True)
    is_active = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.brand} {self.model} ({self.year})"


class Mijoz(models.Model):
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    phone = models.CharField(max_length=20)
    email = models.EmailField(unique=True, blank=True, null=True)
    passport_seria = models.CharField(max_length=9)
    address = models.TextField()
    city = models.CharField(max_length=50)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name} - {self.phone}"
