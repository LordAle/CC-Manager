from django.contrib import admin

from .models import *

class HRAdmin(admin.ModelAdmin):
    pass #to add a custom interface eventually

admin.site.register(Adress)
admin.site.register(Person)
admin.site.register(Employee)
admin.site.register(JobType)
admin.site.register(JobTag)
admin.site.register(Job)
admin.site.register(WorkShift)
