from django.contrib import admin
from .models import Employee, User, Department

@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)
    ordering = ('name',)
    
    fieldsets = (
        ('Department Information', {
            'fields': ('name',)
        }),
    )

@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = ('employee_id', 'first_name', 'last_name', 'department', 'position', 'company', 'get_formatted_date_hired')
    list_filter = ('department', 'company', 'date_hired')
    search_fields = ('first_name', 'last_name', 'employee_id', 'employee_email')
    ordering = ('last_name', 'first_name')
    readonly_fields = ('date_hired',)
    
    def get_formatted_date_hired(self, obj):
        return obj.get_formatted_date_hired()
    get_formatted_date_hired.short_description = 'Date Hired'
    
    fieldsets = (
        ('Personal Information', {
            'fields': ('first_name', 'last_name', 'middle_name', 'employee_email')
        }),
        ('Employment Details', {
            'fields': ('employee_id', 'company', 'department', 'position', 'manager_name')
        }),
        ('Dates & Schedule', {
            'fields': ('date_of_employment', 'date_hired', 'schedule_time')
        }),
    )

@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ('username', 'employee')
    search_fields = ('username', 'employee__first_name', 'employee__last_name', 'employee__employee_id')
    ordering = ('username',)
    
    fieldsets = (
        ('User Account Information', {
            'fields': ('username', 'employee', 'password')
        }),
    )
