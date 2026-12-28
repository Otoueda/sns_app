const hashtagInput = document.querySelector("#hashtag");
const tagButton = document.getElementById("tag-button");
const tagList = document.getElementById("tag-list");

let hashtags = [];

tagButton.addEventListener("click", () => {

    const tag = hashtagInput.value.trim().replace(/^#+/, "");

    if (tag === "") {
        hashtagInput.value = "";
        return;
    }

    if (hashtags.includes(tag)) {
        return;
    }

    hashtags.push(tag);

    displayHashtags();

    hashtagInput.value = "";
});

function displayHashtags() {

    tagList.innerHTML = "";

    hashtags.forEach(function(tag, index) {

        const tagElement = document.createElement("span");
        tagElement.textContent = "#" + tag;

        const hiddenInput = document.createElement("input");
        hiddenInput.type = "hidden";
        hiddenInput.name = "hashtags";
        hiddenInput.value = tag;

        const deleteButton = document.createElement("button");
        deleteButton.textContent = "×";
        deleteButton.type = "button";

        deleteButton.addEventListener("click", () => {
            hashtags.splice(index, 1);
            displayHashtags();
        });

        tagElement.appendChild(deleteButton);
        tagElement.appendChild(hiddenInput);
        tagList.appendChild(tagElement);
    });
}
