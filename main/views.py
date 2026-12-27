from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from.models import User, Post, Like, ChatRoom, Chat


def home(request):
    posts = Post.objects.all()
    liked_post_ids = Like.objects.filter(like_by=request.user).values_list(
        "like_to_id", flat=True
    )
    context = {
        "posts" : posts,
        "liked_post_ids" : liked_post_ids
    }
    return render(request, "main/home.html", context)

def postform(request):
    if request.method == "POST":
        Post.objects.create(
            text=request.POST.get("text"),
            image=request.FILES.get("image"),
            post_by=request.user,
        )
        return redirect("home")
        

    return render(request,"main/postform.html")

def user(request,user_id):
    account_user=get_object_or_404(User,id=user_id)
    posts=account_user.posts.all()
    sort =request.GET.get("sort","new")
    if sort == "old":
        posts = posts.order_by("post_at")
    else:
        sort = "new"
        posts = posts.order_by("-post_at")
    context={
        "account_user":account_user,
        "posts":posts,
        "sort":sort,
    }
    return render(request,"main/user.html", context)

def chat(request):
    friends = User.objects.exclude(id=request.user.id)
    context = {"friends": friends}
    return render(request,"main/chat.html",context)

def chat_room(request, user_id):
    chat_partner = get_object_or_404(User, pk=user_id)
    if request.user == chat_partner:
        return redirect("chat")

@login_required
@require_POST
def like(request,post_id):
    post = get_object_or_404(Post,pk=post_id)
    likes = Like.objects.filter(like_by=request.user, like_to=post)
    if likes.exists():
        likes.delete()
        is_liked = False
    else:
        Like.objects.create(like_by=request.user, like_to=post)
        is_liked = True

    # Json形式のデータを返す
    if request.headers.get("X-Requested-With") == "XMLHttpRequest":
        return JsonResponse(
            {
                "is_liked": is_liked,
                "like_count": post.likes.count(),
            }
        )
    return redirect("home")

# Create your views here.
