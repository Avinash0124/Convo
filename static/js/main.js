document.addEventListener('DOMContentLoaded', function () {
    const deleteForms = document.querySelectorAll('.delete-form');

    deleteForms.forEach(function (form) {
        form.addEventListener('submit', function (event) {
            const message = form.dataset.confirm;

            if (!confirm(message)) {
                event.preventDefault();
            }
        });
    });
});

document.addEventListener('DOMContentLoaded', function () {
    const commentTextareas = document.querySelectorAll(
        '.comment-textarea'
    );

    commentTextareas.forEach(function (textarea) {
        const counter = textarea.nextElementSibling;
        const limit = Number(textarea.dataset.characterLimit);

        function updateCounter() {
            const length = textarea.value.length;
            counter.textContent = `${length} / ${limit}`;
        }

        textarea.addEventListener('input', updateCounter);

        updateCounter();
    });
});