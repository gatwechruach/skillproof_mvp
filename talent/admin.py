from django.contrib import admin
from .models import CandidateProfile

@admin.register(CandidateProfile)
class CandidateProfileAdmin(admin.ModelAdmin):
    list_display = ("name", "target_role", "has_documents", "assessment_score", "created_at")
    search_fields = ("name", "target_role", "skills")
