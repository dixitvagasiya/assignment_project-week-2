from django.shortcuts import render

SERVICES = [
    {"title": "Programming", "text": "Understand Python, Java and web development coursework."},
    {"title": "Mathematics", "text": "Work through problems step by step with a tutor."},
    {"title": "Essay and Report Guidance", "text": "Feedback on structure, clarity and referencing."},
    {"title": "Exam Preparation", "text": "Revise key topics and practise questions."},
]

BENEFITS = [
    {"title": "Easy to use", "text": "Share your requirements in a few simple steps."},
    {"title": "Clear pricing", "text": "See the price before you decide."},
    {"title": "Track requests", "text": "Follow the progress of your request online."},
    {"title": "Support", "text": "Contact us whenever you have a question."},
]

STEPS = [
    {"title": "Register", "text": "Create your student account."},
    {"title": "Submit", "text": "Upload your assignment requirements."},
    {"title": "Pay", "text": "Confirm the price and pay online."},
    {"title": "Learn", "text": "Get guidance and track your request."},
]

FAQS = [
    {"question": "How do I submit a request?", "answer": "Register, log in and upload your requirements."},
    {"question": "What kind of help do you give?", "answer": "Tutoring, explanations and feedback on your own work."},
    {"question": "How is the price decided?", "answer": "It depends on the subject, the level of detail and the deadline."},
]


def home(request):
    context = {"services": SERVICES, "benefits": BENEFITS, "steps": STEPS, "faqs": FAQS}
    return render(request, "content/home.html", context)


def services(request):
    return render(request, "content/services.html", {"services": SERVICES})


def pricing(request):
    return render(request, "content/pricing.html")


def contact(request):
    return render(request, "content/contact.html")
