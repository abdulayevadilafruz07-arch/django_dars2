from django.db import models

# Create your models here.

class Phone(models.Model):
    brand = models.CharField(max_length=200)
    model = models.CharField(max_length=200)
    release_year = models.IntegerField()
    color = models.CharField(max_length=200)
    storage=models.IntegerField()
    ram=models.IntegerField()
    screen_size = models.IntegerField()
    battery_capacity = models.IntegerField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    is_available = models.BooleanField(default=False)

    def __str__(self):
        return f'{self.brand} , {self.model}'
