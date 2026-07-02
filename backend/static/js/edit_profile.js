document.addEventListener("DOMContentLoaded", function () {

    const imageInput = document.querySelector('input[type="file"]');
    const previewImage = document.getElementById("preview-image");

    if (!imageInput || !previewImage) {
        return;
    }

    imageInput.addEventListener("change", function (event) {

        const file = event.target.files[0];

        if (!file) {
            return;
        }

        // Only allow image files
        if (!file.type.startsWith("image/")) {
            alert("Please select a valid image.");
            imageInput.value = "";
            return;
        }

        // Maximum file size (5 MB)
        const maxSize = 5 * 1024 * 1024;

        if (file.size > maxSize) {
            alert("Image must be smaller than 5 MB.");
            imageInput.value = "";
            return;
        }

        const reader = new FileReader();

        reader.onload = function (e) {
            previewImage.src = e.target.result;
        };

        reader.readAsDataURL(file);

    });

});
