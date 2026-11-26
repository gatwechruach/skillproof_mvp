from django.db import models

class CandidateProfile(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(blank=True)
    target_role = models.CharField(max_length=120, default="Junior Web Developer")
    skills = models.TextField(help_text="List skills separated by commas")
    experience = models.TextField(help_text="Projects, work experience, or self-learning")
    has_documents = models.BooleanField(default=True)
    portfolio_url = models.URLField(blank=True)
    challenge_answer = models.TextField(blank=True)
    assessment_score = models.PositiveSmallIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    def skill_list(self):
        return [item.strip() for item in self.skills.split(",") if item.strip()]

    def __str__(self):
        return f"{self.name} — {self.target_role}"
