from django.contrib import admin
from .models import Emp
from .models import Users

# Register your models here.
admin.site.register(Emp)
admin.site.register(Users)