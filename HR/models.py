from django.db import models
from django.core.validators import MinLengthValidator, validate_email

class Adress(models.Model):
    #Street adress
    door_number = models.CharField(max_length=16)
    street_name = models.CharField(max_length=125)
    postal_code = models.CharField(max_length=6, validators=[MinLengthValidator(6)])
    city = models.CharField(max_length=128)

    def __Str__(self):
        return self.door_number + " " + self.street_name


class Person(models.Model):
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    birth_date = models.DateField()
    adress = models.ForeignKey(Adress, on_delete=models.CASCADE)
    phone1 = models.CharField(max_length=16)
    phone2 = models.CharField(max_length=16, blank=True, default="")
    email1 = models.CharField(max_length=128)
    email2 = models.CharField(max_length=128, blank=True, default="")

    def __Str__(self):
        return f"{self.first_name} {self.last_name}"


class Employee(models.Model):
    person = models.OneToOneField(Person, on_delete=models.CASCADE)
    hired_date = models.DateField()

    def __Str__(self):
        return self.person.__Str__()


class JobType(models.Model):
    name = models.CharField(max_length=256)

    def __Str__(self):
        return self.name


class JobTag(models.Model):
    name = models.CharField(max_length=256)

    def __Str__(self):
        return self.name


class Job(models.Model):
    type = models.ForeignKey(JobType, on_delete=models.CASCADE)
    tags = models.ManyToManyField(JobTag)

    def __Str__(self):
        return self.name


class WorkShift(models.Model):
    job = models.ForeignKey(Job, on_delete=models.CASCADE)
    start_time = models.DateTimeField()
    end_time = models.DateTimeField()
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE)


