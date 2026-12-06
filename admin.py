from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Short,Channel

admin.site.register(Channel)
admin.site.register(Short)