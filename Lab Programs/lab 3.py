
# Knowledge-Based Course Recommendation System

knowledge_base = {
    "programming": {
        "beginner": "Python Programming",
        "advanced": "Full Stack Development"
    },
    "data science": {
        "beginner": "Data Analytics",
        "advanced": "Machine Learning"
    },
    "networking": {
        "beginner": "Computer Networks",
        "advanced": "Cyber Security"
    },
    "artificial intelligence": {
        "beginner": "Introduction to AI",
        "advanced": "Deep Learning"
    }
}

print("Knowledge-Based Course Recommendation System")
print("Available Interests:")
print("Programming, Data Science, Networking, Artificial Intelligence")

interest = input("Enter your interest: ").lower().strip()
level = input("Enter skill level (Beginner/Advanced): ").lower().strip()

if interest in knowledge_base:
    if level in knowledge_base[interest]:
        course = knowledge_base[interest][level]
        print("Recommended Course:", course)
    else:
        print("Invalid skill level.")
else:
    print("No suitable course found.")
