from django.contrib import admin
from .models import CustomerModel , OrderlistModel
# Register your models here.
class CustomerAdmin(admin.ModelAdmin):
    list_display = ('name','sex','address','mobile','mail')
admin.site.register(CustomerModel,CustomerAdmin)
admin.site.register(OrderlistModel)