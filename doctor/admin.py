from django.contrib import admin
from .models import SpecializationModel,DesignationModel,AvailabletimeModel,DoctorModel,Reviewmodel

# Register your models here.
class SpecializationAdmin(admin.ModelAdmin):
      prepopulated_fields={
            'slug' : ('name',),
      }
admin.site.register(SpecializationModel,SpecializationAdmin)


class DesignationAdmin(admin.ModelAdmin):
      prepopulated_fields={
            'slug' : ('name',),
      }
admin.site.register(DesignationModel,DesignationAdmin)

admin.site.register(AvailabletimeModel)
admin.site.register(DoctorModel)
admin.site.register(Reviewmodel)
