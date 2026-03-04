document.addEventListener("DOMContentLoaded", function () {

    const chartElement = document.getElementById("chartData");

    if (!chartElement) return;

    const months = JSON.parse(chartElement.dataset.months);
    const sales = JSON.parse(chartElement.dataset.sales);

    const ctx = document.getElementById("salesChart");

    new Chart(ctx, {
        type: "line",
        data: {
            labels: months,
            datasets: [{
                label: "Sales (₹)",
                data: sales,
                borderColor: "#00f5ff",
                backgroundColor: "rgba(0,245,255,0.2)",
                fill: true,
                tension: 0.4
            }]
        },
        options: {
            responsive: true,
            plugins: {
                legend: {
                    labels: { color: "white" }
                }
            },
            scales: {
                x: { ticks: { color: "white" } },
                y: { ticks: { color: "white" } }
            }
        }
    });

});