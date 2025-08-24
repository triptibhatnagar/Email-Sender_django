from django import forms

class EmailForm(forms.Form):
    recipients = forms.CharField(
        label="Recipient Emails (comma separated)",
        widget=forms.TextInput(attrs={'placeholder': 'email1@example.com, email2@example.com'})
    )
    subject = forms.CharField(max_length=100)
    message = forms.CharField(widget=forms.Textarea)
    attachment = forms.FileField(required=False)

    # Validate email format
    def clean_recipients(self):
        data = self.cleaned_data['recipients']
        emails = [email.strip() for email in data.split(',') if email.strip()]
        for email in emails:
            # Check syntax
            try:
                forms.EmailField().clean(email)
            except forms.ValidationError:
                raise forms.ValidationError(f"Invalid email format: {email}")
        return data