from django.contrib.auth.models import User
from django.db import models


# Part 1: One-to-One (User <-> Profile)
class Profile(models.Model):
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name="my_profile",
    )
    bio = models.TextField(max_length=500, blank=True)
    location = models.CharField(max_length=30, blank=True)
    birth_date = models.DateField(null=True, blank=True)

    def __str__(self):
        return f"Profile of {self.user.username}"


# Part 2: One-to-Many (User -> Posts)
class Post(models.Model):
    author = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="posts",
    )
    title = models.CharField(max_length=200)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    # Part 3: Many-to-Many (Post <-> Tag)
    tags = models.ManyToManyField(
        "Tag",  # in quotes: Tag is defined further down
        related_name="posts",
        blank=True,
    )

    class Meta:
        ordering = ["-created_at"]  # newest first

    def __str__(self):
        return self.title


class Tag(models.Model):
    name = models.CharField(max_length=30, unique=True)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name


# Extra: Many-to-Many (Student <-> Course)
class Student(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Course(models.Model):
    title = models.CharField(max_length=100)
    students = models.ManyToManyField(Student, related_name="courses", blank=True)

    def __str__(self):
        return self.title
