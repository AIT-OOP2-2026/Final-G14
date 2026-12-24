
/* ========================================
   教科書バトン 共通JavaScript
======================================== */


/* ---------- ページ読み込み完了時 ---------- */

document.addEventListener("DOMContentLoaded", function () {

    // 共通処理を実行
    initializeFlashMessages();
    initializeConfirmButtons();
    initializeMobileNavigation();

});


/* ---------- フラッシュメッセージ ---------- */

// メッセージを一定時間後に自動で消す
function initializeFlashMessages() {

    const messages = document.querySelectorAll(".flash-message");

    messages.forEach(function (message) {

        setTimeout(function () {

            message.style.transition = "opacity 0.5s";
            message.style.opacity = "0";

            setTimeout(function () {
                message.remove();
            }, 500);

        }, 4000);

    });

}


/* ---------- 確認ダイアログ ---------- */

// data-confirm属性がある要素に確認ダイアログを設定
function initializeConfirmButtons() {

    const confirmElements = document.querySelectorAll("[data-confirm]");

    confirmElements.forEach(function (element) {

        element.addEventListener("click", function (event) {

            const message = element.dataset.confirm;

            if (!confirm(message)) {
                event.preventDefault();
            }

        });

    });

}


/* ---------- モバイルナビゲーション ---------- */

// モバイル画面でナビゲーションを切り替える
function initializeMobileNavigation() {

    const menuButton = document.querySelector(".menu-toggle");
    const navigation = document.querySelector(".main-nav");

    if (!menuButton || !navigation) {
        return;
    }

    menuButton.addEventListener("click", function () {

        navigation.classList.toggle("active");

        const isExpanded = navigation.classList.contains("active");

        menuButton.setAttribute("aria-expanded", isExpanded);

    });

}
