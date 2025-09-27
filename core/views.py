# core/views.py
from django.shortcuts import render, redirect
from django.urls import reverse
from django.contrib import messages
from django.conf import settings
from django.core.mail import send_mail, EmailMessage
from django.core.exceptions import ValidationError
from django.core.validators import validate_email
from .models import NewsletterSubscriber
from blog.models import BlogPost

def home(request):
    if request.method == 'POST':
        email = (request.POST.get('email') or '').strip().lower()

        if not email:
            messages.error(request, "Please enter your email.")
            return redirect(f"{reverse('core:home')}#waitlist")

        try:
            validate_email(email)
        except ValidationError:
            messages.error(request, "Please enter a valid email address.")
            return redirect(f"{reverse('core:home')}#waitlist")

        # Save to DB (create or reactivate)
        subscriber, created = NewsletterSubscriber.objects.get_or_create(
            email=email,
            defaults={"is_active": True},
        ) 
        if created:
            # New subscription
            msg_text = "Subscription successful! Check your email."
        elif not subscriber.is_active:
            subscriber.is_active = True
            subscriber.save(update_fields=["is_active"])
            msg_text = "Welcome back, your subscription is active again!"
        else:
            # Already subscribed
            messages.info(request, "This email is already subscribed.")
            return redirect('core:home')

        # Try sending the email
        try:
            send_mail(
                subject='Welcome to CareJetty!',
                message=(
                    "Welcome to CareJetty! 🌿\n\n"
                    "Thanks for joining our community of carers and care seekers.\n"
                    "You’re now on our early access list—we’ll be in touch soon.\n\n"
                    "— The CareJetty Team"
                ),
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[email],
                fail_silently=False,
            )
            messages.success(request, "Subscription successful! Check your email.")
        except Exception:
            messages.warning(request, "You're subscribed, but we couldn’t send the email right now.")

        return redirect(('core:home'))

    # GET request → render page
    recent_blogs = BlogPost.objects.filter(is_published=True).order_by('-created_at')[:6]
    return render(request, 'core/home.html', {'recent_blogs': recent_blogs})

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
        name    = (request.POST.get('name') or '').strip()
        email   = (request.POST.get('email') or '').strip()
        subject = (request.POST.get('subject') or '').strip()
        msg     = (request.POST.get('message') or '').strip()

        # Basic validation
        if not (name and email and subject and msg):
            messages.error(request, "Please fill in your name, email, subject, and message.")
            return redirect(reverse('core:contact') + '#contact-form')

        try:
            validate_email(email)
        except ValidationError:
            messages.error(request, "Please enter a valid email address.")
            return redirect(reverse('core:contact') + '#contact-form')

        # Build and send email
        body = f"Name: {name}\nEmail: {email}\nSubject: {subject}\n\nMessage:\n{msg}"
        em = EmailMessage(
            subject=f"Contact Form: {subject}",
            body=body,
            from_email=settings.DEFAULT_FROM_EMAIL,   # e.g. info@carejetty.co.uk
            to=[settings.DEFAULT_FROM_EMAIL],         # your inbox
            reply_to=[email],                         # Reply goes to the user
        )

        try:
            em.send(fail_silently=False)
            messages.success(request, "Your message has been sent successfully!")
        except Exception:
            messages.error(request, "We couldn't send your message right now. Please try again later.")

        return redirect(reverse('core:contact') + '#contact-form')

    return render(request, 'core/contact.html')


#404

def page_not_found_view(request, exception):
    """
    Custom 404 handler that passes a clean message to the template.
    Works when DEBUG=False.
    """
    # Human-friendly reason text (often empty for resolver 404s)
    reason = (str(exception) or "").strip()
    if not reason:
        reason = "The page you requested could not be found."

    context = {
        "status_code": 404,
        "path": request.get_full_path(),
        "reason": reason,
        "method": request.method,
    }
    return render(request, "core/404.html", context=context, status=404)



def faq(request):
    return render(request, "core/faq.html")