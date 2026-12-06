function toggleSidebar() {

    const sidebar =
    document.querySelector(".sidebar");

    sidebar.classList.toggle("collapsed");
}

function toggleProfileMenu() {

    document
    .getElementById("profileMenu")
    .classList.toggle("show");
}