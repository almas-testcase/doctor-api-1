from django.contrib import admin
from .models import ContactUsModel
# Register your models here.

class ContactUsModelAdmin(admin.ModelAdmin):
      list_display = ['name', 'phone', 'problem']

admin.site.register(ContactUsModel,ContactUsModelAdmin)