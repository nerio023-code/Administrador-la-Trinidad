// Muestra el campo "Estado productivo" solo cuando el sexo es Hembra
// (aplica a novillas y vacas). El backend decide el guardado final.
document.addEventListener("DOMContentLoaded", function () {
    const sexo = document.getElementById("sexo");
    const campo = document.getElementById("campo-productivo");
    if (!sexo || !campo) return;

    function actualizar() {
        campo.style.display = sexo.value === "H" ? "" : "none";
    }

    sexo.addEventListener("change", actualizar);
    actualizar(); // aplicar tambien al cargar la pagina
});
