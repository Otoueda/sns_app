// (() => {
//     const likeForms = document.querySelectorAll(".post-like");

//     likeForms.forEach((form) => {
//         // フォームの送信を検知
//         form.addEventListener("submit", async (event) => {
//             // フォームの通常の送信（ページの移動）を止める
//             event.preventDefault();

//             const button = form.querySelector(".like-button");
//             const count = form.querySelector(".like-count");

//             button.disabled = true;

//             try{
//                 const response = await fetch(form.action, {
//                     method: "POST",
//                     body: new FormData(form),
//                     headers: {
//                         "X-Requested-With": "XMLHttpRequest",
//                     },
//                 });
                
//                 const data = await response.json();
//                 button.classList.toggle("is-liked", data.is_liked);
//                 if (data.is_liked) {
//                     button.textContent = "♥";
//                     button.classList.toggle("is-like-animating", true)
//                 } else {
//                     button.textContent = "♡";
//                 }
//                 count.textContent = data.like_count;
//             } catch (error) {
//                 console.error(error);
//                 alert("いいねに失敗しました。時間をおいてもう一度お試しください。");
//             } finally { // 成功しても失敗しても最後に実行する
//                 button.disabled = false;
//                 setTimeout(() => {
//                     button.classList.toggle(
//                         "is-like-animating", false
//                     )
//                 }, 3000)
//             }
//         });
//     });
// })();





(() => {
    const postList = document.querySelector("#post-list");

    postList.addEventListener("submit", async (event) => {
        const form = event.target.closest(".post-like");

        if (!form) return;

        event.preventDefault();

        const button = form.querySelector(".like-button");
        const count = form.querySelector(".like-count");

        button.disabled = true;

        try {
            const response = await fetch(form.action, {
                method: "POST",
                body: new FormData(form),
                headers: {
                    "X-Requested-With": "XMLHttpRequest",
                },
            });

            if (!response.ok) {
                throw new Error(`いいねに失敗しました（${response.status}）`);
            }

            const data = await response.json();

            button.classList.toggle("is-liked", data.is_liked);

            if (data.is_liked) {
                button.textContent = "♥";
                button.classList.toggle("is-like-animating", true);
            } else {
                button.textContent = "♡";
            }

            count.textContent = data.like_count;

        } catch (error) {
            console.error(error);
            alert("いいねに失敗しました。時間をおいてもう一度お試しください。");

        } finally {
            button.disabled = false;

            setTimeout(() => {
                button.classList.toggle("is-like-animating", false);
            }, 3000);
        }
    });
})();
