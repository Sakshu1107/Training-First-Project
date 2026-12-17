from django.forms import ModelForm
from .models import Employee

class EmployeForm(ModelForm):
    class meta:
        model = Employee

        fields = [
            'name',
            'email',
            'department',
            'salary'
        ]