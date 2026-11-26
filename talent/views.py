from django.shortcuts import render, redirect, get_object_or_404
from .forms import CandidateProfileForm
from .models import CandidateProfile
from .assessment import assess_demo_response

SAMPLE_ROLES = [
    {
        "title": "Junior Web Developer",
        "skills": ["html", "css", "javascript", "git"],
        "description": "Build and maintain simple web pages and user interfaces.",
    },
    {
        "title": "Python Support Intern",
        "skills": ["python", "problem solving", "communication", "git"],
        "description": "Help test small Python tools and document technical issues.",
    },
    {
        "title": "Digital Content Assistant",
        "skills": ["writing", "communication", "html", "design"],
        "description": "Prepare and publish clear digital content.",
    },
]

def home(request):
    if request.method == "POST":
        form = CandidateProfileForm(request.POST)
        if form.is_valid():
            profile = form.save(commit=False)
            score, rubric = assess_demo_response(profile.challenge_answer)
            profile.assessment_score = score
            profile.save()
            return redirect("passport", profile_id=profile.id)
    else:
        form = CandidateProfileForm()
    return render(request, "talent/home.html", {"form": form})

def passport(request, profile_id):
    profile = get_object_or_404(CandidateProfile, id=profile_id)
    score, rubric = assess_demo_response(profile.challenge_answer)
    candidate_skills = [skill.lower() for skill in profile.skill_list()]
    matches = []
    for role in SAMPLE_ROLES:
        overlap = [skill for skill in role["skills"] if any(skill in candidate_skill for candidate_skill in candidate_skills)]
        percentage = round((len(overlap) / len(role["skills"])) * 100)
        matches.append({
            **role,
            "overlap": overlap,
            "percentage": percentage,
            "gaps": [skill for skill in role["skills"] if skill not in overlap],
        })
    matches.sort(key=lambda item: item["percentage"], reverse=True)
    next_steps = []
    if not profile.has_documents:
        next_steps.append("Contact a recognized credential or prior-learning assessment provider if formal recognition is needed.")
    if profile.portfolio_url:
        next_steps.append("Review your portfolio and make sure each project explains your contribution.")
    else:
        next_steps.append("Publish one small project with screenshots, a short explanation, and a link to the code.")
    if matches and matches[0]["gaps"]:
        next_steps.append("Build evidence for this missing skill: " + ", ".join(matches[0]["gaps"][:3]) + ".")
    next_steps.append("Ask a qualified mentor or employer to review your work sample before using it in a real application.")
    return render(request, "talent/passport.html", {
        "profile": profile,
        "rubric": rubric,
        "matches": matches,
        "next_steps": next_steps,
    })
