from django.db import models

class Student(models.Model):
    ACTIVITY_CHOICES = [
        ('skate', 'Skate'),
        ('badminton', 'Badminton'),
        ('gymnastics', 'Gymnastics'),
        ('cricket', 'Cricket'),
        ('none', 'None'),
    ]

    name = models.CharField(max_length=100)
    father_name = models.CharField(max_length=100)
    grade = models.CharField(max_length=10)
    roll_no = models.IntegerField(unique=True)
    activity = models.CharField(max_length=20, choices=ACTIVITY_CHOICES, default='none')
    fees_deposited = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.name} ({self.roll_no})"
