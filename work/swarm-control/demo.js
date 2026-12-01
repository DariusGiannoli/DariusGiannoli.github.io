const preview = document.querySelector(".play-demo");
preview.addEventListener("click", (event) => {
    if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
    event.preventDefault();

    const player = document.createElement("iframe");
    player.src =
        "https://www.youtube-nocookie.com/embed/TvPpD1oifpQ?autoplay=1&mute=1&playsinline=1&rel=0";
    player.title = "Body-motion control of a simulated aerial swarm";
    player.allow = "autoplay; encrypted-media; picture-in-picture; fullscreen";
    player.allowFullscreen = true;
    player.referrerPolicy = "strict-origin-when-cross-origin";
    preview.replaceWith(player);
    player.focus();
});
