from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render

from .models import Chat, ChatRoom, Post, User


@login_required
def home(request):
    posts = Post.objects.select_related("post_by")
    return render(request, "main/home.html", {"posts": posts})


@login_required
def postform(request):
    text = ""
    error = None

    if request.method == "POST":
        text = request.POST.get("text", "").strip()
        image = request.FILES.get("image")

        if not image:
            error = "投稿には画像が必要です"
        elif not text:
            error = "投稿文を入力してください"
        elif len(text) > 200:
            error = "投稿文は200文字以内で入力してください"
        else:
            Post.objects.create(
                text=text,
                image=image,
                post_by=request.user,
            )
            return redirect("home")

    context = {
        "text": text,
        "error": error,
    }
    return render(request, "main/postform.html", context)


@login_required
def user(request, user_id):
    account_user = get_object_or_404(User, pk=user_id)
    context = {
        "account_user": account_user,
        "posts": account_user.posts.all(),
    }
    return render(request, "main/user.html", context)


@login_required
def chat(request):
    friends = User.objects.exclude(pk=request.user.pk).order_by("username")
    return render(request, "main/chat.html", {"friends": friends})


@login_required
def room(request, user_id):
    chat_partner = get_object_or_404(User, pk=user_id)

    # 自分自身とのチャットルームは作らない
    if chat_partner == request.user:
        return redirect("chat")

    # ChatRoom の制約に合わせて、id の小さい方を user1 にする
    user1_id, user2_id = sorted([request.user.pk, chat_partner.pk])
    # チャットルームがあれば取得し、なければ作成する
    chat_room, _ = ChatRoom.objects.get_or_create(
        user1_id=user1_id,
        user2_id=user2_id,
    )

    text = ""
    error = None

    if request.method == "POST":
        text = request.POST.get("text", "").strip()

        if not text:
            error = "チャットを入力してください"
        elif len(text) > 500:
            error = "チャットが長すぎます"
        else:
            Chat.objects.create(
                content=text,
                room=chat_room,
                sent_by=request.user,
            )
            return redirect("room", user_id=chat_partner.pk)

    context = {
        "chat_partner": chat_partner,
        "chats": chat_room.chats.select_related("sent_by"),
        "text": text,
        "error": error,
    }
    return render(request, "main/room.html", context)
