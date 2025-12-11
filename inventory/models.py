from django.db import models

class Medicine(models.Model):
    name=models.CharField(max_length=100)
    code=models.CharField(max_length=50,unique=True)
    description=models.TextField(blank=True,null=True)
    quantity=models.PositiveIntegerField()
    price=models.DecimalField(max_digits=10,decimal_places=2)
    expiry_date=models.DateField()

    def __str__(self):
        return f"{self.name} ({self.code})"
