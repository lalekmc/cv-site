from django.shortcuts import render
from .models import Profile, Skill, Experience, Education, Project


def index(request):
    profile = Profile.objects.filter(is_active=True).first()
    skills = Skill.objects.all()
    experiences = Experience.objects.all()
    educations = Education.objects.all()
    projects = Project.objects.all()

    skill_categories = {
        'frontend': skills.filter(category='frontend'),
        'backend': skills.filter(category='backend'),
        'database': skills.filter(category='database'),
        'devops': skills.filter(category='devops'),
        'other': skills.filter(category='other'),
    }

    return render(request, 'index.html', {
        'profile': profile,
        'skill_categories': skill_categories,
        'experiences': experiences,
        'educations': educations,
        'projects': projects,
    })
