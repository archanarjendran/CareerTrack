
from django import forms
from django.contrib.auth.models import User
from .models import JobApplication


class JobApplicationForm(forms.ModelForm):

    class Meta:
        model = JobApplication
        exclude = ['user', 'created_at']

        widgets = {
            'application_date': forms.DateInput(
                attrs={'type': 'date'}
            ),
            'interview_date': forms.DateInput(
                attrs={'type': 'date'}
            ),
            'follow_up_date': forms.DateInput(
                attrs={'type': 'date'}
            ),
            'job_description': forms.Textarea(
                attrs={'rows': 4}
            ),
            'notes': forms.Textarea(
                attrs={'rows': 3}
            ),
        }


class RegisterForm(forms.ModelForm):

    username = forms.CharField(max_length=30)
    password = forms.CharField(widget=forms.PasswordInput)
    confirm_password = forms.CharField(widget=forms.PasswordInput)

    class Meta:
        model = User
        fields = ['username', 'password']

    def clean(self):
        cleaned_data = super().clean()

        if cleaned_data.get('password') != cleaned_data.get('confirm_password'):
            raise forms.ValidationError("Passwords do not match.")

        return cleaned_data

    def save(self, commit=True):
        user = super().save(commit=False)
        user.set_password(self.cleaned_data['password'])

        if commit:
            user.save()

        return user
