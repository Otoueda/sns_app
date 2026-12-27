console.log("hashtag.js 読み込み成功");

const hashtagInput = document.getElementById("hashtag");
const tagButton = document.getElementById("tag-button");
const tagList = document.getElementById("tag-list");

// ハッシュタグを管理する配列
let hashtags = [];

// タグ化ボタンを押したときの処理
tagButton.addEventListener("click", function() {

    console.log("タグ化ボタンが押されました");

    // 入力された文字を取得
    const tag = hashtagInput.value.trim().replace(/^#+/, "");

    // 空欄なら何もしない
    if (tag === "") {
        return;
    }

    // 重複チェック
    if (hashtags.includes(tag)) {
        return;
    }

    // 配列に追加
    hashtags.push(tag);

    // タグ一覧を更新
    displayHashtags();

    // 入力欄を空にする
    hashtagInput.value = "";
});

// タグ一覧を表示する関数
function displayHashtags() {

    tagList.innerHTML = "";

    hashtags.forEach(function(tag, index) {

        const tagElement = document.createElement("span");
        tagElement.textContent = "#" + tag;

        const hiddenInput = document.createElement("input");
        hiddenInput.type = "hidden";
        hiddenInput.name = "hashtags";
        hiddenInput.value = "tag";

        // 削除ボタン
        const deleteButton = document.createElement("button");
        deleteButton.textContent = "×";
        deleteButton.type = "button";

        deleteButton.addEventListener("click", function() {
            hashtags.splice(index, 1);
            displayHashtags();
        });

        tagElement.appendChild(deleteButton);
        tagElement.appendChild(hiddenInput);
        tagList.appendChild(tagElement);
    });
}
