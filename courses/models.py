"""
Database tables for Zentrix.

Each class = one table. This replaces the COURSES array from courses.js.

Relationships:
  Category 1 ──< Course 1 ──< Outcome
                         └──< SyllabusItem
  ContactMessage (standalone)
"""
from django.db import models
from django.urls import reverse


class Category(models.Model):
    name = models.CharField(max_length=60, unique=True)
    slug = models.SlugField(unique=True)

    class Meta:
        verbose_name_plural = "categories"
        ordering = ["name"]

    def __str__(self):
        return self.name


class Course(models.Model):
    LEVELS = [
        ("Beginner", "Beginner"),
        ("Intermediate", "Intermediate"),
        ("Advanced", "Advanced"),
    ]

    slug = models.SlugField(unique=True, help_text="Used in the URL, e.g. html-foundations")
    tag = models.CharField(max_length=6, help_text="Short icon text, e.g. JS or </>")
    title = models.CharField(max_length=120)
    category = models.ForeignKey(Category, on_delete=models.PROTECT, related_name="courses")
    instructor = models.ForeignKey(
        "Instructor",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="courses",
    )
    level = models.CharField(max_length=20, choices=LEVELS, default="Beginner")
    hours = models.PositiveIntegerField(default=1)
    lesson_count = models.PositiveIntegerField(default=1)
    summary = models.CharField(max_length=200)
    description = models.TextField()
    featured = models.BooleanField(default=False, help_text="Show on the homepage")
    is_published = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["id"]

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse("course_detail", args=[self.slug])


class Outcome(models.Model):
    """One 'What you'll learn' bullet."""
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name="outcomes")
    text = models.CharField(max_length=200)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order", "id"]

    def __str__(self):
        return self.text


class SyllabusItem(models.Model):
    """One line of the course outline."""
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name="syllabus")
    title = models.CharField(max_length=160)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order", "id"]

    def __str__(self):
        return self.title


class ContactMessage(models.Model):
    TOPICS = [
        ("General question", "General question"),
        ("Course feedback", "Course feedback"),
        ("Notify me when accounts launch", "Notify me when accounts launch"),
        ("Partnership", "Partnership"),
    ]

    name = models.CharField(max_length=80)
    email = models.EmailField()
    topic = models.CharField(max_length=60, choices=TOPICS, default="General question")
    message = models.TextField(max_length=500)
    created_at = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.name} — {self.topic}"


class Instructor(models.Model):
    name = models.CharField(max_length=80)
    bio = models.TextField()
    email = models.EmailField()
    phone = models.CharField(max_length=20, blank=True)
    is_active = models.BooleanField(default=True)
    joined_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

