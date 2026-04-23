
const cursor = document.createElement('div');
cursor.id = 'cursor';
document.body.appendChild(cursor);

const cursorTrail = document.createElement('div');
cursorTrail.id = 'cursor-trail';
document.body.appendChild(cursorTrail);

let mouseX = 0, mouseY = 0;
let trailX = 0, trailY = 0;

document.addEventListener('mousemove', (e) => {
    mouseX = e.clientX;
    mouseY = e.clientY;
    cursor.style.left = mouseX + 'px';
    cursor.style.top  = mouseY + 'px';

    
    spawnTrailDot(mouseX, mouseY);
});


function animateTrail() {
    trailX += (mouseX - trailX) * 0.12;
    trailY += (mouseY - trailY) * 0.12;
    cursorTrail.style.left = trailX + 'px';
    cursorTrail.style.top  = trailY + 'px';
    requestAnimationFrame(animateTrail);
}
animateTrail();


document.querySelectorAll('a, button, .btn-primary, .btn-secondary, .event-card').forEach(el => {
    el.addEventListener('mouseenter', () => {
        cursor.style.transform = 'translate(-50%, -50%) scale(2.5)';
        cursor.style.background = 'rgba(255,0,110,0.2)';
    });
    el.addEventListener('mouseleave', () => {
        cursor.style.transform = 'translate(-50%, -50%) scale(1)';
        cursor.style.background = 'transparent';
    });
});


const trailColors = ['#ff006e','#8338ec','#3a86ff','#06d6a0','#ffbe0b'];
let trailCount = 0;

function spawnTrailDot(x, y) {
    trailCount++;
    if (trailCount % 3 !== 0) return; // every 3rd move
    const dot = document.createElement('div');
    dot.classList.add('trail-dot');
    dot.style.left = x + 'px';
    dot.style.top  = y + 'px';
    dot.style.background = trailColors[Math.floor(Math.random() * trailColors.length)];
    dot.style.width  = (Math.random() * 6 + 4) + 'px';
    dot.style.height = dot.style.width;
    document.body.appendChild(dot);
    setTimeout(() => dot.remove(), 600);
}

function createParticle() {
    const p = document.createElement('div');
    p.classList.add('particle');
    const size = Math.random() * 8 + 3;
    p.style.width  = size + 'px';
    p.style.height = size + 'px';
    p.style.left   = Math.random() * 100 + 'vw';
    p.style.background = trailColors[Math.floor(Math.random() * trailColors.length)];
    p.style.animationDuration = (Math.random() * 10 + 8) + 's';
    p.style.animationDelay    = (Math.random() * 5) + 's';
    document.body.appendChild(p);
    setTimeout(() => p.remove(), 18000);
}


setInterval(createParticle, 600);
for (let i = 0; i < 10; i++) createParticle(); // initial burst


document.addEventListener('DOMContentLoaded', function () {
    const form = document.getElementById('registerForm');
    if (!form) return;

    form.addEventListener('submit', function (e) {
        let valid = true;
        document.querySelectorAll('.error-msg').forEach(el => el.textContent = '');

        const name    = document.getElementById('name');
        const email   = document.getElementById('email');
        const phone   = document.getElementById('phone');
        const eventId = document.getElementById('event_id');
        const tickets = document.getElementById('tickets');

        if (name.value.trim() === '') {
            document.getElementById('nameErr').textContent = 'Full name is required.';
            valid = false;
        }
        if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email.value.trim())) {
            document.getElementById('emailErr').textContent = 'Enter a valid email address.';
            valid = false;
        }
        if (!/^\d{10}$/.test(phone.value.trim())) {
            document.getElementById('phoneErr').textContent = 'Enter a valid 10-digit phone number.';
            valid = false;
        }
        if (eventId.value === '') {
            document.getElementById('eventErr').textContent = 'Please select an event.';
            valid = false;
        }
        if (tickets.value < 1 || tickets.value > 10) {
            document.getElementById('ticketsErr').textContent = 'Tickets must be between 1 and 10.';
            valid = false;
        }
        if (!valid) e.preventDefault();
    });

    
    setTimeout(() => {
        document.querySelectorAll('.flash').forEach(el => {
            el.style.transition = 'opacity 0.5s';
            el.style.opacity = '0';
            setTimeout(() => el.remove(), 500);
        });
    }, 4000);
});