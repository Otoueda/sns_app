(() => {
    const searchForm = document.querySelector("#hashtag-search-form");
    const searchInput = searchForm.querySelector("input[name='q']");
    const postList = document.querySelector("#post-list");
    
    const showPosts = (posts) => {
        postList.innerHTML = "";

        if (posts.length === 0) {
            const empty = document.createElement("p");
            empty.classList.add("empty-posts");
            empty.textContent = "当てはまるハッシュタグがありません";
            postList.append(empty);
            return;
        }

        posts.forEach((post) => {
            const article = document.createElement("article");
            article.classList.add("post-card");

            const userlink = document.createElement("a");
            userlink.href = post.user_url;
            userlink.textContent = post.username;
            userlink.classList.add("post-user");

            const caption = document.createElement("p");
            caption.textContent = post.text;
            caption.classList.add("post-caption");

            if (post.image) {
                const image = document.createElement("img");
                image.src = post.image;
                image.alt = "投稿画像";
                image.classList.add("post-image")

                article.append(image);
            }

            const hashtagList = document.createElement("div");
            hashtagList.classList.add("post-hashtags");

            post.hashtag.forEach((tag) => {
                const hashtag = document.createElement("span");
                hashtag.textContent = `#${tag}`;
                hashtag.classList.add("post-hashtag");
                
                hashtagList.append(hashtag);
            });

            const likeForm = document.createElement("form");
            likeForm.method = "post";
            likeForm.action = `/sns_app/post/${post.id}/like`;
            likeForm.classList.add("post-like");
            
            const csrfToken = document.querySelector(
                "input[name='csrfmiddlewaretoken']"
            ).value;

            const csrfInput = document.createElement("input");
            csrfInput.type = "hidden";
            csrfInput.name = "csrfmiddlewaretoken";
            csrfInput.value = csrfToken;

            const likeButton = document.createElement("button");
            likeButton.type = "submit";
            likeButton.classList.add("like-button");

            if (post.is_liked) {
                likeButton.classList.add("is-liked");
                likeButton.textContent = "♥";
            } else {
                likeButton.textContent = "♡"
            }

            const likeCount = document.createElement("span");
            likeCount.classList.add("like-count");
            likeCount.textContent = post.like_Count;

            likeForm.append(csrfInput);
            likeForm.append(likeButton);
            likeForm.append(likeCount);

            article.append(userlink);
            article.append(caption);
            article.append(hashtagList);
            article.append(likeForm);

            postList.append(article);
        });
    };

    const searchPosts = async () => {
        const param = new URLSearchParams({ q: searchInput.value });
        const url = `${searchForm.dataset.searchUrl}?${param}`;

        try {
            const response = await fetch(url);
            if (!response.ok) {
                throw new Error(`検索に失敗しました（${response.status}）`);
            }
            const data = await response.json();
            showPosts(data.posts);
        } catch (error) {
            console.error(error);
        }
    };

    let timerId = null;

    searchInput.addEventListener("input", () => {
        clearTimeout(timerId);
        timerId = setTimeout(searchPosts, 300);
    });

    searchForm.addEventListener("submit", (event) => {
        event.preventDefault();
        clearTimeout(timerId);
        searchPosts();
    });
})();