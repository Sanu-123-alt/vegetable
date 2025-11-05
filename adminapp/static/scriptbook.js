document.getElementById("rentalForm").addEventListener("submit", function(e) {
  e.preventDefault(); // Prevent form from submitting

  let fullname = document.getElementById("fullname").value.trim();
  let email = document.getElementById("email").value.trim();
  let phone = document.getElementById("phone").value.trim();
  let pickup = new Date(document.getElementById("pickup").value);
  let dropoff = new Date(document.getElementById("dropoff").value);
  let message = document.getElementById("message");

  // Validation: Drop-off date must be after pickup date
  if (dropoff <= pickup) {
    message.style.color = "red";
    message.textContent = "⚠️ Drop-off date must be after pickup date!";
    return;
  }

  // Validation: Phone number must be at least 10 digits
  if (!/^\d{10}$/.test(phone)) {
    message.style.color = "red";
    message.textContent = "⚠️ Please enter a valid 10-digit phone number!";
    return;
  }

  // Success message
  message.style.color = "green";
  message.textContent = `✅ Thank you ${fullname}, your booking is confirmed!`;
  
  // Optionally reset form
  document.getElementById("rentalForm").reset();
});
