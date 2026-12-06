from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login

from .models import Short
from .forms import ShortUploadForm
from django.contrib.auth.decorators import login_required

@login_required(login_url="/")
def home(request):

    videos = Short.objects.filter(
        content_type="video"
    )

    shorts = Short.objects.filter(
        content_type="short"
    )

    return render(
        request,
        "home.html",
        {
            "videos": videos,
            "shorts": shorts,
        }
    )


@login_required(login_url="/")
def upload_video(request):

    if request.method == "POST":
        form = ShortUploadForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():
            form.save()
            return redirect("/home/")

    else:
        form = ShortUploadForm()

    return render(
        request,
        "upload.html",
        {
            "form": form
        }
    )


def login_view(request):

    if request.method == "POST":

        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)
            return redirect("/home/")

    return render(request, "login.html")