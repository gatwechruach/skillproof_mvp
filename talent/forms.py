from django import forms
from .models import CandidateProfile

class CandidateProfileForm(forms.ModelForm):
    class Meta:
        model = CandidateProfile
        fields = [
            "name", "email", "target_role", "skills", "experience",
            "has_documents", "portfolio_url", "challenge_answer",
        ]
        widgets = {
            "name": forms.TextInput(attrs={"placeholder": "e.g. Amina (demo candidate)"}),
            "email": forms.EmailInput(attrs={"placeholder": "Optional"}),
            "target_role": forms.TextInput(attrs={"placeholder": "Junior Web Developer"}),
            "skills": forms.TextInput(attrs={"placeholder": "HTML, CSS, Python, teamwork"}),
            "experience": forms.Textarea(attrs={"rows": 3, "placeholder": "Describe projects, work, or self-learning."}),
            "portfolio_url": forms.URLInput(attrs={"placeholder": "https://... (optional)"}),
            "challenge_answer": forms.Textarea(attrs={
                "rows": 5,
                "placeholder": "Demo task: Explain how you would make a web form accessible and validate user input."
            }),
        }
        labels = {
            "has_documents": "I currently have documents for my qualifications",
            "challenge_answer": "Practical challenge response",
        }

    def clean_challenge_answer(self):
        answer = self.cleaned_data.get("challenge_answer", "").strip()
        if len(answer) < 20:
            raise forms.ValidationError("Please write at least 20 characters so the demo rubric has something to assess.")
        return answer
