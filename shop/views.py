

# Create your views here.
from django.shortcuts import render, redirect
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView
from django.core.mail import send_mail
from django.template.loader import render_to_string
from django.utils.html import strip_tags
from django.conf import settings
from .models import Product, Order
from .forms import CustomUserCreationForm, OrderForm, ContactForm



def signup_view(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('index')
    else:
        form = CustomUserCreationForm()
    return render(request, 'signup.html', {'form': form})

class UserLoginView(LoginView):
    template_name = 'login.html'
    redirect_authenticated_user = True

def index_view(request):
    products = Product.objects.all()
    form = OrderForm()
    return render(request, 'index.html', {'products': products, 'form': form})

@login_required
def place_order_view(request):
    if request.method == 'POST':
        form = OrderForm(request.POST)
        if form.is_valid():
            order = form.save(commit=False)
            order.user = request.user
            order.total_amount = order.product.price * order.quantity
            order.save()
            
            subject = 'Order Confirmation'
            html_message = render_to_string('order_confirmation.html', {'order': order})
            plain_message = strip_tags(html_message)
            from_email = settings.EMAIL_HOST_USER
            to_email = order.user.email
            
            send_mail(subject, plain_message, from_email, [to_email], html_message=html_message, fail_silently=False)
            
            return render(request, 'order_confirmation.html', {'order': order})
    else:
        return redirect('index')

def contact_view(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            contact_query = form.save()
            
            subject = 'New Customer Query'
            message = f'Name: {contact_query.name}\nEmail: {contact_query.email}\n\nMessage:\n{contact_query.message}'
            admin_email = 'admin_email@example.com'
            send_mail(
                subject,
                message,
                settings.EMAIL_HOST_USER,
                [admin_email],
                fail_silently=False,
            )
            return redirect('index')
    else:
        form = ContactForm()
    return render(request, 'contact_form.html', {'form': form})