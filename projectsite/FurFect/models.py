from django.db import models
from django.contrib.auth.models import User

class Pet(models.Model):

    PET_TYPES = [
        ('Dog', 'Dog'),
        ('Cat', 'Cat'),
    ]

    GENDER_CHOICES = [
        ('Male', 'Male'),
        ('Female', 'Female'),
    ]

    STATUS_CHOICES = [
        ('Available', 'Available'),
        ('Pending', 'Pending'),
        ('Adopted', 'Adopted'),
    ]

    owner = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='pets'
    )

    pet_type = models.CharField(
        max_length=10,
        choices=PET_TYPES
    )

    name = models.CharField(max_length=100)

    breed = models.CharField(max_length=100)

    age = models.PositiveIntegerField(
        help_text="Age in months"
    )

    gender = models.CharField(
        max_length=10,
        choices=GENDER_CHOICES
    )

    description = models.TextField()

    image = models.ImageField(
        upload_to='pets/'
    )

    location = models.CharField(max_length=100)

    vaccinated = models.BooleanField(default=False)

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='Available'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name