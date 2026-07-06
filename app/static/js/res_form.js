// Muestra el campo "Estado productivo" solo cuando el sexo es Hembra
// (aplica a novillas y vacas). El backend decide el guardado final.
document.addEventListener("DOMContentLoaded", function () {
    const sexo = document.getElementById("sexo");
    const campo = document.getElementById("campo-productivo");
    if (!sexo || !campo) return;

    function actualizar() {
        // Alterna la clase .oculto (definida en el CSS) en vez de un estilo
        // inline: así respeta la CSP y evita el parpadeo al cargar.
        campo.classList.toggle("oculto", sexo.value !== "H");
    }

    sexo.addEventListener("change", actualizar);
    actualizar(); // aplicar tambien al cargar la pagina
});
