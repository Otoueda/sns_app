(() => {
    const commentForm = document.querySelector(".comment_form");

    commentForm.addEventListener("submit", async (event) => {
        event.preventDefault();

        const button = document.querySelector(".comment-send-button")
        button.disabled = true;

        try{
            const response = await fetch(commentForm.action, {
                method: "POST",
                body: new FormData(commentForm),
                headers: {
                    "X-Requested-With": "XMLHttpRequest",
                },
            });
            
            const data = await response.json();
            const commentTable = document.createElement('tr');
            const commentElement = document.createElement('td');
            const usernameElement = document.createElement('td');
            commentElement.textContent = data.text;
            usernameElement.textContent = data.sent_by;

            const comments = document.querySelector("#comments");

            commentTable.appendChild(commentElement);
            commentTable.appendChild(usernameElement);
            comments.appendChild(commentTable);
            
        } catch (error) {
            console.error(error);
            alert("コメント送信に失敗しました。時間をおいてもう一度お試しください。");
        } finally { 
            button.disabled = false;
            const commentInput = document.querySelector("#comment-input");
            commentInput.value = "";
        }
    });
})();