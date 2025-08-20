from django.shortcuts import render
from django.conf import settings
from django.core.mail import EmailMessage
from .forms import EmailForm

def send_email_view(request):
    success = None
    error = None

    if request.method == 'POST':
        form = EmailForm(request.POST, request.FILES)
        if form.is_valid():
            raw_recipients = form.cleaned_data['recipients']
            to_list = [email.strip() for email in raw_recipients.split(',') if email.strip()]
            subject = form.cleaned_data['subject']
            message = form.cleaned_data['message']
            attachment = request.FILES.get('attachment')

            try:
                email = EmailMessage(
                    subject=subject,
                    body=message,
                    from_email=settings.DEFAULT_FROM_EMAIL,
                    to=to_list
                )

                # Optional: HTML content
                email.content_subtype = "html"

                if attachment:
                    email.attach(attachment.name, attachment.read(), attachment.content_type)

                email.send()
                success = f"Email successfully sent to: {', '.join(to_list)} ✅"
            except Exception as e:
                error = f"Failed to send email: {e}"
        else:
            error = "Form invalid. Please check your input."
    else:
        form = EmailForm()

    return render(request, 'email_app/send_email.html', {'form': form, 'success': success, 'error': error})
