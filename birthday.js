document.addEventListener("DOMContentLoaded", function () {
    if (window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;
    const today = new Date();
    if (
        (today.getMonth() === 2 && today.getDate() === 16) ||
        (today.getMonth() === 2 && today.getDate() === 15) ||
        (today.getMonth() === 2 && today.getDate() === 17)
    ) {
        // March 16 (le 15 pour Singap au cas ou)
        const container = document.createElement("div");
        container.id = "balloon-birthday-container";
        document.body.appendChild(container);

        const colors = [
            "#ff6b6b",
            "#feca57",
            "#48dbfb",
            "#1dd1a1",
            "#a855f7",
            "#fb923c",
            "#f472b6",
            "#34d399"
        ];

        for (let i = 0; i < 40; i++) {
            const color = colors[Math.floor(Math.random() * colors.length)];
            const delay = (Math.random() * 6).toFixed(2);
            const duration = (8 + Math.random() * 6).toFixed(1);
            const sway = (1.8 + Math.random() * 1.5).toFixed(1);

            const wrapper = document.createElement("div");
            wrapper.className = "balloon-wrapper";
            wrapper.style.left = Math.random() * 92 + 2 + "vw";
            wrapper.style.setProperty("--delay", delay + "s");
            wrapper.style.setProperty("--duration", duration + "s");
            wrapper.style.setProperty("--sway", sway + "s");

            const balloon = document.createElement("div");
            balloon.className = "balloon-birthday";
            balloon.style.setProperty("--color", color);

            const string = document.createElement("div");
            string.className = "balloon-string";

            wrapper.appendChild(balloon);
            wrapper.appendChild(string);
            container.appendChild(wrapper);
        }

        const msg = document.createElement("div");
        msg.id = "birthday-message";
        msg.innerHTML = `
            <span class="bday-emoji">🎂</span>
            <div class="bday-text">
                <span class="bday-title">It is Darius' Birthday!</span>
                <span class="bday-sub">Wish him an amazing day 🎉</span>
            </div>
            <span class="bday-emoji">🎈</span>
        `;
        document.body.appendChild(msg);

        setTimeout(() => {
            container.style.transition = "opacity 1s ease";
            container.style.opacity = "0";
            msg.style.transition = "opacity 1s ease";
            msg.style.opacity = "0";
            setTimeout(() => {
                container.remove();
                msg.remove();
            }, 1000);
        }, 13000);
    }
});
