from django.shortcuts import render, get_object_or_404
from django.core.paginator import Paginator
from django.db.models import Q
from .models import Post, Category

def home(request):
    posts = Post.objects.order_by("-published_date")[:3]
    categories = Category.objects.all()

    context = {
        "posts": posts,
        "categories": categories,
    }
    return render(request, "blog/layout/home.html", context)

def post_list(request):
    search_query = request.GET.get("q", "").strip()
    category_filter = request.GET.get("category", "").strip()

    posts = Post.objects.all().order_by("-published_date")

    if search_query:
        posts = posts.filter(
            Q(title__icontains=search_query) | Q(content__icontains=search_query)
        )

    if category_filter and category_filter.lower() != "all":
        posts = posts.filter(category__name__iexact=category_filter)

    paginator = Paginator(posts, 5)
    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)

    categories = Category.objects.all()

    context = {
        "page_obj": page_obj,
        "categories": categories,
        "search_query": search_query,
        "category_filter": category_filter,
    }
    return render(request, "blog/layout/post_list.html", context)

def post_detail(request, pk):
    post = get_object_or_404(Post, pk=pk)
    return render(request, "blog/layout/post_detail.html", {"post": post})
