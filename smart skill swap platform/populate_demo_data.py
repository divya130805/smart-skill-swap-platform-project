import os
import django
import random
import sys

# Setup Django environment
sys.path.append(os.getcwd())
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'skill_swap.settings')
django.setup()

from django.contrib.auth.models import User
from core.models import Skill, Profile

def populate():
    print("Populating data...")

    # Data lists
    first_names = ['Alice', 'Bob', 'Charlie', 'David', 'Eve', 'Frank', 'Grace', 'Hannah', 'Ian', 'Jack', 'Kathy', 'Leo']
    last_names = ['Smith', 'Johnson', 'Williams', 'Brown', 'Jones', 'Garcia', 'Miller', 'Davis', 'Rodriguez', 'Martinez']
    
    skills_data = [
        ('Python Programming', 'Expert', 'I can teach you Python from scratch to advanced concepts including decorators and generators.'),
        ('Django Framework', 'Intermediate', 'Learn to build web applications with Django. MVC pattern, ORM, and more.'),
        ('React JS', 'Expert', 'Modern frontend development with React, Hooks, and Redux.'),
        ('Machine Learning', 'Intermediate', 'Intro to ML using Scikit-Learn and Pandas.'),
        ('Data Science', 'Expert', 'Data analysis and visualization with Python.'),
        ('Graphic Design', 'Beginner', 'Basics of Photoshop and Illustrator.'),
        ('Digital Marketing', 'Intermediate', 'SEO, SEM, and social media marketing strategies.'),
        ('Public Speaking', 'Expert', 'Overcome stage fright and deliver impactful presentations.'),
        ('Guitar', 'Intermediate', 'Acoustic guitar basics and chords.'),
        ('Cooking', 'Beginner', 'Simple and healthy recipes for beginners.'),
        ('SQL Database', 'Expert', 'Master SQL queries, joins, and database design.'),
        ('JavaScript', 'Advanced', 'Deep dive into JS protocols and async programming.'),
    ]

    # Create 10 users
    for i in range(10):
        username = f"user_{i+1}"
        first = random.choice(first_names)
        last = random.choice(last_names)
        email = f"{username}@example.com"
        password = "password123"

        if User.objects.filter(username=username).exists():
            print(f"User {username} already exists. Skipping.")
            user = User.objects.get(username=username)
        else:
            user = User.objects.create_user(username=username, email=email, password=password, first_name=first, last_name=last)
            print(f"Created user: {username}")
        
        # Profile is created by signal, let's update it if needed (e.g. credits)
        # user.profile.credits = 10
        # user.profile.save()

        # Add 1-2 skills for each user
        num_skills = random.randint(1, 2)
        selected_skills = random.sample(skills_data, num_skills)

        for skill_name, level, desc in selected_skills:
            if not Skill.objects.filter(user=user, name=skill_name).exists():
                Skill.objects.create(
                    user=user,
                    name=skill_name,
                    level=level,
                    description=desc
                )
                print(f"  Added skill: {skill_name}")

    print("Data population complete!")

if __name__ == '__main__':
    try:
        from django.conf import settings
        if not settings.configured:
             os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'smart_skill_swap.settings')
             django.setup()
        populate()
    except Exception as e:
        print(f"Error: {e}")
        # Fallback for running within manage.py shell
        populate()
