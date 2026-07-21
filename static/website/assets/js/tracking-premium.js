(function () {
  "use strict";

  const dataElement = document.getElementById("route-data");
  const mapElement = document.getElementById("shipment-map");

  if (dataElement && mapElement && window.L) {
    const points = JSON.parse(dataElement.textContent || "[]");
    if (!points.length) {
      mapElement.hidden = true;
      document.getElementById("map-empty").hidden = false;
      const legend = document.querySelector(".map-legend");
      if (legend) legend.hidden = true;
    } else {
      const map = L.map(mapElement, { zoomControl: false, scrollWheelZoom: false });
      L.control.zoom({ position: "bottomright" }).addTo(map);
      L.tileLayer("https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png", {
        maxZoom: 19,
        attribution: "&copy; OpenStreetMap contributors"
      }).addTo(map);

      const latLngs = points.map((point) => [point.lat, point.lng]);
      if (latLngs.length > 1) {
        const currentIndex = points.findIndex((point) => point.type === "current");
        const travelledEnd = currentIndex >= 0 ? currentIndex + 1 : 1;
        if (travelledEnd > 1) {
          L.polyline(latLngs.slice(0, travelledEnd), {
            color: "#ff641a", weight: 5, opacity: .95, lineCap: "round"
          }).addTo(map);
        }
        if (travelledEnd < latLngs.length) {
          L.polyline(latLngs.slice(Math.max(0, travelledEnd - 1)), {
            color: "#71899a", weight: 3, opacity: .8, dashArray: "7 10", lineCap: "round"
          }).addTo(map);
        }
      }

      points.forEach((point) => {
        const isCurrent = point.type === "current";
        const html = isCurrent
          ? '<div class="current-marker"></div>'
          : '<div class="pin ' + point.type + '"></div>';
        const icon = L.divIcon({ className: "route-marker", html, iconSize: [34, 34], iconAnchor: [17, 28] });
        L.marker([point.lat, point.lng], { icon })
          .addTo(map)
          .bindPopup('<div class="route-popup"><strong>' + escapeHtml(point.label) + '</strong><small>' + point.type + ' point</small></div>');
      });

      if (latLngs.length === 1) map.setView(latLngs[0], 9);
      else map.fitBounds(latLngs, { padding: [55, 55], maxZoom: 10 });
    }
  }

  document.querySelectorAll(".copy-button").forEach((button) => {
    button.addEventListener("click", async () => {
      try {
        await navigator.clipboard.writeText(button.dataset.copy);
        button.querySelector("span").textContent = "Copied";
        setTimeout(() => button.querySelector("span").textContent = "Copy number", 1800);
      } catch (_) {
        // Clipboard access can be unavailable on non-secure local connections.
      }
    });
  });

  const lightbox = document.getElementById("photo-lightbox");
  if (lightbox) {
    document.querySelectorAll(".photo-card").forEach((card) => {
      card.addEventListener("click", () => {
        lightbox.querySelector("img").src = card.dataset.full;
        lightbox.querySelector("img").alt = card.dataset.caption;
        lightbox.querySelector("p").textContent = card.dataset.caption;
        lightbox.showModal();
      });
    });
    lightbox.querySelector(".lightbox-close").addEventListener("click", () => lightbox.close());
    lightbox.addEventListener("click", (event) => {
      if (event.target === lightbox) lightbox.close();
    });
  }

  function escapeHtml(value) {
    const div = document.createElement("div");
    div.textContent = value;
    return div.innerHTML;
  }
})();
