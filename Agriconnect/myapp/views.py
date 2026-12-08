from django.contrib.auth.models import User
from django.shortcuts import get_object_or_404, redirect, render

from .forms import PostForm, ProfileForm, TagForm
from .models import Post, Profile, Tag


def home(request):
    return render(request, "myapp/home.html")


# ---------- Part 1: One-to-One (User <-> Profile) ----------
def user_list(request):
    # select_related("my_profile") loads each user's profile in the same query
    users = User.objects.select_related("my_profile").order_by("username")
    return render(request, "myapp/user_list.html", {"users": users})


def profile_create(request, user_id):
    user = get_object_or_404(User, pk=user_id)
    if hasattr(user, "my_profile"):  # one user, one profile only
        return redirect("profile_detail", pk=user.my_profile.pk)

    if request.method == "POST":
        form = ProfileForm(request.POST)
        if form.is_valid():
            profile = form.save(commit=False)  # not saved yet
            profile.user = user                # link to the user
            profile.save()
            return redirect("profile_detail", pk=profile.pk)
    else:
        form = ProfileForm()

    context = {"form": form, "action": "Create", "owner": user}
    return render(request, "myapp/profile_form.html", context)


def profile_detail(request, pk):
    profile = get_object_or_404(Profile, pk=pk)
    return render(request, "myapp/profile_detail.html", {"profile": profile})


def profile_update(request, pk):
    profile = get_object_or_404(Profile, pk=pk)
    if request.method == "POST":
        form = ProfileForm(request.POST, instance=profile)
        if form.is_valid():
            form.save()
            return redirect("profile_detail", pk=profile.pk)
    else:
        form = ProfileForm(instance=profile)

    context = {"form": form, "action": "Update", "owner": profile.user}
    return render(request, "myapp/profile_form.html", context)


def profile_delete(request, pk):
    profile = get_object_or_404(Profile, pk=pk)
    if request.method == "POST":
        profile.delete()
        return redirect("user_list")
    return render(request, "myapp/profile_delete.html", {"profile": profile})


# ---------- Part 2: One-to-Many (User -> Posts) ----------
def post_list(request):
    # select_related("author") loads each post's author in the same query
    posts = Post.objects.select_related("author").prefetch_related("tags")
    return render(request, "myapp/post_list.html", {"posts": posts})


def user_posts(request, user_id):
    author = get_object_or_404(User, pk=user_id)
    posts = author.posts.all()  # reverse access
    context = {"author": author, "posts": posts}
    return render(request, "myapp/user_posts.html", context)


def post_detail(request, pk):
    post = get_object_or_404(Post, pk=pk)
    return render(request, "myapp/post_detail.html", {"post": post})


def post_create(request, user_id):
    author = get_object_or_404(User, pk=user_id)
    if request.method == "POST":
        form = PostForm(request.POST)
        if form.is_valid():
            post = form.save(commit=False)  # not saved yet
            post.author = author            # set the foreign key
            post.save()
            form.save_m2m()                 # Part 3: save the ticked tags
            return redirect("post_detail", pk=post.pk)
    else:
        form = PostForm()

    context = {"form": form, "action": "Write", "author": author}
    return render(request, "myapp/post_form.html", context)


def post_update(request, pk):
    post = get_object_or_404(Post, pk=pk)
    if request.method == "POST":
        form = PostForm(request.POST, instance=post)
        if form.is_valid():
            form.save()
            return redirect("post_detail", pk=post.pk)
    else:
        form = PostForm(instance=post)

    context = {"form": form, "action": "Update", "author": post.author}
    return render(request, "myapp/post_form.html", context)


def post_delete(request, pk):
    post = get_object_or_404(Post, pk=pk)
    if request.method == "POST":
        author_id = post.author.pk  # remember before deleting
        post.delete()
        return redirect("user_posts", user_id=author_id)
    return render(request, "myapp/post_delete.html", {"post": post})


# ---------- Part 3: Many-to-Many (Post <-> Tag) ----------
def tag_list(request):
    tags = Tag.objects.all()
    return render(request, "myapp/tag_list.html", {"tags": tags})


def tag_create(request):
    if request.method == "POST":
        form = TagForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("tag_list")
    else:
        form = TagForm()
    return render(request, "myapp/tag_form.html", {"form": form})


def tag_detail(request, pk):
    tag = get_object_or_404(Tag, pk=pk)
    posts = tag.posts.select_related("author")  # reverse side
    return render(request, "myapp/tag_detail.html", {"tag": tag, "posts": posts})
