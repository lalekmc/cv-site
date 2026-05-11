from django.shortcuts import render, redirect
from django.contrib import messages
from .models import ContactMessage


def contact(request):
    profile = None
    try:
        from apps.portfolio.models import Profile
        profile = Profile.objects.filter(is_active=True).first()
    except Exception:
        pass

    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        email = request.POST.get('email', '').strip()
        subject = request.POST.get('subject', '').strip()
        message = request.POST.get('message', '').strip()

        if name and email and subject and message:
            ContactMessage.objects.create(
                name=name, email=email, subject=subject, message=message
            )
            messages.success(request, 'Mesajınız iletildi, teşekkürler!')
        else:
            messages.error(request, 'Lütfen tüm alanları doldurun.')

        return redirect('contact')

    return render(request, 'contact.html', {'profile': profile})
