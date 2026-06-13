from django import forms

class employeeform(forms.Form):
    name= forms.CharField()
    salary=forms.CharField()
    age=forms.IntegerField()
    