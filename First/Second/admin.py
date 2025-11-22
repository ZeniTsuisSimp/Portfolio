from django.contrib import admin
from .models import PersonalInfo, Skill, Project, Education, Experience, Achievement


@admin.register(PersonalInfo)
class PersonalInfoAdmin(admin.ModelAdmin):
    list_display = ('name', 'title', 'email', 'phone')
    fieldsets = (
        ('Basic Information', {
            'fields': ('name', 'title', 'email', 'phone', 'location')
        }),
        ('Bio & Links', {
            'fields': ('bio', 'resume_url', 'github_url', 'linkedin_url')
        }),
        ('Profile Image', {
            'fields': ('profile_image',)
        }),
    )


@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'proficiency')
    list_filter = ('category',)
    ordering = ('category', '-proficiency')
    search_fields = ('name',)


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ('title', 'status', 'featured', 'start_date')
    list_filter = ('status', 'featured', 'technologies')
    search_fields = ('title', 'description')
    filter_horizontal = ('technologies',)
    date_hierarchy = 'start_date'
    ordering = ('-featured', '-start_date')


@admin.register(Education)
class EducationAdmin(admin.ModelAdmin):
    list_display = ('degree', 'institution', 'education_type', 'current', 'start_date')
    list_filter = ('education_type', 'current')
    ordering = ('-start_date',)


@admin.register(Experience)
class ExperienceAdmin(admin.ModelAdmin):
    list_display = ('title', 'company', 'experience_type', 'current', 'start_date')
    list_filter = ('experience_type', 'current')
    filter_horizontal = ('technologies',)
    ordering = ('-start_date',)


@admin.register(Achievement)
class AchievementAdmin(admin.ModelAdmin):
    list_display = ('title', 'organization', 'achievement_type', 'date')
    list_filter = ('achievement_type',)
    ordering = ('-date',)
