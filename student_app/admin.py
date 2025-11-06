from django.contrib import admin
from .models import Student

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('name', 'father_name', 'grade', 'roll_no', 'activity', 'fees_deposited')
    list_filter = ('activity', 'fees_deposited', 'grade')
    search_fields = ('name', 'father_name', 'roll_no')
