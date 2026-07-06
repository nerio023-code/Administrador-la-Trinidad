// Confirmación antes de acciones sensibles (marcar vendida/muerta/reactivar).
// La CSP bloquea onclick inline, por eso el diálogo va aquí, en archivo aparte.
document.addEventListener("DOMContentLoaded", function () {
    const formularios = document.querySelectorAll("form.accion-form[data-confirm]");
    formularios.forEach(function (form) {
        form.addEventListener("submit", function (evento) {
            if (!window.confirm(form.dataset.confirm)) {
                evento.preventDefault(); // el usuario canceló: no enviar
            }
        });
    });
});
