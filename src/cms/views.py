from django.contrib import messages
from django.core.paginator import Paginator
from django.db import transaction
from django.shortcuts import render, redirect
from django.urls import reverse
from django.shortcuts import get_object_or_404

from .models import *
from .forms import *
from .enums import PromoType, PageType

def at(request):
    return render(request, "pages/dashboard.html")

def base(request):
    return render(request, "base.html")


PROMO_TYPE_TITLES = {
    PromoType.NEWS:  "Новости",
    PromoType.STOCK: "Акции",

}
PAGE_TYPE_TITLES ={
    PageType.ABOUT_CINEMA: "О кинотеатре",
    PageType.KAFE_BAR: "Кафе-бар",
    PageType.VIP_HALL: "Vip-зал",
    PageType.ADVERTISING: "Реклама",
    PageType.CHILD_ROOM: "Детская комната",
    PageType.CONTACT_PAGE: "Контакты",
    PageType.MAIN_PAGE: "Главная страница",
    PageType.USER_PAGE: "Новая страница"
}


def promo_list(request, promo_type):
    promos = Promo.objects.filter(type=promo_type).order_by("-id")
    context = {
        "promos": promos,
        "promo_type": promo_type,
        "title": PROMO_TYPE_TITLES.get(promo_type, ""),
    }
    return render(request, "cms/promo_list.html", context)

@transaction.atomic
def news_add(request):
    PROMO_PREFIX = 'promo'
    SEO_PREFIX = 'seo'
    GALLERY_PREFIX = 'gallery'
    promo_type = PromoType.NEWS

    if request.method == "POST":
        form = PromoForm(request.POST, request.FILES, prefix=PROMO_PREFIX)
        seo_form = SEOForm(request.POST, prefix=SEO_PREFIX)
        formset = GalleryFormSet(request.POST, request.FILES, queryset=Gallery.objects.none(), prefix=GALLERY_PREFIX)

        if form.is_valid() and seo_form.is_valid() and formset.is_valid():
            seo = seo_form.save()

            promo = form.save(commit=False)
            promo.type = promo_type
            promo.seo = seo
            promo.save()

            for f in formset.forms:
                cd = getattr(f, "cleaned_data", None)
                if not cd:
                    continue
                if cd.get("DELETE"):
                    continue
                if not cd.get("image"):
                    continue
                if getattr(f, "instance", None) and f.instance.pk:
                    f.save()
                else:
                    new_img = f.save()
                    promo.image.add(new_img)

            return redirect("news_page")
    else:
        form = PromoForm(prefix=PROMO_PREFIX)
        seo_form = SEOForm(prefix=SEO_PREFIX)
        formset = GalleryFormSet(queryset=Gallery.objects.none(), prefix=GALLERY_PREFIX)

    context = {
        "form": form,
        "seo_form": seo_form,
        "formset": formset,
        "promo_type": promo_type,
        "title": f"Создать {PROMO_TYPE_TITLES[promo_type]}",
        "edit_mode": False,
        "promo_prefix": PROMO_PREFIX,
        "seo_prefix": SEO_PREFIX,
        "gallery_prefix": GALLERY_PREFIX,
    }
    return render(request, "cms/promo_form.html", context)

@transaction.atomic
def news_edit(request, pk):
    PROMO_PREFIX = 'promo'
    SEO_PREFIX = 'seo'
    GALLERY_PREFIX = 'gallery'
    promo_type = PromoType.NEWS

    promo = get_object_or_404(Promo, pk=pk, type=promo_type)

    if request.method == "POST":
        form = PromoForm(request.POST, request.FILES, instance=promo, prefix=PROMO_PREFIX)
        seo_form = SEOForm(request.POST, instance=getattr(promo, "seo", None), prefix=SEO_PREFIX)
        formset = GalleryFormSet(request.POST, request.FILES, queryset=promo.image.all(), prefix=GALLERY_PREFIX)

        if form.is_valid() and seo_form.is_valid() and formset.is_valid():
            promo = form.save(commit=False)
            promo.type = promo_type
            promo.save()

            seo = seo_form.save()
            if promo.seo_id != seo.id:
                promo.seo = seo
                promo.save()

            for f in formset.forms:
                cd = getattr(f, "cleaned_data", None)
                if not cd:
                    continue
                obj = f.instance if getattr(f, "instance", None) and f.instance.pk else None

                if cd.get("DELETE") and obj is not None:
                    try:
                        promo.image.remove(obj)
                    except Exception:
                        pass
                    obj.delete()
                    continue

                if not cd.get("image"):
                    continue

                if obj is not None:
                    f.save()
                else:
                    new_gallery = f.save()
                    promo.image.add(new_gallery)

            return redirect("news_page")
    else:
        form = PromoForm(instance=promo, prefix=PROMO_PREFIX)
        seo_form = SEOForm(instance=getattr(promo, "seo", None), prefix=SEO_PREFIX)
        formset = GalleryFormSet(queryset=promo.image.all(), prefix=GALLERY_PREFIX)

    context = {
        "form": form,
        "seo_form": seo_form,
        "formset": formset,
        "promo_type": promo_type,
        "title": f"Редактировать новость: {promo.title}",
        "edit_mode": True,
        "promo_prefix": PROMO_PREFIX,
        "seo_prefix": SEO_PREFIX,
        "gallery_prefix": GALLERY_PREFIX,
    }
    return render(request, "cms/promo_form.html", context)

@transaction.atomic
def stock_add(request):
    PROMO_PREFIX = 'promo'
    SEO_PREFIX = 'seo'
    GALLERY_PREFIX = 'gallery'
    promo_type = PromoType.STOCK

    if request.method == "POST":
        form = PromoForm(request.POST, request.FILES, prefix=PROMO_PREFIX)
        seo_form = SEOForm(request.POST, prefix=SEO_PREFIX)
        formset = GalleryFormSet(request.POST, request.FILES, queryset=Gallery.objects.none(), prefix=GALLERY_PREFIX)

        if form.is_valid() and seo_form.is_valid() and formset.is_valid():
            seo = seo_form.save()

            promo = form.save(commit=False)
            promo.type = promo_type
            promo.seo = seo
            promo.save()

            for f in formset.forms:
                cd = getattr(f, "cleaned_data", None)
                if not cd:
                    continue
                if cd.get("DELETE"):
                    continue
                if not cd.get("image"):
                    continue
                if getattr(f, "instance", None) and f.instance.pk:
                    f.save()
                else:
                    new_img = f.save()
                    promo.image.add(new_img)

            return redirect("stocks_page")
    else:
        form = PromoForm(prefix=PROMO_PREFIX)
        seo_form = SEOForm(prefix=SEO_PREFIX)
        formset = GalleryFormSet(queryset=Gallery.objects.none(), prefix=GALLERY_PREFIX)

    context = {
        "form": form,
        "seo_form": seo_form,
        "formset": formset,
        "promo_type": promo_type,
        "title": f"Создать {PROMO_TYPE_TITLES[promo_type]}",
        "edit_mode": False,
        "promo_prefix": PROMO_PREFIX,
        "seo_prefix": SEO_PREFIX,
        "gallery_prefix": GALLERY_PREFIX,
    }
    return render(request, "cms/promo_form.html", context)

def news_delete(request, pk):
    promo = get_object_or_404(Promo, pk=pk, type=PromoType.NEWS)
    promo.delete()
    return redirect("news_page")

@transaction.atomic
def stock_edit(request, pk):
    PROMO_PREFIX = 'promo'
    SEO_PREFIX = 'seo'
    GALLERY_PREFIX = 'gallery'
    promo_type = PromoType.STOCK

    promo = get_object_or_404(Promo, pk=pk, type=promo_type)

    if request.method == "POST":
        form = PromoForm(request.POST, request.FILES, instance=promo, prefix=PROMO_PREFIX)
        seo_form = SEOForm(request.POST, instance=getattr(promo, "seo", None), prefix=SEO_PREFIX)
        formset = GalleryFormSet(request.POST, request.FILES, queryset=promo.image.all(), prefix=GALLERY_PREFIX)

        if form.is_valid() and seo_form.is_valid() and formset.is_valid():
            promo = form.save(commit=False)
            promo.type = promo_type
            promo.save()

            seo = seo_form.save()
            if promo.seo_id != seo.id:
                promo.seo = seo
                promo.save()

            for f in formset.forms:
                cd = getattr(f, "cleaned_data", None)
                if not cd:
                    continue
                obj = f.instance if getattr(f, "instance", None) and f.instance.pk else None

                if cd.get("DELETE") and obj is not None:
                    try:
                        promo.image.remove(obj)
                    except Exception:
                        pass
                    obj.delete()
                    continue

                if not cd.get("image"):
                    continue

                if obj is not None:
                    f.save()
                else:
                    new_gallery = f.save()
                    promo.image.add(new_gallery)

            return redirect("stocks_page")
    else:
        form = PromoForm(instance=promo, prefix=PROMO_PREFIX)
        seo_form = SEOForm(instance=getattr(promo, "seo", None), prefix=SEO_PREFIX)
        formset = GalleryFormSet(queryset=promo.image.all(), prefix=GALLERY_PREFIX)

    context = {
        "form": form,
        "seo_form": seo_form,
        "formset": formset,
        "promo_type": promo_type,
        "title": f"Редактировать акцию: {promo.title}",
        "edit_mode": True,
        "promo_prefix": PROMO_PREFIX,
        "seo_prefix": SEO_PREFIX,
        "gallery_prefix": GALLERY_PREFIX,
    }
    return render(request, "cms/promo_form.html", context)

def stock_delete(request, pk):
    promo = get_object_or_404(Promo, pk=pk, type=PromoType.STOCK)
    promo.delete()
    return redirect("stocks_page")


SYSTEM_PAGE_TYPES = ['MP', 'C', 'KB', 'VH', 'AD', 'CR', 'CP']
def page_list(request):
    pages = Page.objects.select_related('seo').all().order_by('-id')

    page_type_filter = request.GET.get('type', '')
    if page_type_filter:
        pages = pages.filter(type=page_type_filter)
    paginator = Paginator(pages, 10)
    page_number = request.GET.get('page', 1)
    page_obj = paginator.get_page(page_number)

    context = {
        'page_obj': page_obj,
        'page_types': PageType.choices,
        'current_type': page_type_filter,
        'system_page_types': SYSTEM_PAGE_TYPES,
    }

    return render(request, 'cms/page_list.html', context)

@transaction.atomic
def page_add_user(request):
    PAGE_PREFIX = 'page'
    SEO_PREFIX = 'seo'
    GALLERY_PREFIX = 'gallery'

    if request.method == "POST":
        form = PageForm(request.POST, request.FILES, prefix=PAGE_PREFIX)
        seo_form = SEOForm(request.POST, prefix=SEO_PREFIX)
        formset = PageGalleryFormSet(
            request.POST, request.FILES,
            queryset=Gallery.objects.none(),
            prefix=GALLERY_PREFIX
        )

        if form.is_valid() and seo_form.is_valid() and formset.is_valid():
            seo = seo_form.save()
            page = form.save(commit=False)
            page.type = PageType.USER_PAGE
            page.seo = seo
            page.save()
            for f in formset.forms:
                cd = getattr(f, "cleaned_data", None)
                if not cd or cd.get("DELETE"):
                    continue
                image = cd.get("image")
                if not image:
                    continue
                if getattr(f, "instance", None) and f.instance.pk:
                    f.save()
                else:
                    new_gallery = f.save()
                    page.image_gallery.add(new_gallery)

            return redirect("page_list")

    else:
        form = PageForm(prefix=PAGE_PREFIX)
        seo_form = SEOForm(prefix=SEO_PREFIX)
        formset = PageGalleryFormSet(queryset=Gallery.objects.none(), prefix=GALLERY_PREFIX)

    context = {
        "form": form,
        "seo_form": seo_form,
        "formset": formset,
        "contact_formset": None,
        "page_type": PageType.USER_PAGE,
        "title": "Создать новую страницу",
        "edit_mode": False,
        "page_prefix": PAGE_PREFIX,
        "seo_prefix": SEO_PREFIX,
        "gallery_prefix": GALLERY_PREFIX,
        "contact_prefix": None,
    }
    return render(request, "cms/page_form.html", context)


@transaction.atomic
def page_edit(request, pk):
    page = get_object_or_404(Page, pk=pk)

    PAGE_PREFIX = 'page'
    SEO_PREFIX = 'seo'
    GALLERY_PREFIX = 'gallery'

    seo = page.seo

    if request.method == "POST":
        form = PageForm(request.POST, request.FILES, instance=page, prefix=PAGE_PREFIX)
        seo_form = SEOForm(request.POST, instance=seo, prefix=SEO_PREFIX)
        formset = PageGalleryFormSet(
            request.POST, request.FILES,
            queryset=page.image_gallery.all(),
            prefix=GALLERY_PREFIX
        )

        if form.is_valid() and seo_form.is_valid() and formset.is_valid():
            seo = seo_form.save()
            page = form.save(commit=False)
            page.seo = seo
            page.save()
            for f in formset.forms:
                cd = getattr(f, "cleaned_data", None)
                if not cd:
                    continue

                obj = f.instance if getattr(f, "instance", None) and f.instance.pk else None
                if cd.get("DELETE") and obj is not None:
                    try:
                        page.image_gallery.remove(obj)
                        obj.delete()
                    except Exception:
                        pass
                    continue
                if not cd.get("image"):
                    continue

                if obj is not None:
                    f.save()
                else:
                    new_gallery = f.save()
                    page.image_gallery.add(new_gallery)

            return redirect("page_list")

    else:
        form = PageForm(instance=page, prefix=PAGE_PREFIX)
        seo_form = SEOForm(instance=seo, prefix=SEO_PREFIX)
        formset = PageGalleryFormSet(
            queryset=page.image_gallery.all(),
            prefix=GALLERY_PREFIX
        )

    context = {
        "form": form,
        "seo_form": seo_form,
        "formset": formset,
        "title": f"Редактировать: {page.title}",
        "edit_mode": True,
        "page_prefix": PAGE_PREFIX,
        "seo_prefix": SEO_PREFIX,
        "gallery_prefix": GALLERY_PREFIX,
    }
    return render(request, "cms/page_form.html", context)

@transaction.atomic
def main_page_edit(request):
    home = HomePage.objects.select_related("seo").first()
    seo = home.seo

    if request.method == "POST":
        home_form = MainPage(request.POST, instance=home)
        seo_form = SEOForm(request.POST, instance=seo)

        if home_form.is_valid() and seo_form.is_valid():
            home_form.save()
            seo_form.save()
            return redirect("page_list")

    else:
        home_form = MainPage(instance=home)
        seo_form = SEOForm(instance=seo)

    context = {
        "title": "Главная страница",
        "home_form": home_form,
        "seo_form": seo_form,
    }
    return render(request, "cms/main_page_form.html", context)


@transaction.atomic
def contact_page_edit(request):
    page = Page.objects.filter(type=PageType.CONTACT_PAGE).first()
    if not page:
        return redirect("page_list")

    seo = page.seo
    contact_page, created = ContactPage.objects.get_or_create(seo=seo)
    first_block = contact_page.block_p.order_by('id').first()

    if request.method == "POST":
        seo_form = SEOForm(request.POST, instance=seo)
        contact_formset = ContactBlockFormSet(
            request.POST,
            request.FILES,
            queryset=contact_page.block_p.all(),
            prefix="cinema",
        )

        if seo_form.is_valid() and contact_formset.is_valid():
            seo_form.save()
            saved_objs = contact_formset.save()
            for obj in getattr(contact_formset, "deleted_objects", []):
                if first_block and obj.pk == first_block.pk:
                    continue
                if contact_page.block_p.filter(pk=obj.pk).exists():
                    contact_page.block_p.remove(obj)
                try:
                    obj.delete()
                except Exception:
                    pass
            for obj in saved_objs:
                is_meaningful = False
                if getattr(obj, "cinema_name", None):
                    is_meaningful = True
                if getattr(obj, "address", None):
                    is_meaningful = True
                if getattr(obj, "geo", None):
                    is_meaningful = True
                if not is_meaningful:
                    try:
                        obj.delete()
                    except Exception:
                        pass
                    continue
                if not contact_page.block_p.filter(pk=obj.pk).exists():
                    contact_page.block_p.add(obj)
            return redirect("page_list")
        else:
            print("SEO form errors:", seo_form.errors)
            print("Formset errors:", contact_formset.errors)
    else:
        seo_form = SEOForm(instance=seo)
        contact_formset = ContactBlockFormSet(
            queryset=contact_page.block_p.all(),
            prefix="cinema",
        )

    context = {
        "title": f"Редактировать: {page.title}",
        "seo_form": seo_form,
        "contact_formset": contact_formset,
    }
    return render(request, "cms/contact_page_form.html", context)

def page_delete(request, pk):
    page = get_object_or_404(Page, pk=pk)
    page.delete()
    return redirect('page_list')


@transaction.atomic
def hall_add(request):
    HALL_PREFIX = 'hall'
    SEO_PREFIX = 'seo'
    GALLERY_PREFIX = 'gallery'

    if request.method == 'POST':
        hall_form = HallPage(request.POST, request.FILES, prefix=HALL_PREFIX)
        seo_form = SEOForm(request.POST, request.FILES, prefix=SEO_PREFIX)
        formset = HallPageFormSet(request.POST, request.FILES, queryset=Gallery.objects.none(), prefix=GALLERY_PREFIX)

        if hall_form.is_valid() and seo_form.is_valid() and formset.is_valid():
            seo_obj = seo_form.save()
            hall_obj = hall_form.save(commit=False)
            hall_obj.seo = seo_obj
            hall_obj.save()
            hall_form.save_m2m()

            gallery_instances = formset.save(commit=False)
            for gi in gallery_instances:
                gi.save()
                hall_obj.gallery.add(gi)

            for obj in formset.deleted_objects:
                hall_obj.gallery.remove(obj)
                obj.delete()

            messages.success(request, 'Зал успешно создан.')
            gallery_qs = hall_obj.gallery.all()
            formset = HallPageFormSet(queryset=gallery_qs, prefix=GALLERY_PREFIX)

            return redirect('hall_edit', pk=hall_obj.pk)
        else:
            messages.error(request, 'Пожалуйста, исправьте ошибки в форме.')
    else:
        hall_form = HallPage(prefix=HALL_PREFIX)
        seo_form = SEOForm(prefix=SEO_PREFIX)
        formset = HallPageFormSet(queryset=Gallery.objects.none(), prefix=GALLERY_PREFIX)

    context = {
        'hall_form': hall_form,
        'seo_form': seo_form,
        'gallery_formset': formset,
    }
    return render(request, 'cms/hall_form.html', context)


@transaction.atomic
def hall_edit(request, pk):
    HALL_PREFIX = 'hall'
    SEO_PREFIX = 'seo'
    GALLERY_PREFIX = 'gallery'

    hall_obj = get_object_or_404(Hall, pk=pk)
    gallery_qs = hall_obj.gallery.all()

    if request.method == 'POST':
        hall_form = HallPage(request.POST, request.FILES, instance=hall_obj, prefix=HALL_PREFIX)
        seo_form = SEOForm(request.POST, request.FILES, instance=hall_obj.seo, prefix=SEO_PREFIX)
        formset = HallPageFormSet(request.POST, request.FILES, queryset=gallery_qs, prefix=GALLERY_PREFIX)

        if hall_form.is_valid() and seo_form.is_valid() and formset.is_valid():
            seo_obj = seo_form.save()
            hall_obj = hall_form.save(commit=False)
            hall_obj.seo = seo_obj
            hall_obj.save()

            gallery_instances = formset.save(commit=False)
            for gi in gallery_instances:
                gi.save()
                hall_obj.gallery.add(gi)

            for obj in formset.deleted_objects:
                hall_obj.gallery.remove(obj)
                obj.delete()

            messages.success(request, 'Зал успешно обновлён.')
            return redirect('cinema_add')
        else:
            messages.error(request, 'Пожалуйста, исправьте ошибки в форме.')
    else:
        hall_form = HallPage(instance=hall_obj, prefix=HALL_PREFIX)
        seo_form = SEOForm(instance=hall_obj.seo, prefix=SEO_PREFIX)
        formset = HallPageFormSet(queryset=gallery_qs, prefix=GALLERY_PREFIX)

    context = {
        'hall': hall_obj,
        'hall_form': hall_form,
        'seo_form': seo_form,
        'gallery_formset': formset,
    }
    return render(request, 'cms/hall_form.html', context)

def hall_delete(request, pk):
    hall = get_object_or_404(Hall, pk=pk)
    hall.delete()
    messages.success(request, 'Зал удалён.')
    return redirect('cinema_add')


def cinema_list(request):
    cinemas = Cinema.objects.all()
    return render(request, 'cms/cinema_list.html', {'cinemas': cinemas})

@transaction.atomic
def cinema_add(request):
    CINEMA_PREFIX = 'cinema'
    SEO_PREFIX = 'seo'
    GALLERY_PREFIX = 'gallery'
    gallery_qs = Gallery.objects.none()

    if request.method == 'POST':
        cinema_form = CinemaPage(request.POST, request.FILES, prefix=CINEMA_PREFIX)
        seo_form = SEOForm(request.POST, request.FILES, prefix=SEO_PREFIX)
        gallery_formset = CinemaPageFormSet(request.POST, request.FILES, queryset=gallery_qs, prefix=GALLERY_PREFIX)
        if cinema_form.is_valid() and seo_form.is_valid() and gallery_formset.is_valid():
            seo_obj = seo_form.save()
            cinema_obj = cinema_form.save(commit=False)
            cinema_obj.seo = seo_obj
            cinema_obj.save()
            gallery_instances = gallery_formset.save(commit=False)
            for gi in gallery_instances:
                gi.hall = cinema_obj
                gi.save()
            for obj in gallery_formset.deleted_objects:
                obj.delete()

            messages.success(request, 'Кинотеатр успешно создан.')
            return redirect('cinema_list')
        else:
            messages.error(request, 'Пожалуйста, исправьте ошибки в форме.')
    else:
        cinema_form = CinemaPage(prefix=CINEMA_PREFIX)
        seo_form = SEOForm(prefix=SEO_PREFIX)
        gallery_formset = CinemaPageFormSet(queryset=gallery_qs, prefix=GALLERY_PREFIX)
    halls = Hall.objects.all().order_by('name')

    context = {
        'cinema_form': cinema_form,
        'seo_form': seo_form,
        'gallery_formset': gallery_formset,
        'halls': halls,
    }
    return render(request, 'cms/cinema_form.html', context)

def movie_list(request):
    movies = Movie.objects.all()
    context = {
        'movies': movies,
    }
    return render(request, 'cms/movie_list.html', context)

@transaction.atomic
def movie_add(request):
    MOVIE_PREFIX = 'movie'
    GALLERY_PREFIX = 'gallery'
    SEO_PREFIX = 'seo'

    gallery_qs = Gallery.objects.none()

    if request.method == 'POST':
        movie_form = MoviePage(request.POST, request.FILES, prefix=MOVIE_PREFIX)
        seo_form = SEOForm(request.POST, request.FILES, prefix=SEO_PREFIX)
        gallery_formset = MoviePageFormSet(request.POST, request.FILES, queryset=gallery_qs, prefix=GALLERY_PREFIX)

        if movie_form.is_valid() and seo_form.is_valid() and gallery_formset.is_valid():
            seo_obj = seo_form.save()
            movie_obj = movie_form.save(commit=False)
            main_photo = movie_form.cleaned_data.get('main_photo')
            if main_photo:
                movie_obj.main_photo = main_photo
            movie_obj.seo = seo_obj
            movie_obj.save()
            for f in gallery_formset.forms:
                cd = getattr(f, 'cleaned_data', None)
                if not cd:
                    continue
                if cd.get('DELETE'):
                    inst = getattr(f, 'instance', None)
                    if inst and inst.pk:
                        try:
                            movie_obj.gallery.remove(inst)
                        except Exception:
                            pass
                        try:
                            inst.delete()
                        except Exception:
                            pass
                    continue
                if not cd.get('image'):
                    continue
                if getattr(f, 'instance', None) and f.instance.pk:
                    f.save()
                    try:
                        movie_obj.gallery.add(f.instance)
                    except Exception:
                        pass
                else:
                    new_img = f.save()
                    try:
                        movie_obj.gallery.add(new_img)
                    except Exception:
                        pass

            messages.success(request, 'Фильм успешно создан.')
            return redirect('movie_form')
        else:
            messages.error(request, 'Пожалуйста, исправьте ошибки в форме.')
    else:
        seo_form = SEOForm(prefix=SEO_PREFIX)
        movie_form = MoviePage(prefix=MOVIE_PREFIX)
        gallery_formset = MoviePageFormSet(queryset=gallery_qs, prefix=GALLERY_PREFIX)

    context = {
        'movie_form': movie_form,
        'gallery_formset': gallery_formset,
        'seo_form': seo_form,
        'movie_prefix': MOVIE_PREFIX,
        'seo_prefix': SEO_PREFIX,
        'gallery_prefix': GALLERY_PREFIX,
    }
    return render(request, 'cms/movie_form.html', context)


def banner_manage(request, banner_id=None):
    pass