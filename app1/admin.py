from django.contrib import admin
from app1.models import students

class std_admin(admin.ModelAdmin):
    list_display=['name','pin']
admin.site.register(students,std_admin)
