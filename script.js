/**
 * CAFECITO - SCRIPT DE INTERACTIVIDAD
 */

document.addEventListener('DOMContentLoaded', () => {
    // 1. CONTROL DEL MENÚ RESPONSIVO (HAMBURGUESA)
    const navToggle = document.getElementById('navToggle');
    const navMenu = document.getElementById('navMenu');

    if (navToggle && navMenu) {
        navToggle.addEventListener('click', (e) => {
            e.stopPropagation();
            navToggle.classList.toggle('active');
            navMenu.classList.toggle('active');
        });

        // Cerrar menú al hacer clic en cualquier enlace
        const navLinks = navMenu.querySelectorAll('a');
        navLinks.forEach(link => {
            link.addEventListener('click', () => {
                navToggle.classList.remove('active');
                navMenu.classList.remove('active');
            });
        });

        // Cerrar menú al hacer clic fuera del menú
        document.addEventListener('click', (e) => {
            if (!navMenu.contains(e.target) && !navToggle.contains(e.target)) {
                navToggle.classList.remove('active');
                navMenu.classList.remove('active');
            }
        });
    }


    // 3. CAMBIO DE DISEÑO DINÁMICO EN EL LOGO / SCROLL
    const header = document.querySelector('.main-header');
    if (header) {
        window.addEventListener('scroll', () => {
            if (window.scrollY > 50) {
                header.style.padding = '10px 0';
                header.style.backgroundColor = 'rgba(236, 101, 38, 0.98)'; /* Naranja translúcido */
                header.style.backdropFilter = 'blur(10px)';
            } else {
                header.style.padding = '0';
                header.style.backgroundColor = 'var(--color-header-bg)';
                header.style.backdropFilter = 'none';
            }
        });
    }

    // El carrusel de aliados ahora funciona puramente con CSS y animación

    // 4. CARRUSEL DE FINCAS (Autoplay con desvanecimiento)
    const tracks = document.querySelectorAll('.farm-carousel-track');

    tracks.forEach(track => {
        const slides = track.querySelectorAll('.farm-slide');
        if (slides.length <= 1) return;

        let currentIndex = 0;
        
        // Activar la primera imagen al iniciar
        slides[currentIndex].classList.add('active');

        setInterval(() => {
            // Guardamos la foto actual y la marcamos como "previous" (para que se quede abajo visible)
            const prevIndex = currentIndex;
            slides[prevIndex].classList.remove('active');
            slides[prevIndex].classList.add('previous');

            // Calculamos la siguiente y la ponemos como "active" (aparece por encima)
            currentIndex = (currentIndex + 1) % slides.length;
            slides[currentIndex].classList.add('active');

            // Una vez terminada la transición de 1 segundo, limpiamos la anterior
            setTimeout(() => {
                slides[prevIndex].classList.remove('previous');
            }, 1000);
        }, 3000); // 3 segundos
    });
});
