from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect
from django.core.mail import send_mail
from django.conf import settings
from django.contrib import messages

# Homepage view
def home(request):
    if request.method == 'POST':
        # Handle newsletter subscription
        email = request.POST.get('email')
        if email:
            # Optionally, send a welcome email
            send_mail(
                subject='Welcome to CareJetty!',
                message='Thank you for subscribing to CareJetty. We will keep you updated!',
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[email],
                fail_silently=True,
            )
            messages.success(request, 'Subscription successful! Check your email.')
            return redirect('home')

    return render(request, 'core/home.html')

# About page view
def about(request):
    context = {
        'values': [
            "Compassion: Putting care first in everything we do.",
            "Integrity: Transparent and trustworthy service.",
            "Innovation: Improving healthcare with technology.",
        ],
        'mission': "To connect care users, providers, and carers in one seamless platform, improving healthcare access and quality.",
        'vision': "To become the most trusted digital healthcare ecosystem worldwide.",
    }
    return render(request, 'core/about.html', context)

# Contact page view
def contact(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        message = request.POST.get('message')
        if name and email and message:
            # Send contact email to admin
            send_mail(
                subject=f'Contact Form Submission from {name}',
                message=message,
                from_email=email,
                recipient_list=[settings.DEFAULT_FROM_EMAIL],
                fail_silently=True,
            )
            messages.success(request, 'Your message has been sent successfully!')
            return redirect('contact')

    return render(request, 'core/contact.html')
