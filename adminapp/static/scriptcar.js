// Booking Chart (Line Chart)
const ctx1 = document.getElementById("bookingChart").getContext("2d");
new Chart(ctx1, {
  type: "line",
  data: {
    labels: ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul"],
    datasets: [{
      label: "Bookings",
      data: [20, 40, 35, 50, 65, 80, 95],
      borderColor: "#2563eb",
      backgroundColor: "rgba(37, 99, 235, 0.2)",
      fill: true,
      tension: 0.4
    }]
  },
  options: { responsive: true }
});

// Car Type Distribution (Pie Chart)
const ctx2 = document.getElementById("carChart").getContext("2d");
new Chart(ctx2, {
  type: "pie",
  data: {
    labels: ["SUV", "Sedan", "Hatchback", "Luxury"],
    datasets: [{
      data: [40, 25, 20, 15],
      backgroundColor: ["#2563eb", "#16a34a", "#f59e0b", "#ef4444"]
    }]
  },
  options: { responsive: true }
});

// Example: Update stats dynamically
document.getElementById("totalBookings").textContent = "128";
document.getElementById("availableCars").textContent = "30";
document.getElementById("activeCustomers").textContent = "85";
document.getElementById("revenue").textContent = "$28,500";
