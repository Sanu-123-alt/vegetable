document.addEventListener('DOMContentLoaded', function () {
    const form = document.getElementById('vegForm');
    const nameInput = document.getElementById('name');
    const weightInput = document.getElementById('weight');
    const priceInput = document.getElementById('price');
    const imageInput = document.getElementById('image');
    const preview = document.getElementById('preview');

    // Image preview
    imageInput.addEventListener('change', function () {
        const file = this.files[0];
        if (file) {
            const reader = new FileReader();
            reader.onload = function (e) {
                preview.src = e.target.result;
                preview.style.display = 'block';
            };
            reader.readAsDataURL(file);
        } else {
            preview.style.display = 'none';
        }
    });

    // Simple validation
    form.addEventListener('submit', function (e) {
        if (
            nameInput.value.trim() === '' ||
            weightInput.value <= 0 ||
            priceInput.value <= 0
        ) {
            alert('Please fill out all fields with valid data.');
            e.preventDefault();
        }
    });
});

