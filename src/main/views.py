from django.shortcuts import render
from django.contrib.admin.views.decorators import staff_member_required
from django.http import HttpResponseForbidden



@staff_member_required
def dashboard(request):
    if not request.user.is_superuser:
        return HttpResponseForbidden("Только для суперпользователей")

    return render(request, 'index.html')


def about(request):
    return render(request, "about.html")


def contact(request):
    return render(request, "HomePage.html")

def banners(request):
    return render(request, "banners.html")

def train(request):
    return render(request, "training.html")



