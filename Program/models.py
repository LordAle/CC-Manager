from django.db import models

# Create your models here.

#Could be used to defines special logics, depending on needs
PROG_TYPE_CHOICE = ["Saison", "Parascolaire"]


class Prog(models.Model):
    #a prog is a collection of activities in a similar time frame, offered to the same clients
    name = models.CharField(max_length=512) #Human readable name
    prog_type = models.CharField(max_length=32, choices=PROG_TYPE_CHOICE)
    first_day = models.DateField() #The first day the activities start
    last_day_normal = models.DateField() #Last day with activities, if there is no cancellation
    last_day_reschedule = models.DateField() #Last day available for a reschedule


class DayOff(models.Model):
    #store date:Prog pair with days where all activities are cancelled
    prog = models.ForeignKey(Prog, on_delete=models.CASCADE)
    day = models.DateField()
    reason = models.CharField(max_length=512)


class Category(models.Model):
    #Catagories are the main classification of activities
    name = models.CharField(max_length=128)


class SubCategory(models.Model):
    #A secondary wat to classify activities, independant of main category
    name = models.CharField(max_length=128)

class ActivityTemplate():
    #An activity template contains all information that may be reused between two activities with different schedule
    name = models.CharField(max_length=512) #basic name, no specificity like day or season
    category = models.ForeignKey(Category)
