// Preserve incoming links to content that moved off the homepage.
function followMovedSection() {
    const destinations = {
        "#npulse": "/work/#npulse",
        "#ntu-research": "/work/#ntu-research",
        "#education": "/assets/cv.pdf",
        "#mina-media": "/work/mina/#mina-media"
    };
    const destination = destinations[location.hash];
    if (typeof destination === "string") location.replace(destination);
}
followMovedSection();
window.addEventListener("hashchange", followMovedSection);
