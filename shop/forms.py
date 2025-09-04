from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import Order, ContactQuery

class CustomUserCreationForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        fields = UserCreationForm.Meta.fields + ('email',)

class OrderForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = ['product', 'quantity']
        widgets = {
            'product': forms.Select(attrs={'class': 'w-full px-4 py-2 border rounded-md'}),
            'quantity': forms.NumberInput(attrs={'class': 'w-full px-4 py-2 border rounded-md'}),
        }

class ContactForm(forms.ModelForm):
    class Meta:
        model = ContactQuery
        fields = ['name', 'email', 'message']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'w-full px-4 py-2 border rounded-md'}),
            'email': forms.EmailInput(attrs={'class': 'w-full px-4 py-2 border rounded-md'}),
            'message': forms.Textarea(attrs={'class': 'w-full px-4 py-2 border rounded-md', 'rows': 4}),
        }