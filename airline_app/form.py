from django import forms
from .models import *


class Contact_Form(forms.ModelForm):
    class Meta:
        model = Contact_FormData
        fields = '__all__'


class Service_Post_Form(forms.ModelForm):
    class Meta:
        model = Service_Post_FormData
        fields = '__all__'
