from django.db import models

class Prescription(models.Model):
    created_at=models.DateTimeField(auto_now_add=True)
    patient=models.ForeignKey("patients.Patient",on_delete=models.CASCADE)
    medicine=models.ForeignKey("inventory.Medicine",on_delete=models.CASCADE)
    dosage=models.CharField(max_length=100)
    frequency=models.CharField(max_length=100)
    prescribed_date=models.DateField(auto_now_add=True)
    instructions=models.TextField(blank=True,null=True)

    def __str__(self):
        return f"Prescription for {self.patient} - {self.medicine}"
