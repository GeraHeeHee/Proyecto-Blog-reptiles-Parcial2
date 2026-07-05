document.addEventListener("DOMContentLoaded", () => {
    console.log("Mundo Reptil cargado correctamente.");
    
    // URL base del backend de FastAPI
    const API_URL = "http://127.0.0.1:8000/api";

    // 1. LLAMADO ASÍNCRONO PARA RENDERIZAR TARJETAS DESDE EL BACKEND
    const cargarReptiles = async () => {
        try {
            // Petición asíncrona tipo GET
            const respuesta = await fetch(`${API_URL}/reptiles`);
            
            if (!respuesta.ok) {
                throw new Error("Error al conectar con el servidor de Planeta Reptil");
            }
            
            // Transformación de los datos JSON recibidos a un Arreglo de JS
            const listaReptiles = await respuesta.json();
            
            // Captura del contenedor del DOM
            const contenedor = document.getElementById("contenedor-articulos");
            let htmlTarjetas = "";

            // Recorrido estructurado del arreglo para armar los bloques HTML
            listaReptiles.forEach(reptil => {
                htmlTarjetas += `
                    <div class="col-12 col-md-6 col-lg-4">
                        <div class="card h-100 shadow-sm">
                            <img src="${reptil.imagen}" class="card-img-top" alt="${reptil.nombre}">
                            <div class="card-body d-flex flex-column justify-content-between">
                                <div>
                                    <span class="badge ${reptil.badge_class} mb-2">${reptil.categoria}</span>
                                    <h5 class="card-title fw-bold text-dark mb-3">${reptil.titulo}</h5>
                                </div>
                                <button class="btn btn-outline-success btn-sm boton-leer w-100 mt-2" data-reptil="${reptil.nombre}">Leer más</button>
                            </div>
                        </div>
                    </div>
                `;
            });

            // Inyección dinámica total en el DOM utilizando exclusivamente innerHTML
            contenedor.innerHTML = htmlTarjetas;

            // Una vez inyectados, asignamos dinámicamente los escuchadores de eventos del botón
            asignarEventosBotones();

        } catch (error) {
            console.error("Hubo un fallo en la arquitectura de integración:", error);
            document.getElementById("contenedor-articulos").innerHTML = `
                <div class="col-12 text-center">
                    <p class="text-danger fw-bold">No se pudo cargar la información desde el servidor de Python.</p>
                </div>
            `;
        }
    };

    const asignarEventosBotones = () => {
        const botonesLeer = document.querySelectorAll(".boton-leer");
        botonesLeer.forEach(boton => {
            boton.addEventListener("click", (e) => {
                // Buscamos el ID del reptil (asumiendo que lo agregamos en el HTML dinámico)
                const nombreReptil = e.target.getAttribute("data-reptil");
                
                // Redirección limpia pasando el nombre como QueryParam
                window.location.href = `articulo.html?reptil=${encodeURIComponent(nombreReptil)}`;
            });
        });
    };

    // 2. MANEJO ASÍNCRONO DEL FORMULARIO DE CONTACTO
    const formulario = document.getElementById("formulario-contacto");
    formulario.addEventListener("submit", async (e) => {
        e.preventDefault(); // Evitamos la recarga tradicional de página HTML5

        // Extracción limpia de tipos de datos string desde el formulario
        const datosContacto = {
            nombre: document.getElementById("inputNombre").value,
            email: document.getElementById("inputEmail").value,
            mensaje: document.getElementById("inputMensaje").value
        };

        try {
            const respuesta = await fetch(`${API_URL}/contacto`, {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify(datosContacto)
            });

            const resultado = await respuesta.json();
            alert(resultado.message);
            formulario.reset(); // Limpieza del formulario

        } catch (error) {
            alert("No se pudo enviar el formulario. Verifica que el servidor Python esté encendido.");
        }
    });

    // Inicializar la carga remota al arrancar la app
    cargarReptiles();
});