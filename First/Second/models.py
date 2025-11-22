from django.db import models
from django.urls import reverse


class PersonalInfo(models.Model):
    name = models.CharField(max_length=100)
    title = models.CharField(max_length=200)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    location = models.CharField(max_length=100)
    bio = models.TextField(max_length=500)
    resume_url = models.URLField(blank=True, null=True)
    github_url = models.URLField(blank=True, null=True)
    linkedin_url = models.URLField(blank=True, null=True)
    profile_image = models.ImageField(upload_to='profile/', blank=True, null=True)
    
    def __str__(self):
        return self.name
    
    class Meta:
        verbose_name = 'Personal Information'
        verbose_name_plural = 'Personal Information'


class Skill(models.Model):
    SKILL_CATEGORIES = [
        ('Programming Languages', 'Programming Languages'),
        ('Core Subjects', 'Core Subjects'),
        ('Technologies', 'Technologies'),
        ('Tools', 'Tools'),
    ]
    
    name = models.CharField(max_length=100)
    category = models.CharField(max_length=50, choices=SKILL_CATEGORIES)
    proficiency = models.IntegerField(help_text='Proficiency level (1-100)')
    icon = models.CharField(max_length=50, blank=True, help_text='Font Awesome icon class')
    description = models.TextField(max_length=200, blank=True)
    
    def __str__(self):
        return f"{self.name} ({self.category})"
    
    class Meta:
        ordering = ['category', '-proficiency']


class Project(models.Model):
    PROJECT_STATUS = [
        ('completed', 'Completed'),
        ('in_progress', 'In Progress'),
        ('planned', 'Planned'),
    ]
    
    title = models.CharField(max_length=200)
    description = models.TextField()
    short_description = models.CharField(max_length=150)
    technologies = models.ManyToManyField(Skill, blank=True)
    github_url = models.URLField(blank=True, null=True)
    live_demo_url = models.URLField(blank=True, null=True)
    image = models.ImageField(upload_to='projects/', blank=True, null=True)
    status = models.CharField(max_length=20, choices=PROJECT_STATUS, default='completed')
    start_date = models.DateField()
    end_date = models.DateField(blank=True, null=True)
    featured = models.BooleanField(default=False)
    
    def __str__(self):
        return self.title
    
    class Meta:
        ordering = ['-featured', '-start_date']


class Education(models.Model):
    EDUCATION_TYPES = [
        ('bachelor', 'Bachelor\'s Degree'),
        ('master', 'Master\'s Degree'),
        ('diploma', 'Diploma'),
        ('certification', 'Certification'),
    ]
    
    institution = models.CharField(max_length=200)
    degree = models.CharField(max_length=200)
    field_of_study = models.CharField(max_length=200)
    education_type = models.CharField(max_length=20, choices=EDUCATION_TYPES)
    start_date = models.DateField()
    end_date = models.DateField(blank=True, null=True)
    grade = models.CharField(max_length=20, blank=True)
    description = models.TextField(blank=True)
    current = models.BooleanField(default=False)
    
    def __str__(self):
        return f"{self.degree} - {self.institution}"
    
    class Meta:
        ordering = ['-start_date']


class Experience(models.Model):
    EXPERIENCE_TYPES = [
        ('internship', 'Internship'),
        ('part_time', 'Part Time'),
        ('full_time', 'Full Time'),
        ('freelance', 'Freelance'),
        ('project', 'Project'),
    ]
    
    title = models.CharField(max_length=200)
    company = models.CharField(max_length=200)
    location = models.CharField(max_length=100)
    experience_type = models.CharField(max_length=20, choices=EXPERIENCE_TYPES)
    start_date = models.DateField()
    end_date = models.DateField(blank=True, null=True)
    current = models.BooleanField(default=False)
    description = models.TextField()
    technologies = models.ManyToManyField(Skill, blank=True)
    
    def __str__(self):
        return f"{self.title} at {self.company}"
    
    class Meta:
        ordering = ['-start_date']


class Achievement(models.Model):
    ACHIEVEMENT_TYPES = [
        ('award', 'Award'),
        ('certification', 'Certification'),
        ('competition', 'Competition'),
        ('recognition', 'Recognition'),
    ]
    
    title = models.CharField(max_length=200)
    organization = models.CharField(max_length=200)
    achievement_type = models.CharField(max_length=20, choices=ACHIEVEMENT_TYPES)
    date = models.DateField()
    description = models.TextField(blank=True)
    certificate_url = models.URLField(blank=True, null=True)
    
    def __str__(self):
        return self.title
    
    class Meta:
        ordering = ['-date']
