(() => {
    const bookmarkForms = document.querySelectorAll(".post-bookmark");
    console.log(bookmarkForms)

    bookmarkForms.forEach((form) => {
        // フォームの送信を検知
        form.addEventListener("submit", async (event) => {
            // フォームの通常の送信（ページの移動）を止める
            event.preventDefault();

            const button = form.querySelector(".bookmark-button");

            button.disabled = true;

            try{
                const response = await fetch(form.action, {
                    method: "POST",
                    body: new FormData(form),
                    headers: {
                        "X-Requested-With": "XMLHttpRequest",
                    },
                });
                
                const data = await response.json();
                console.log(data);
                button.classList.toggle("is-bookmarked", data.is_bookmarked);
                if (data.is_bookmarked) {
                    button.textContent = "★";
                    button.classList.toggle("is-bookmark-animating", true)
                } else {
                    button.textContent = "☆";
                }
            } catch (error) {
                console.error(error);
                alert("ブックマークに失敗しました。時間をおいてもう一度お試しください。");
            } finally { // 成功しても失敗しても最後に実行する
                button.disabled = false;
                setTimeout(() => {
                    button.classList.toggle(
                        "is-bookmark-animating", false
                    )
                }, 3000)
            }
        });
    });
})();