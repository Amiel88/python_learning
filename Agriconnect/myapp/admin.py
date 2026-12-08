from django.contrib import admin

from .models import Post, Profile, Tag

admin.site.register(Profile)
admin.site.register(Post)
admin.site.register(Tag)

from .models import Course, Student

admin.site.register(Student)
admin.site.register(Course)
