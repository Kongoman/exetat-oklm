from django.contrib import admin
from .models import Option, Subject, Course


@admin.register(Option)
class OptionAdmin(admin.ModelAdmin):
	list_display = ("code", "name")
	search_fields = ("code", "name")


@admin.register(Subject)
class SubjectAdmin(admin.ModelAdmin):
	list_display = ("name", "slug")
	search_fields = ("name",)


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
	list_display = ("title", "subject", "option", "level", "teacher")
	list_filter = ("option", "level")
	search_fields = ("title", "subject__name", "teacher")

