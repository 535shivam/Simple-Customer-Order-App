from django import forms
from .models import CustomerModel , OrderlistModel

class CustomerForm(forms.ModelForm):
    class Meta:
        model = CustomerModel
        fields = ['name','sex','mobile','address','mail']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'sex': forms.Select(attrs={'class': 'form-select'}),
            'mobile': forms.TextInput(attrs={'class': 'form-control'}),
            'address': forms.TextInput(attrs={'class': 'form-control'}),
            'mail': forms.EmailInput(attrs={'class': 'form-control'}),
        }


#for Order
class OrderForm(forms.ModelForm):
    class Meta:
        model = OrderlistModel
        fields = ['name', 'price', 'quantity', 'orderDate', 'total']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'price': forms.TextInput(attrs={'class': 'form-control'}),
            'quantity': forms.TextInput(attrs={'class': 'form-control'}),
            'orderDate': forms.DateTimeInput(attrs={
                'class': 'form-control',
                'type': 'datetime-local'  # optional: for HTML5 date+time picker
            }),
            'total': forms.TextInput(attrs={'class': 'form-control'}),
        }
