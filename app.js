
let tg = window.Telegram.WebApp;

tg.ready();
tg.expand();

tg.MainButton.textColor = "#FFFFFF";
tg.MainButton.color = "#2cab37";

let item = "";

const buttons = [
    "btn1",
    "btn2",
    "btn3",
    "btn4",
    "btn5",
    "btn6"
];

buttons.forEach((id, index) => {
    const btn = document.getElementById(id);

    if (!btn) {
        console.error(`${id} topilmadi!`);
        return;
    }

    btn.addEventListener("click", function () {
        item = String(index + 1);

        tg.MainButton.setText(
            `Siz ${item}-mahsulotni tanladingiz!`
        );

        tg.MainButton.show();
    });
});

// MainButton bosilganda
tg.onEvent("mainButtonClicked", function () {
    if (!item) {
        return;
    }

    console.log("Yuborilayotgan mahsulot:", item);

    tg.sendData(item);
});

// Foydalanuvchi ma'lumotlari
let usercard = document.getElementById("usercard");

if (usercard) {
    let p = document.createElement("p");

    p.innerText = `
        ${tg.initDataUnsafe.user?.first_name || ""}
        ${tg.initDataUnsafe.user?.last_name || ""}
    `;

    usercard.appendChild(p);
}
