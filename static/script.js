// ===============================
// STUDENT MANAGEMENT SYSTEM
// script.js
// ===============================


// ===============================
// DARK MODE
// ===============================

const themeBtn = document.getElementById("themeBtn");

if (themeBtn) {

    if (localStorage.getItem("theme") === "dark") {
        document.body.classList.add("dark");
        themeBtn.innerHTML = "☀";
    }

    themeBtn.onclick = function () {

        document.body.classList.toggle("dark");

        if (document.body.classList.contains("dark")) {

            localStorage.setItem("theme", "dark");
            themeBtn.innerHTML = "☀";

        } else {

            localStorage.setItem("theme", "light");
            themeBtn.innerHTML = "🌙";

        }

    };

}


// ===============================
// DELETE CONFIRM
// ===============================

function confirmDelete() {

    return confirm("Are you sure you want to delete this student?");

}


// ===============================
// CLEAR FORM
// ===============================

function clearForm() {

    document.querySelector("form").reset();

}


// ===============================
// SEARCH STUDENT
// ===============================

function searchStudent() {

    let keyword = document.getElementById("searchBox").value;

    window.location.href =
        "/search?keyword=" + encodeURIComponent(keyword);

}


// ===============================
// PHOTO PREVIEW
// ===============================

const photoInput = document.querySelector("input[name='photo']");

if (photoInput) {

    photoInput.addEventListener("change", function () {

        let preview = document.getElementById("photoPreview");

        if (preview) {

            preview.src = photoInput.value;

        }

    });

}


// ===============================
// SCROLL TO TOP BUTTON
// ===============================

let topBtn = document.createElement("button");

topBtn.innerHTML = "⬆";

topBtn.id = "topBtn";

document.body.appendChild(topBtn);

topBtn.style.position = "fixed";
topBtn.style.bottom = "20px";
topBtn.style.right = "20px";
topBtn.style.padding = "12px";
topBtn.style.borderRadius = "50%";
topBtn.style.display = "none";
topBtn.style.cursor = "pointer";
topBtn.style.fontSize = "20px";
topBtn.style.zIndex = "999";

window.onscroll = function () {

    if (document.documentElement.scrollTop > 200) {

        topBtn.style.display = "block";

    } else {

        topBtn.style.display = "none";

    }

};

topBtn.onclick = function () {

    window.scrollTo({

        top: 0,
        behavior: "smooth"

    });

};


// ===============================
// PAGE LOADED
// ===============================

window.onload = function () {

    console.log("Student Management System Loaded Successfully");

};