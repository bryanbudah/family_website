from django.shortcuts import render, redirect
from django.http import JsonResponse
from django.utils.timezone import localtime
from .models import Gallery, Article
from .forms import GalleryForm, ArticleForm

def index(request):
    images = Gallery.objects.all().order_by('-uploaded_at')
    articles = Article.objects.all().order_by('-created_at')

    if request.method == "POST":
        # IMAGE UPLOAD
        if 'upload_image' in request.POST:
            form = GalleryForm(request.POST, request.FILES)
            if form.is_valid():
                gallery = form.save()
                if request.headers.get("x-requested-with") == "XMLHttpRequest":
                    return JsonResponse({
                        "success": True,
                        "image_url": gallery.image.url,
                        "caption": gallery.caption or ""
                    })
                return redirect('home')
            else:
                if request.headers.get("x-requested-with") == "XMLHttpRequest":
                    return JsonResponse({"success": False, "errors": form.errors}, status=400)

        # ARTICLE UPLOAD
        elif 'upload_article' in request.POST:
            form = ArticleForm(request.POST)
            if form.is_valid():
                article = form.save()
                if request.headers.get("x-requested-with") == "XMLHttpRequest":
                    return JsonResponse({
                        "success": True,
                        "title": article.title,
                        "content": article.content,
                        "created_at": localtime(article.created_at).strftime("%b %d, %Y %H:%M")
                    })
                return redirect('home')
            else:
                if request.headers.get("x-requested-with") == "XMLHttpRequest":
                    return JsonResponse({"success": False, "errors": form.errors}, status=400)

    # GET request fallback
    return render(request, "home/index.html", {
        "images": images,
        "articles": articles,
        "gallery_form": GalleryForm(),
        "article_form": ArticleForm()
    })
