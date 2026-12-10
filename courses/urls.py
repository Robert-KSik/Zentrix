"""URL routing: which view handles which address."""
from django.urls import path

from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("courses/", views.course_list, name="course_list"),
    path("courses/<slug:slug>/", views.course_detail, name="course_detail"),
    path("about/", views.about, name="about"),
    path("contact/", views.contact, name="contact"),
    path("instructors/", views.instructor_list, name="instructor_list"),
    path("instructors/<int:pk>/", views.instructor_detail, name="instructor_detail"),
]
