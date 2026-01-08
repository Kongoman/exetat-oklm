from django.db import models
from django.utils.text import slugify


# Options representing study tracks in the RDC (examples: HP, CG, ...)
class Option(models.Model):
	code = models.CharField(max_length=10, unique=True)
	name = models.CharField(max_length=100)
	description = models.TextField(blank=True)

	class Meta:
		verbose_name = "Option"
		verbose_name_plural = "Options"

	def __str__(self):
		return f"{self.code} - {self.name}"


class Subject(models.Model):
	"""A reusable subject (par exemple: Français, Mathématiques...)."""
	name = models.CharField(max_length=150, unique=True)
	slug = models.SlugField(max_length=160, unique=True, blank=True)
	description = models.TextField(blank=True)

	class Meta:
		ordering = ["name"]
		verbose_name = "Subject"
		verbose_name_plural = "Subjects"

	def save(self, *args, **kwargs):
		if not self.slug:
			self.slug = slugify(self.name)
		super().save(*args, **kwargs)

	def __str__(self):
		return self.name


class Course(models.Model):
	"""A course instance that links a subject to an option/track.

	Examples: "Français - HP", "Mathématiques - CG".
	"""
	title = models.CharField(max_length=200)
	slug = models.SlugField(max_length=220, unique=True, blank=True)
	subject = models.ForeignKey(Subject, on_delete=models.CASCADE, related_name="courses")
	option = models.ForeignKey(Option, on_delete=models.SET_NULL, null=True, blank=True, related_name="courses")
	level = models.CharField(max_length=100, blank=True, help_text="Niveau ou année (ex: 1ère, 2nde, Primaire)")
	teacher = models.CharField(max_length=150, blank=True)
	description = models.TextField(blank=True)
	resource_url = models.URLField(blank=True)
	resource_file = models.FileField(upload_to="courses/resources/", null=True, blank=True)
	created_at = models.DateTimeField(auto_now_add=True)
	updated_at = models.DateTimeField(auto_now=True)

	class Meta:
		ordering = ["-created_at"]
		verbose_name = "Course"
		verbose_name_plural = "Courses"

	def __str__(self):
		parts = [self.title]
		if self.option:
			parts.append(f"({self.option.code})")
		if self.level:
			parts.append(f"- {self.level}")
		return " ".join(parts)

