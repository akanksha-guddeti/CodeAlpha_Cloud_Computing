/*
=========================================
Data Redundancy Removal System
Frontend JavaScript

Developer : Akanksha Guddeti
Internship Project
=========================================
*/

document.addEventListener("DOMContentLoaded", function () {

    console.log("✅ Website Loaded Successfully");

    // ------------------------------
    // Navbar Shadow on Scroll
    // ------------------------------
    const navbar = document.querySelector(".custom-navbar");

    window.addEventListener("scroll", function () {

        if (window.scrollY > 30) {
            navbar.classList.add("navbar-scroll");
        } else {
            navbar.classList.remove("navbar-scroll");
        }

    });

});