 (() => {
     const imageAreas = document.querySelectorAll(".post-image");

     imageAreas.forEach((imageArea) => {
         imageArea.addEventListener("click", () => {
             imageArea.classList.toggle("is-expanded");
         });
     });
 })();