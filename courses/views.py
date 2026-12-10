"""
Views: take a request, fetch data from the database, return a rendered template.
(This is what the render...() functions in main.js did in the browser.)
"""
from django.contrib import messages
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render

from .forms import ContactForm
from .models import Category, Course, Instructor
from django.core.paginator import Paginator 

# Learning paths: lists of course slugs, in learning order.
PATHS = [
    {"title": "Frontend Developer", "icon": "FE", "color": "c-blue",
     "blurb": "Build everything people see and click on the web.",
     "steps": ["html-foundations", "css-design", "javascript-essentials", "git-github"]},
    {"title": "Backend Developer", "icon": "BE", "color": "",
     "blurb": "Power apps with servers, data and logic.",
     "steps": ["python-beginners", "sql-databases", "flask-web-apps", "git-github"]},
    {"title": "Full-Stack Builder", "icon": "FS", "color": "c-violet",
     "blurb": "Go from idea to a launched, portfolio-ready project.",
     "steps": ["javascript-essentials", "flask-web-apps", "problem-solving", "fullstack-project"]},
]


def published_courses():
    return Course.objects.filter(is_published=True).select_related("category")


def home(request):
    featured = published_courses().filter(featured=True)[:3]

    # One query for all courses used by the paths, then look them up by slug
    wanted = {slug for p in PATHS for slug in p["steps"]}
    by_slug = {c.slug: c for c in published_courses().filter(slug__in=wanted)}
    paths = [
        {**p, "courses": [by_slug[s] for s in p["steps"] if s in by_slug]}
        for p in PATHS
    ]

    return render(request, "home.html", {
        "featured": featured,
        "paths": paths,
        "course_count": published_courses().count(),
    })


def course_list(request):
    courses = published_courses()

    # Filters come from the URL, e.g. /courses/?q=python&level=Beginner
    q = request.GET.get("q", "").strip()
    level = request.GET.get("level", "")
    category = request.GET.get("category", "")

    if q:
        courses = courses.filter(
            Q(title__icontains=q) | Q(summary__icontains=q) | Q(category__name__icontains=q)
        )
    if level:
        courses = courses.filter(level=level)
    if category:
        courses = courses.filter(category__slug=category)

    # Split the results into pages of 6
    paginator = Paginator(courses, 6)
    page_obj = paginator.get_page(request.GET.get("page"))

    # Keep the current filters in the Next/Previous links (but drop the old page number)
    params = request.GET.copy()
    params.pop("page", None)

    return render(request, "course_list.html", {
        "courses": page_obj,
        "page_obj": page_obj,
        "querystring": params.urlencode(),
        "categories": Category.objects.all(),
        "levels": [value for value, _ in Course.LEVELS],
        "q": q,
        "selected_level": level,
        "selected_category": category,
    })

def course_detail(request, slug):
    course = get_object_or_404(
        published_courses().prefetch_related("outcomes", "syllabus"), slug=slug
    )
    related = (
        published_courses()
        .filter(Q(category=course.category) | Q(level=course.level))
        .exclude(pk=course.pk)
        .distinct()[:3]
    )
    return render(request, "course_detail.html", {"course": course, "related": related})


def about(request):
    return render(request, "about.html")


def contact(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()  # INSERT INTO courses_contactmessage ...
            messages.success(request, "Message sent ✓ Thanks, we'll get back to you soon.")
            # Redirect after POST so refreshing the page doesn't resend the form
            return redirect("contact")
    else:
        form = ContactForm()
    return render(request, "contact.html", {"form": form})


def instructor_list(request):
    instructors = Instructor.objects.filter(is_active=True)
    return render(request, "instructor_list.html", {"instructors": instructors})

def instructor_detail(request, pk):
    instructor = get_object_or_404(Instructor, pk=pk, is_active=True)
    return render(request, "instructor_detail.html", {"instructor": instructor})