from django.shortcuts import render
from django.shortcuts import render,redirect, get_object_or_404
from.models import User, Post


def home(request):
    posts = Post.objects.all()
    return render(request, "main/home.html", {"posts": posts})

def postform(request):
    if request.method == "POST":
        Post.objects.create(
            text=request.POST.get("text"),
            image=request.FILES.get("image"),
            post_by=request.user,
        )
        return render (request,"main/home.html")
        

    return render(request,"main/postform.html")

def user(request,user_id):
    account_user=User.objects.get(id=user_id)
    account_user=get_object_or_404(User,id=user_id)
    posts=account_user.posts.all()
    context={
        "account_user":account_user,
        "posts":posts,
    }
    return render(request,"main/user.html", context)

def chat(request):
    friends = User.objects.exclude(id=request.user.id)
    context = {"friends": friends}
    return render(request,"main/chat.html",context)

def room(request,room_id):
    return render(request,"main/room.html")

# Create your views here.
