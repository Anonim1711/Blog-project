from blog.models import Category, Blog 
from django.contrib.auth.models import User
import random

# List of real-sounding categories
def create_sample_data():
    category_names = [
        "Technology", "Health", "Travel", "Food", "Science",
        "Education", "Finance", "Entertainment", "Lifestyle", "Sports",
        "Business", "Art", "History", "Politics", "Environment",
        "Fashion", "DIY", "Parenting", "Gaming", "Culture"
    ]

    # Create and store categories
    categories = []
    for name in category_names:
        cat = Category.objects.create(name=name)
        categories.append(cat)

    # Fetch all users
    users = list(User.objects.all())
    if not users:
        raise Exception("No users found. Please create at least one user.")

    # Blog titles and sample structure
    blog_titles = [
        "The Future of AI in Everyday Life", "10 Tips for a Healthier Lifestyle",
        "Exploring the Alps: A Travel Guide", "Top 5 Recipes for Busy People",
        "The Science Behind Climate Change", "How Online Education Is Evolving",
        "Managing Personal Finances in 2025", "Must-Watch Movies This Year",
        "Minimalism: Designing a Simpler Life", "World Cup Highlights & Surprises",
        "Startup Lessons from Failures", "What Art Teaches Us About Humanity",
        "Moments That Changed History", "Understanding Global Politics Today",
        "Living a Greener Life", "What’s Hot in Fashion This Season",
        "DIY Hacks That Actually Work", "Raising Kids in the Tech Era",
        "The Best Games of 2025", "Why Culture Matters More Than Ever",
        "Will Quantum Computing Change the World?", "Nutrition Tips Backed by Science",
        "A Beginner’s Guide to Solo Travel", "Switching to a Plant-Based Diet",
        "Physics You Encounter Every Day", "Is Higher Education Still Worth It?",
        "Crypto Trends You Should Know", "Making Movies: Behind the Scenes",
        "Work-Life Balance in the Remote Age", "Effective Workouts Without a Gym",
        "Women in Leadership: What’s Changing", "Street Photography Tips",
        "Secrets of Ancient Civilizations", "How Elections Are Influenced Today",
        "Eco-Living Made Simple", "Recycling: What Actually Works",
        "Creative Writing for Beginners", "Top Podcasts to Inspire You",
        "Mindfulness in the Digital Age", "The Psychology of Motivation"
    ]

    # Create 40 blogs
    for i in range(40):
        Blog.objects.create(
            author=random.choice(users),
            title=blog_titles[i],
            text=f"This is a detailed blog post about '{blog_titles[i]}'. It explores the topic in depth and offers useful insights.",
            category=random.choice(categories),
            like=random.randint(0, 150),
            dislike=random.randint(0, 30),
            seen=random.randint(10, 2000)
        )

