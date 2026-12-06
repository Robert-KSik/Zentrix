"""
Django admin: a free management panel at /admin/.
Add, edit and delete courses without writing any code.
"""
from django.contrib import admin

from .models import Category, ContactMessage, Course, Outcome, SyllabusItem, Instructor


class OutcomeInline(admin.TabularInline):
    model = Outcome
    extra = 1


class SyllabusInline(admin.TabularInline):
    model = SyllabusItem
    extra = 1


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    prepopulated_fields = {"slug": ("name",)}


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ("title", "category", "level", "hours", "featured", "is_published")
    list_filter = ("category", "level", "featured", "is_published")
    list_editable = ("featured", "is_published")
    search_fields = ("title", "summary")
    prepopulated_fields = {"slug": ("title",)}
    inlines = [OutcomeInline, SyllabusInline]


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "topic", "created_at", "is_read")
    list_filter = ("topic", "is_read")
    list_editable = ("is_read",)
    readonly_fields = ("name", "email", "topic", "message", "created_at")

@admin.register(Instructor)
class InstructorAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "is_active", "joined_at")
    readonly_fields = ("joined_at",)