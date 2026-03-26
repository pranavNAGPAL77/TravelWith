from django.contrib import admin

from .models import Userdetails
@admin.register(Userdetails)
class UserdetailsAdmin(admin.ModelAdmin):
    list_display = ('user','sourcestation','destinationstation','train_no','journeystartdate','arrivaltime','destinationtime','journeyenddate','phone_no')
# Register your models here.
