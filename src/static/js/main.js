// src/static/js/main.js

document.addEventListener('DOMContentLoaded', cargarTabla);

async function cargarTabla() {
    try {
        const response = await fetch('/tabla');
        const data = await response.json();

        // Actualizar título
        const titulo = document.getElementById('torneo-titulo');
        if (titulo) titulo.textContent = data.torneo;

        // Dibujar filas
        const tbody = document.querySelector('#tabla-posiciones tbody');
        if (!tbody) return;
        
        tbody.innerHTML = ''; 

        Object.entries(data.posiciones).forEach(([nombreEquipo, stats]) => {
            const fila = `
                <tr>
                    <td style="text-align: left; font-weight: bold;">${nombreEquipo}</td>
                    <td>${stats.PJ}</td>
                    <td>${stats.G}</td>
                    <td>${stats.E}</td>
                    <td>${stats.P}</td>
                    <td>${stats.GF}</td>
                    <td>${stats.GC}</td>
                    <td>${stats.DG}</td>
                    <td class="pts">${stats.Pts}</td>
                </tr>
            `;
            tbody.innerHTML += fila;
        });

    } catch (error) {
        console.error('Error cargando datos:', error);
        alert("Error conectando con el servidor API");
    }
}