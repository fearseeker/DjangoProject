from django.shortcuts import render
from django.contrib.admin.views.decorators import staff_member_required
from django.http import HttpResponseForbidden

from src.cms.enums import BannerModeType
from src.cms.models import TopBanner, BackgroundBanner, Movie


@staff_member_required
def dashboard(request):
    if not request.user.is_superuser:
        return HttpResponseForbidden("Только для суперпользователей")

    return render(request, 'index.html')


def about(request):
    return render(request, "about.html")


def contact(request):
    banners = (TopBanner.objects.filter(is_active=True, image__isnull=False).order_by('id')[:5])
    background = BackgroundBanner.objects.filter(is_active=True).first()
    movies = Movie.objects.all()
    rotation_speed = banners[0].rotation_speed if banners else 5
    context = {
            'movies': movies,
            'background': background,
            'BannerModeType': BannerModeType,
            'banners': banners,
            'rotation_speed': rotation_speed,
    }

    return render(request, "front/HomePage.html", context)


def banners(request):
    return render(request, "banners.html")

def train(request):
    return render(request, "training.html")



