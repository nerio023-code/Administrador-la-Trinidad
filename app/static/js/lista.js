// Envía el formulario de filtros automáticamente al cambiar un desplegable.
// (Va en archivo aparte porque la CSP bloquea el JavaScript inline.)
document.addEventListener("DOMContentLoaded", function () {
    document.querySelectorAll("select[data-autosubmit]").forEach(function (sel) {
        sel.addEventListener("change", function () {
            sel.form.submit();
        });
    });
});
