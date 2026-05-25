from django.db import models

class Student(models.Model):
    usn = models.CharField(max_length=20)
    name = models.CharField(max_length=50)
    code = models.CharField(max_length=10)
    cie = models.IntegerField()

    def __str__(self):
        return self.name