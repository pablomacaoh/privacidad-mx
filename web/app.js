(function () {
  "use strict";

  var STORAGE_KEY = "privacidad_mx_tier0_v1";
  var SECTOR_LABELS = {
    registry: "Registro oficial",
    credit_bureau: "Sociedad crediticia",
    search_engine: "Buscador",
    caller_id: "Identificador de llamadas",
    b2b_enrichment: "B2B y reclutamiento",
    adtech: "Ad-Tech",
    public_records: "Registros públicos",
    directory: "Directorio comercial",
    banking: "Banca",
    fintech: "Fintech",
    telco: "Telecomunicaciones",
    retail: "Tiendas y retail",
    jobs_realestate: "Empleo e inmuebles",
    delivery_travel: "Delivery y viajes"
  };

  var METHOD_LABELS = {
    web_form: "Formulario web",
    email_arco: "Correo ARCO",
    portal_account: "Portal o sucursal",
    phone_registry: "Registro web o teléfono",
    google_deindex: "Desindexación Google",
    paid_lock: "Bloqueo de buró"
  };

  function initTier0Checklist() {
    var list = document.getElementById("tier0-checklist");
    var progress = document.getElementById("tier0-progress");
    if (!list || !progress) return;

    var saved = {};
    try {
      saved = JSON.parse(localStorage.getItem(STORAGE_KEY) || "{}");
    } catch (e) {
      saved = {};
    }

    var items = list.querySelectorAll(".check-item");
    function updateCount() {
      var doneCount = 0;
      items.forEach(function (item) {
        var box = item.querySelector("input[type='checkbox']");
        if (box && box.checked) {
          doneCount += 1;
          item.classList.add("done");
        } else {
          item.classList.remove("done");
        }
      });
      progress.textContent = doneCount + " / " + items.length + " completados";
    }

    items.forEach(function (item) {
      var key = item.getAttribute("data-step");
      var box = item.querySelector("input[type='checkbox']");
      if (!box) return;
      box.checked = Boolean(saved[key]);
      box.addEventListener("change", function () {
        saved[key] = box.checked;
        try {
          localStorage.setItem(STORAGE_KEY, JSON.stringify(saved));
        } catch (e) {
          // Ignore storage errors in private browsing mode
        }
        updateCount();
      });
    });

    updateCount();
  }

  function escapeHtml(text) {
    return String(text || "")
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  function initCatalog() {
    var tbody = document.getElementById("catalog-tbody");
    if (!tbody) return;

    var countBadge = document.getElementById("catalog-count");
    var searchInput = document.getElementById("search-input");
    var sectorFilter = document.getElementById("sector-filter");
    var idFilter = document.getElementById("id-filter");
    var tabs = document.querySelectorAll("#tier-tabs .tab-btn");

    var entries = [];
    var activeTier = "all";

    function render() {
      var q = (searchInput.value || "").trim().toLowerCase();
      var sector = sectorFilter.value;
      var idVal = idFilter.value;

      var filtered = entries.filter(function (entry) {
        if (activeTier !== "all" && entry.tier !== activeTier) return false;
        if (sector !== "all" && entry.sector !== sector) return false;
        if (idVal !== "all" && String(entry.requires_official_id) !== idVal) return false;
        if (q) {
          var haystack = (
            entry.name + " " +
            entry.arco_email + " " +
            entry.secondary_opt_out_notes + " " +
            (SECTOR_LABELS[entry.sector] || entry.sector)
          ).toLowerCase();
          if (haystack.indexOf(q) === -1) return false;
        }
        return true;
      });

      countBadge.textContent = filtered.length + " de " + entries.length + " entidades";

      if (filtered.length === 0) {
        tbody.innerHTML = '<tr><td colspan="5" class="muted">Sin resultados para los filtros actuales.</td></tr>';
        return;
      }

      tbody.innerHTML = filtered.map(function (entry) {
        var sectorLabel = SECTOR_LABELS[entry.sector] || entry.sector;
        var methodLabel = METHOD_LABELS[entry.opt_out_method] || entry.opt_out_method;
        var idBadge = entry.requires_official_id
          ? '<span class="badge badge-id">Requiere INE</span>'
          : '<span class="badge badge-noid">Sin INE</span>';

        var channelParts = ['<div><span class="badge">' + escapeHtml(methodLabel) + "</span></div>"];
        if (entry.arco_email) {
          channelParts.push('<div class="mono" style="margin-top:0.25rem;">' + escapeHtml(entry.arco_email) + "</div>");
        }
        if (entry.opt_out_url) {
          channelParts.push(
            '<div style="margin-top:0.25rem;"><a href="' + escapeHtml(entry.opt_out_url) +
            '" target="_blank" rel="noopener">Abrir enlace oficial</a></div>'
          );
        }

        var actions = [];
        if (entry.tier === "mx_controller" || entry.arco_email) {
          actions.push(
            '<a class="btn btn-sm" href="generador-arco.html?id=' + encodeURIComponent(entry.id) +
            '">Generar ARCO</a>'
          );
        }
        if (entry.requires_official_id) {
          actions.push(
            '<a class="btn btn-secondary btn-sm" href="marca-de-agua-ine.html?empresa=' +
            encodeURIComponent(entry.name) + '">Marcar INE</a>'
          );
        }
        if (actions.length === 0 && entry.opt_out_url) {
          actions.push(
            '<a class="btn btn-secondary btn-sm" href="' + escapeHtml(entry.opt_out_url) +
            '" target="_blank" rel="noopener">Ir al portal</a>'
          );
        }

        return (
          "<tr>" +
            '<td><strong>' + escapeHtml(entry.name) + '</strong><div class="muted">' + escapeHtml(sectorLabel) + "</div></td>" +
            "<td>" + channelParts.join("") + "</td>" +
            "<td>" + idBadge + "</td>" +
            '<td class="muted">' + escapeHtml(entry.secondary_opt_out_notes) + "</td>" +
            '<td><div style="display:flex;flex-direction:column;gap:0.35rem;min-width:128px;">' + actions.join("") + "</div></td>" +
          "</tr>"
        );
      }).join("");
    }

    tabs.forEach(function (btn) {
      btn.addEventListener("click", function () {
        tabs.forEach(function (b) { b.classList.remove("active"); });
        btn.classList.add("active");
        activeTier = btn.getAttribute("data-tier");
        render();
      });
    });

    searchInput.addEventListener("input", render);
    sectorFilter.addEventListener("change", render);
    idFilter.addEventListener("change", render);

    fetch("data/catalog.json")
      .then(function (resp) {
        if (!resp.ok) throw new Error("HTTP " + resp.status);
        return resp.json();
      })
      .then(function (data) {
        entries = data.entries || [];
        var sectors = {};
        entries.forEach(function (e) { sectors[e.sector] = true; });
        Object.keys(sectors).sort().forEach(function (sec) {
          var opt = document.createElement("option");
          opt.value = sec;
          opt.textContent = SECTOR_LABELS[sec] || sec;
          sectorFilter.appendChild(opt);
        });
        render();
      })
      .catch(function () {
        countBadge.textContent = "Modo local";
        tbody.innerHTML =
          '<tr><td colspan="5" class="muted">No se pudo cargar data/catalog.json desde file://. ' +
          'Sirve la carpeta web/ con python3 -m http.server o abre la versión publicada en GitHub Pages.</td></tr>';
      });
  }

  document.addEventListener("DOMContentLoaded", function () {
    initTier0Checklist();
    initCatalog();
  });
})();
