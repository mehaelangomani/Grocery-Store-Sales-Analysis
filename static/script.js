// FORMAT NUMBERS

function formatNumber(value) {
    return Number(value).toLocaleString("en-IN", {
        maximumFractionDigits: 2
    });
}


// ANIMATED COUNTER

function animateCounter(element, target, prefix = "", decimals = 0) {

    const duration = 1300;
    const startTime = performance.now();

    function update(currentTime) {

        const progress = Math.min(
            (currentTime - startTime) / duration,
            1
        );

        const easedProgress = 1 - Math.pow(1 - progress, 3);

        const currentValue = target * easedProgress;

        element.textContent =
            prefix +
            currentValue.toLocaleString("en-IN", {
                minimumFractionDigits: decimals,
                maximumFractionDigits: decimals
            });

        if (progress < 1) {
            requestAnimationFrame(update);
        }
    }

    requestAnimationFrame(update);
}


// LOAD DASHBOARD SUMMARY

async function loadDashboard() {

    const errorElement = document.getElementById("summary-error");

    try {

        const response = await fetch("/api/summary");

        if (!response.ok) {
            throw new Error("Unable to fetch dashboard data.");
        }

        const data = await response.json();

        const requiredFields = [
            "total_transactions",
            "total_sales",
            "average_rating",
            "gross_income"
        ];

        requiredFields.forEach(field => {

            if (data[field] === null || data[field] === undefined) {
                throw new Error("Missing dashboard data: " + field);
            }

        });


        // TRANSACTIONS

        animateCounter(
            document.getElementById("transactions"),
            data.total_transactions
        );


        // SALES

        animateCounter(
            document.getElementById("sales"),
            data.total_sales,
            "₹",
            2
        );


        // GROSS INCOME

        animateCounter(
            document.getElementById("income"),
            data.gross_income,
            "₹",
            2
        );


        // AVERAGE RATING

        animateCounter(
            document.getElementById("rating"),
            data.average_rating,
            "",
            2
        );


        errorElement.textContent = "";

    }

    catch (error) {

        console.error("Dashboard Error:", error);

        errorElement.textContent =
            "Dashboard data could not be loaded. Please check the backend.";

        document.querySelectorAll(".counter").forEach(element => {
            element.textContent = "Unavailable";
        });

    }

}


// NAVIGATION ACTIVE STATE

function setupNavigation() {

    const links = document.querySelectorAll(".nav-link");

    links.forEach(link => {

        link.addEventListener("click", function () {

            links.forEach(item => {
                item.classList.remove("active");
            });

            this.classList.add("active");

        });

    });

}


// CHART AND CARD REVEAL ANIMATION

function setupScrollAnimations() {

    const elements = document.querySelectorAll(
        ".chart-card, .insight-card, .dataset-card"
    );

    const observer = new IntersectionObserver((entries) => {

        entries.forEach(entry => {

            if (entry.isIntersecting) {

                entry.target.classList.add("visible");

                observer.unobserve(entry.target);

            }

        });

    }, {
        threshold: 0.12
    });

    elements.forEach(element => {
        observer.observe(element);
    });

}


// INITIALIZE DASHBOARD

document.addEventListener("DOMContentLoaded", function () {

    loadDashboard();

    setupNavigation();

    setupScrollAnimations();

});