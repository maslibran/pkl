from django.shortcuts import render
from django.http import HttpResponse
# from .models import News , Program, VisiMisi, ProgramActivity, Gallery, Admission  # Import your models here
from . import models
from django.core.paginator import Paginator
from itertools import zip_longest
from django.shortcuts import get_object_or_404, render

# from .models import Profile, Structure, Gallery, Admission  # Import other models as needed

# Create your views here.

def chunked(seq, size):
    seq = list(seq)
    return [seq[i:i+size] for i in range(0, len(seq), size)]

def index(request):
    # Page from the theme 
    latest_news = models.News.objects.order_by('-published_at')[:9]  # Get the latest 3 news items
    gallery_previews = models.Gallery.objects.all()[:9]  # Get the first 3 gallery items

    # def grouper(iterable, n, fillvalue=None):
    #     args = [iter(iterable)] * n
    #     return zip_longest(*args, fillvalue=fillvalue)
    # news_groups = list(grouper(latest_news, 3))  # Group news in sets of 3
    # gallery_groups = list(grouper(gallery_previews, 3))  # Group gallery items in sets of 3
    news_groups = chunked(list(latest_news), 3)
    gallery_groups = chunked(list(gallery_previews), 3)

    return render(request, 'pages/index.html', {
        'news_groups' : news_groups,
        'gallery_groups' : gallery_groups,
    })

def news(request): 
    news_items = models.News.objects.order_by('-published_at')
    paginator = Paginator(news_items, 5)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request, 'pages/news.html', {'page_obj': page_obj})

def profil(request): 
    profil = models.Profile.objects.first()  # Assuming only one profile exists

    return render(request, 'pages/profil.html', {'profil' : profil})

def newsitem(request, news_id):
    try:
        news_item = models.News.objects.get(id=news_id)
    except models.News.DoesNotExist:
        return HttpResponse("News item not found.", status=404)
    
    return render(request, 'pages/news-items.html', {'news_item': news_item})

def programs(request):
    # Load the singleton Program and its related detail models & activities efficiently
    program = (
        models.Program.objects
        .select_related("kb", "tk", "tpa")   # if you use these OneToOne related_names
        .prefetch_related("activities")                     # if SchoolActivity has FK to Program with related_name="activities"
        .first()
    )

    programs = []
    if program is None:
        # Optional: handle empty DB gracefully
        return render(request, "pages/programs.html", {
            "program": None,
            "activity_groups": [],
        })
    
    if program:
        if getattr(program,'kb', None):
            p = program.kb
            programs.append({
                "key" : "kb",
                "title" : getattr(p, "title", "Kelompok Bermain"),
                "description" : getattr(p, "description", ""),
                "schedule" : getattr(p, "schedule", ""),
            })
        if getattr(program,'tk', None):
            p = program.tk
            programs.append({
                "key" : "tk",
                "title" : getattr(p, "title", "Taman Kanak Kanak"),
                "description" : getattr(p, "description", ""),
                "schedule" : getattr(p, "schedule", ""),
            })
        if getattr(program,'tpa', None):
            p = program.tpa
            programs.append({
                "key" : "tpa",
                "title" : getattr(p, "title", "Tempat Penitipan Anak"),
                "description" : getattr(p, "description", ""),
                "schedule" : getattr(p, "schedule", ""),
            })

    # If activities belong to this program
    activities = program.activities.all().order_by("id")  # or whatever ordering you want

    # Group into rows of 3 for the template
    activity_groups = chunked(activities, 3)

    selected_key = request.GET.get("program") or (programs[0]["key"] if programs else None)
    selected_program = next((p for p in programs if p["key"] == selected_key), None)

    return render(request, "pages/programs.html", {
        "program": program,
        "programs": programs,
        "activity_groups": activity_groups,
        "selected_program" : selected_program,
    })

def structure(request):
    structure = (
        models.Structure.objects
        .prefetch_related("guru")   # related_name on Guru FK
        .first()
    )

    teachers = structure.guru.all().order_by("id") if structure else models.Guru.objects.none()

    # Deep-link: pick selected by ?guru=<id> or default to the first
    selected_id = request.GET.get("guru")
    if selected_id:
        selected = teachers.filter(id=selected_id).first() or teachers.first()
    else:
        selected = teachers.first()

    return render(request, "pages/structure.html", {
        "structure": structure,
        "teachers": teachers,
        "selected": selected,
    })

def visimisi(request):
    visi_misi = models.VisiMisi.objects.first()  # Assuming only one row (singleton)
    return render(request, 'pages/visi-misi.html', {'visi_misi': visi_misi})

def galeri(request):
    gallery_list = models.Gallery.objects.all()
    paginator = Paginator(gallery_list, 6)  # Show 12 images per page
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request, 'pages/galeri.html', {'page_obj': page_obj})

def admission(request):
    admission = models.Admission.objects.first()
    return render(request, 'pages/admission.html', {'admission': admission})