import shutil
import tempfile
from io import BytesIO

from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase, override_settings
from django.urls import reverse
from PIL import Image

from .models import Chat, ChatRoom, Post, User

MEDIA_ROOT = tempfile.mkdtemp()


def make_image():
    buffer = BytesIO()
    Image.new("RGB", (4, 4)).save(buffer, "PNG")
    return SimpleUploadedFile("test.png", buffer.getvalue(), "image/png")


@override_settings(MEDIA_ROOT=MEDIA_ROOT)
class ViewTests(TestCase):
    @classmethod
    def tearDownClass(cls):
        super().tearDownClass()
        shutil.rmtree(MEDIA_ROOT, ignore_errors=True)

    def setUp(self):
        self.hanako = User.objects.create_user("hanako")
        self.taro = User.objects.create_user("taro")
        self.akira = User.objects.create_user("akira")
        self.client.force_login(self.taro)

    def test_login_required(self):
        self.client.logout()
        for name, args in [
            ("home", []),
            ("postform", []),
            ("user", [self.taro.pk]),
            ("chat", []),
            ("room", [self.hanako.pk]),
        ]:
            with self.subTest(name=name):
                url = reverse(name, args=args)
                self.assertRedirects(
                    self.client.get(url), f"{reverse('admin:login')}?next={url}"
                )

    def test_home(self):
        self.assertEqual(self.client.get(reverse("home")).status_code, 200)
        Post.objects.create(text="1行目\n2行目", image=make_image(), post_by=self.hanako)
        response = self.client.get(reverse("home"))
        self.assertContains(response, "1行目<br>2行目")

    def test_existing_post_without_image(self):
        # 画像なしの投稿がすでに保存されていても、エラーにならない
        Post.objects.create(text="画像なし", post_by=self.hanako)
        self.assertContains(self.client.get(reverse("home")), "画像なし")
        response = self.client.get(reverse("user", args=[self.hanako.pk]))
        self.assertEqual(response.status_code, 200)

    def test_post_success(self):
        response = self.client.post(
            reverse("postform"), {"text": "あ" * 200, "image": make_image()}
        )
        self.assertRedirects(response, reverse("home"))
        self.assertEqual(Post.objects.get().post_by, self.taro)

    def test_post_errors(self):
        url = reverse("postform")
        response = self.client.post(url, {"text": "残る文章"})
        self.assertContains(response, "投稿には画像が必要です")
        self.assertContains(response, "残る文章")
        for data, message in [
            ({}, "投稿文を入力してください"),
            ({"text": " 　\n"}, "投稿文を入力してください"),
            ({"text": "あ" * 201}, "投稿文は200文字以内で入力してください"),
        ]:
            with self.subTest(message=message, data=data):
                response = self.client.post(url, {**data, "image": make_image()})
                self.assertContains(response, message)
        self.assertFalse(Post.objects.exists())

    def test_account(self):
        response = self.client.get(reverse("user", args=[self.hanako.pk]))
        self.assertContains(response, "hanako")
        self.assertContains(response, "まだ投稿がありません")
        self.assertEqual(self.client.get(reverse("user", args=[9999])).status_code, 404)

    def test_chat_list(self):
        response = self.client.get(reverse("chat"))
        self.assertCountEqual(response.context["friends"], [self.akira, self.hanako])
        User.objects.exclude(pk=self.taro.pk).delete()
        self.assertEqual(self.client.get(reverse("chat")).status_code, 200)

    def test_room_invalid_partner(self):
        self.assertEqual(self.client.get(reverse("room", args=[9999])).status_code, 404)
        self.assertRedirects(
            self.client.get(reverse("room", args=[self.taro.pk])), reverse("chat")
        )

    def test_room_is_shared_by_two_users(self):
        # 自分より id が小さい相手・大きい相手のどちらでも、同じルームを使う
        url = reverse("room", args=[self.hanako.pk])
        self.assertContains(self.client.get(url), "まだメッセージがありません")
        self.assertRedirects(self.client.post(url, {"text": "こんにちは"}), url)

        self.client.force_login(self.hanako)
        url = reverse("room", args=[self.taro.pk])
        self.client.post(url, {"text": "返事"})
        response = self.client.get(url)
        self.assertEqual(
            [chat.content for chat in response.context["chats"]], ["こんにちは", "返事"]
        )
        self.assertContains(response, 'class="chat-message my-message"', count=1)
        self.assertEqual(ChatRoom.objects.count(), 1)

    def test_room_errors(self):
        url = reverse("room", args=[self.hanako.pk])
        self.assertContains(self.client.post(url, {"text": "  "}), "チャットを入力してください")
        response = self.client.post(url, {"text": "あ" * 501})
        self.assertContains(response, "チャットが長すぎます")
        self.assertContains(response, "あ" * 501)
        self.assertFalse(Chat.objects.exists())
