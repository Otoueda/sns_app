//(() => {
//    console.log("base.js が読み込まれました");
//})();
//上のconsole.logはpythonでいうprintでjsの時にはこのコードが役割を担ってると考えていい

(() => {
    const settingsButton = document.querySelector("#settings-button");
    const settingsMenu = document.querySelector("#settings-menu");
    //設定ボタンを押すたびに、メニューの表示・非表示を切り替える
    settingsButton.addEventListener("click", () => {
        settingsMenu.hidden = !settingsMenu.hidden;
    });
    //　ここからメニューを閉じる２つの処理を追加する
    //　メニューとボタン以外の場所をクリックしたら、メニューを閉じる
    document.addEventListener("click",(event)=>{
        const clickedMenu = settingsMenu.contains(event.target);
        const clickedButton = settingsButton.contains(event.target);
        if(!clickedMenu && !clickedButton) {
            settingsMenu.hidden = true;
        }
    })
    //　Esc キーを押したら、メニューを閉じる
    document.addEventListener("keydown",(event)=>{
        if(event.key ==="Escape"){
            settingsMenu.hidden = true;
        }
    });
    document.addEventListener("click",(evenvt)=>{
        const clickedMenu = settingsMenu.contains(event.target);
        const clickedButton = settingsButton.contains(event.target);
        if (!clickedMenu && !clickedButton){
            settingsMenu.hidden = true;
        }
        if(!settingsMenu.contains(event.target)){
            console.log("メニューの外側がクリックされました");
        }
    });
    //ダークモードを切り替える処理
    const themeToggle = document.querySelector("#theme-toggle");
    //ダークモードのON・OFFを画面に反映するコード
    const applyTheme = (isDark) => {
        document.documentElement.classList.toggle("dark-mode", isDark);
        themeToggle.checked = isDark; 
    };
    applyTheme(localStorage.getItem("theme") === "dark");
    //チェックボックスが切り替わったら、画面に反映させる
    themeToggle.addEventListener("change", () => {
        applyTheme(themeToggle.checked);
        if (themeToggle.checked) {
            localStorage.setItem("theme","dark");
        } else {
            localStorage.setItem("theme","light");
        }
    });
})();

