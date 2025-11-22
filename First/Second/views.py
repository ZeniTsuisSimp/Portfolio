from django.shortcuts import render
from django.http import JsonResponse
from .models import PersonalInfo, Skill, Project, Education, Experience, Achievement


def portfolio_home(request):
    """Main portfolio page with all sections"""
    context = {
        'personal_info': PersonalInfo.objects.first(),
        'skills': Skill.objects.all(),
        'featured_projects': Project.objects.filter(featured=True)[:3],
        'education': Education.objects.all()[:2],
        'recent_achievements': Achievement.objects.all()[:3],
        'experience': Experience.objects.all()[:2],
    }
    return render(request, 'portfolio/home.html', context)


def projects_view(request):
    """Detailed projects page"""
    projects = Project.objects.all()
    return render(request, 'portfolio/projects.html', {'projects': projects})


def skills_view(request):
    """Skills page with detailed breakdown"""
    skills_by_category = {}
    for skill in Skill.objects.all():
        if skill.category not in skills_by_category:
            skills_by_category[skill.category] = []
        skills_by_category[skill.category].append(skill)
    
    return render(request, 'portfolio/skills.html', {'skills_by_category': skills_by_category})


def about_view(request):
    """About page with detailed information"""
    context = {
        'personal_info': PersonalInfo.objects.first(),
        'education': Education.objects.all(),
        'experience': Experience.objects.all(),
        'achievements': Achievement.objects.all(),
    }
    return render(request, 'portfolio/about.html', context)


def contact_view(request):
    """Contact page"""
    personal_info = PersonalInfo.objects.first()
    return render(request, 'portfolio/contact.html', {'personal_info': personal_info})


def api_skills(request):
    """API endpoint for skills data (for dynamic animations)"""
    skills = list(Skill.objects.values('name', 'category', 'proficiency', 'icon'))
    return JsonResponse(skills, safe=False)
