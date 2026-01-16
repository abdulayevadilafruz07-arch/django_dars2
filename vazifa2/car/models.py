from django.db import models

# Create your models here.

class Car(models.Model):
    brand = models.CharField(max_length=100)
    model = models.CharField(max_length=100)
    year = models.IntegerField()
    color = models.CharField(max_length=100)
    body_type = models.CharField(max_length=100)
    fuel_type = models.CharField(max_length=100)
    transmission = models.CharField(max_length=100)
    mileage = models.IntegerField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.brand} {self.model}"

class Motor(models.Model):
    engine_type = models.CharField(max_length=100)
    engine_volume = models.IntegerField()
    horse_power = models.IntegerField()
    torque = models.IntegerField()
    cylinders = models.IntegerField()
    fuel_consumption = models.IntegerField()
    emission_standard = models.CharField(max_length=100)
    engine_number=models.CharField(max_length=100)
    production_country=models.CharField(max_length=100)
    price=models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"{self.engine_type} - {self.horse_power} HP"

