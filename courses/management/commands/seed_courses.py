"""
Load the starter courses into the database:

    python manage.py seed_courses

Safe to run more than once: it updates existing courses instead of duplicating.
"""
import json
from pathlib import Path

from django.core.management.base import BaseCommand
from django.utils.text import slugify

from courses.models import Category, Course, Outcome, SyllabusItem

FEATURED = {"html-foundations", "javascript-essentials", "python-beginners"}


class Command(BaseCommand):
    help = "Load starter courses from courses/data/courses.json"

    def handle(self, *args, **options):
        path = Path(__file__).resolve().parents[2] / "data" / "courses.json"
        data = json.loads(path.read_text(encoding="utf-8"))

        for item in data:
            category, _ = Category.objects.get_or_create(
                name=item["category"], defaults={"slug": slugify(item["category"])}
            )
            course, created = Course.objects.update_or_create(
                slug=item["id"],
                defaults={
                    "tag": item["tag"],
                    "title": item["title"],
                    "category": category,
                    "level": item["level"],
                    "hours": item["hours"],
                    "lesson_count": item["lessons"],
                    "summary": item["summary"],
                    "description": item["description"],
                    "featured": item["id"] in FEATURED,
                },
            )
            # Rebuild the child rows so re-running stays in sync
            course.outcomes.all().delete()
            course.syllabus.all().delete()
            Outcome.objects.bulk_create(
                Outcome(course=course, text=t, order=i) for i, t in enumerate(item["outcomes"])
            )
            SyllabusItem.objects.bulk_create(
                SyllabusItem(course=course, title=t, order=i) for i, t in enumerate(item["syllabus"])
            )
            self.stdout.write(f"{'Created' if created else 'Updated'}: {course.title}")

        self.stdout.write(self.style.SUCCESS(f"Done. {len(data)} courses loaded."))
