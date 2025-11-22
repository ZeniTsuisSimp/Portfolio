from django.core.management.base import BaseCommand
from datetime import date, datetime
from Second.models import PersonalInfo, Skill, Project, Education, Experience, Achievement


class Command(BaseCommand):
    help = 'Populate the portfolio with AMAN Kumar\'s data'

    def handle(self, *args, **options):
        self.stdout.write(self.style.SUCCESS('Starting to populate portfolio data for AMAN Kumar...'))

        # Create Personal Info
        personal_info, created = PersonalInfo.objects.get_or_create(
            name="AMAN Kumar",
            defaults={
                'title': "Computer Science Student | 3rd Year",
                'email': "aman.kumar@example.com",
                'phone': "+91-XXXXXXXXXX",
                'location': "Mullana, Ambala, Haryana, India",
                'bio': "Passionate Computer Science student in my 3rd year at Maharishi Markandeswar Deemed To Be University. I'm 20 years old with a strong foundation in programming languages like C++ and Python, along with expertise in Data Structures & Algorithms. Currently exploring advanced topics in Machine Learning, Cloud Computing, and modern software development practices.",
                'github_url': "https://github.com/amankumar",
                'linkedin_url': "https://linkedin.com/in/aman-kumar-cs",
                'resume_url': ""
            }
        )
        if created:
            self.stdout.write(self.style.SUCCESS('✓ Created personal information'))

        # Create Skills
        skills_data = [
            # Programming Languages
            {"name": "C++", "category": "Programming Languages", "proficiency": 85, "icon": "fab fa-cuttlefish"},
            {"name": "Python", "category": "Programming Languages", "proficiency": 80, "icon": "fab fa-python"},
            {"name": "JavaScript", "category": "Programming Languages", "proficiency": 70, "icon": "fab fa-js-square"},
            {"name": "Java", "category": "Programming Languages", "proficiency": 65, "icon": "fab fa-java"},
            
            # Core Subjects
            {"name": "Data Structures & Algorithms", "category": "Core Subjects", "proficiency": 85, "icon": "fas fa-sitemap"},
            {"name": "Operating Systems", "category": "Core Subjects", "proficiency": 75, "icon": "fas fa-desktop"},
            {"name": "Computer Networks", "category": "Core Subjects", "proficiency": 70, "icon": "fas fa-network-wired"},
            {"name": "Database Management Systems", "category": "Core Subjects", "proficiency": 75, "icon": "fas fa-database"},
            {"name": "Business Intelligence", "category": "Core Subjects", "proficiency": 65, "icon": "fas fa-chart-bar"},
            {"name": "Machine Learning", "category": "Core Subjects", "proficiency": 70, "icon": "fas fa-brain"},
            {"name": "Cloud Computing", "category": "Core Subjects", "proficiency": 65, "icon": "fas fa-cloud"},
            
            # Technologies & Tools
            {"name": "Git & GitHub", "category": "Technologies", "proficiency": 80, "icon": "fab fa-git-alt"},
            {"name": "HTML & CSS", "category": "Technologies", "proficiency": 85, "icon": "fab fa-html5"},
            {"name": "Django", "category": "Technologies", "proficiency": 70, "icon": "fab fa-python"},
            {"name": "MySQL", "category": "Technologies", "proficiency": 70, "icon": "fas fa-database"},
            {"name": "VS Code", "category": "Tools", "proficiency": 90, "icon": "fas fa-code"},
            {"name": "Linux", "category": "Tools", "proficiency": 60, "icon": "fab fa-linux"},
        ]

        for skill_data in skills_data:
            skill, created = Skill.objects.get_or_create(
                name=skill_data["name"],
                defaults=skill_data
            )
            if created:
                self.stdout.write(f'✓ Created skill: {skill_data["name"]}')

        # Create Education
        education, created = Education.objects.get_or_create(
            degree="Bachelor of Technology - Computer Science",
            institution="Maharishi Markandeswar Deemed To Be University",
            defaults={
                'field_of_study': "Computer Science and Engineering",
                'education_type': "bachelor",
                'start_date': date(2022, 8, 1),
                'end_date': date(2026, 6, 30),
                'current': True,
                'grade': "8.2 CGPA",
                'description': "Currently in 3rd year, focusing on core computer science subjects including DSA, OS, CN, DBMS, ML, and Cloud Computing. Actively participating in coding competitions and technical events."
            }
        )
        if created:
            self.stdout.write('✓ Created education record')

        # Create Projects
        projects_data = [
            {
                'title': 'Personal Portfolio Website',
                'description': 'A responsive portfolio website built with Django and modern web technologies. Features include dynamic animations, contact forms, project showcase, and admin panel for content management. Demonstrates proficiency in full-stack development.',
                'short_description': 'Responsive portfolio website with Django backend and modern CSS animations',
                'status': 'completed',
                'start_date': date(2024, 8, 1),
                'end_date': date(2024, 8, 21),
                'featured': True,
                'github_url': 'https://github.com/amankumar/portfolio',
                'live_demo_url': ''
            },
            {
                'title': 'Student Management System',
                'description': 'A comprehensive student management system built with Python and MySQL. Features include student registration, grade management, attendance tracking, and report generation. Implements CRUD operations and database optimization techniques.',
                'short_description': 'Complete student management system with database integration',
                'status': 'completed',
                'start_date': date(2024, 3, 1),
                'end_date': date(2024, 4, 15),
                'featured': True,
                'github_url': 'https://github.com/amankumar/student-management',
                'live_demo_url': ''
            },
            {
                'title': 'DSA Problem Solver',
                'description': 'A collection of Data Structures and Algorithms implementations in C++ and Python. Includes solutions to popular coding problems from LeetCode, GeeksforGeeks, and competitive programming platforms. Well-documented with time and space complexity analysis.',
                'short_description': 'Comprehensive DSA solutions in C++ and Python with complexity analysis',
                'status': 'in_progress',
                'start_date': date(2023, 9, 1),
                'featured': True,
                'github_url': 'https://github.com/amankumar/dsa-solutions',
                'live_demo_url': ''
            },
            {
                'title': 'Machine Learning Price Predictor',
                'description': 'A machine learning project that predicts house prices using various regression algorithms. Implemented data preprocessing, feature engineering, and model evaluation. Uses Python libraries like pandas, scikit-learn, and matplotlib.',
                'short_description': 'ML model for price prediction using regression algorithms',
                'status': 'completed',
                'start_date': date(2024, 1, 15),
                'end_date': date(2024, 2, 28),
                'featured': False,
                'github_url': 'https://github.com/amankumar/ml-price-predictor',
                'live_demo_url': ''
            }
        ]

        for project_data in projects_data:
            project, created = Project.objects.get_or_create(
                title=project_data['title'],
                defaults=project_data
            )
            if created:
                self.stdout.write(f'✓ Created project: {project_data["title"]}')
                
                # Add technologies to projects
                if project_data['title'] == 'Personal Portfolio Website':
                    project.technologies.add(
                        *Skill.objects.filter(name__in=['Python', 'Django', 'HTML & CSS', 'JavaScript'])
                    )
                elif project_data['title'] == 'Student Management System':
                    project.technologies.add(
                        *Skill.objects.filter(name__in=['Python', 'MySQL', 'Database Management Systems'])
                    )
                elif project_data['title'] == 'DSA Problem Solver':
                    project.technologies.add(
                        *Skill.objects.filter(name__in=['C++', 'Python', 'Data Structures & Algorithms'])
                    )
                elif project_data['title'] == 'Machine Learning Price Predictor':
                    project.technologies.add(
                        *Skill.objects.filter(name__in=['Python', 'Machine Learning'])
                    )

        # Create Achievements
        achievements_data = [
            {
                'title': 'Dean\'s List - Academic Excellence',
                'organization': 'Maharishi Markandeswar Deemed To Be University',
                'achievement_type': 'recognition',
                'date': date(2024, 5, 1),
                'description': 'Recognized for maintaining high academic performance with CGPA above 8.0 in 2nd year'
            },
            {
                'title': 'Coding Competition - Top 10 Finalist',
                'organization': 'College Technical Fest',
                'achievement_type': 'competition',
                'date': date(2024, 3, 15),
                'description': 'Secured position in top 10 in college-level coding competition involving DSA problems'
            },
            {
                'title': 'Python Programming Certification',
                'organization': 'Online Learning Platform',
                'achievement_type': 'certification',
                'date': date(2023, 12, 20),
                'description': 'Completed comprehensive Python programming course with advanced topics'
            }
        ]

        for achievement_data in achievements_data:
            achievement, created = Achievement.objects.get_or_create(
                title=achievement_data['title'],
                defaults=achievement_data
            )
            if created:
                self.stdout.write(f'✓ Created achievement: {achievement_data["title"]}')

        # Create Experience (Academic projects and internships)
        experience_data = [
            {
                'title': 'Web Development Intern',
                'company': 'Tech Solutions Pvt Ltd',
                'location': 'Ambala, Haryana',
                'experience_type': 'internship',
                'start_date': date(2024, 6, 1),
                'end_date': date(2024, 7, 31),
                'current': False,
                'description': 'Worked as a web development intern focusing on frontend development with HTML, CSS, JavaScript. Contributed to responsive website design and learned industry best practices in software development.'
            },
            {
                'title': 'Teaching Assistant - Programming Lab',
                'company': 'Maharishi Markandeswar University',
                'location': 'Mullana, Ambala',
                'experience_type': 'part_time',
                'start_date': date(2024, 1, 1),
                'end_date': date(2024, 5, 31),
                'current': False,
                'description': 'Assisted junior students in C++ and Python programming labs. Helped with debugging, explaining concepts, and conducting coding sessions for first and second-year students.'
            }
        ]

        for exp_data in experience_data:
            experience, created = Experience.objects.get_or_create(
                title=exp_data['title'],
                company=exp_data['company'],
                defaults=exp_data
            )
            if created:
                self.stdout.write(f'✓ Created experience: {exp_data["title"]}')
                
                # Add relevant technologies
                if 'Web Development' in exp_data['title']:
                    experience.technologies.add(
                        *Skill.objects.filter(name__in=['HTML & CSS', 'JavaScript'])
                    )
                elif 'Teaching Assistant' in exp_data['title']:
                    experience.technologies.add(
                        *Skill.objects.filter(name__in=['C++', 'Python'])
                    )

        self.stdout.write(
            self.style.SUCCESS(
                '\n🎉 Successfully populated portfolio with AMAN Kumar\'s data!\n'
                '📝 You can now access the admin panel at /admin/ (username: admin, password: admin123)\n'
                '🌐 Visit your portfolio at the homepage to see the result!\n'
            )
        )
