document.addEventListener('DOMContentLoaded', () => {
    // Cargar la lista de equipos apenas abre la página
    cargarEquipos();
    
    // Configurar el botón de "Registrar Partido"
    const btnRegistrar = document.getElementById('btn-registrar');
    if(btnRegistrar) {
        btnRegistrar.addEventListener('click', enviarResultado);
    }

    // Configurar el botón de "Crear Equipo"
    const btnCrear = document.getElementById('btn-crear-equipo');
    if(btnCrear) {
        btnCrear.addEventListener('click', crearEquipo);
    }
});

// Función para obtener equipos del servidor y llenar los <select>
async function cargarEquipos() {
    try {
        const res = await fetch('/equipos-lista');
        const equipos = await res.json();
        
        const selectLocal = document.getElementById('local');
        const selectVisitante = document.getElementById('visitante');
        
        // Guardamos la selección actual (si existe) para no perderla al recargar la lista
        const valLocal = selectLocal.value;
        const valVisitante = selectVisitante.value;

        // Limpiar opciones previas
        selectLocal.innerHTML = '';
        selectVisitante.innerHTML = '';

        // Rellenar con los equipos nuevos
        equipos.forEach(eq => {
            let opcion = `<option value="${eq.id}">${eq.nombre}</option>`;
            selectLocal.innerHTML += opcion;
            selectVisitante.innerHTML += opcion;
        });

        // Intentar restaurar la selección previa
        if (valLocal) selectLocal.value = valLocal;
        if (valVisitante) selectVisitante.value = valVisitante;

    } catch (error) {
        console.error("Error cargando equipos", error);
    }
}

// Función para Crear un Equipo Nuevo
async function crearEquipo() {
    const inputNombre = document.getElementById('nombre_nuevo_equipo');
    const nombre = inputNombre.value.trim();

    if (!nombre) {
        alert("Por favor escribe un nombre para el equipo");
        return;
    }

    try {
        const res = await fetch('/crear-equipo', {
            method: 'POST',
            headers: {'Content-Type': 'application/json'},
            body: JSON.stringify({ nombre: nombre })
        });

        if (res.ok) {
            alert("✅ Equipo creado exitosamente");
            inputNombre.value = ''; // Limpiar el campo
            cargarEquipos(); // Recargar las listas desplegables automáticamente
        } else {
            const error = await res.json();
            alert("Error: " + error.detail);
        }
    } catch (e) {
        console.error(e);
        alert("Error de conexión al crear equipo");
    }
}

// Función para Registrar un Partido
async function enviarResultado() {
    const data = {
        equipo_local_id: document.getElementById('local').value,
        equipo_visitante_id: document.getElementById('visitante').value,
        goles_local: document.getElementById('goles_local').value,
        goles_visitante: document.getElementById('goles_visitante').value
    };

    // Validaciones
    if (!data.equipo_local_id || !data.equipo_visitante_id) {
        alert("Faltan datos de equipos");
        return;
    }
    
    // Evitar que juegue contra sí mismo
    if (data.equipo_local_id == data.equipo_visitante_id) {
        alert("Un equipo no puede jugar contra sí mismo.");
        return;
    }

    try {
        const res = await fetch('/registrar-partido', {
            method: 'POST',
            headers: {'Content-Type': 'application/json'},
            body: JSON.stringify(data)
        });

        if(res.ok) {
            alert("✅ Partido registrado correctamente");
            // Opcional: Limpiar goles
            document.getElementById('goles_local').value = '';
            document.getElementById('goles_visitante').value = '';
        } else {
            alert("Error guardando el partido");
        }
    } catch (e) {
        console.error(e);
        alert("Error de conexión");
    }
}