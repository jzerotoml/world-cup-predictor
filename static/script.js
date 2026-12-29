let teamCatalogReady = false;
let flagCatalog = {};
let simulationInProgress = false;

const teamDisplayNames = {
    "Spain": "España", "France": "Francia", "Portugal": "Portugal", "Argentina": "Argentina", "Brazil": "Brasil", "England": "Inglaterra", "Ecuador": "Ecuador", "Netherlands": "Países Bajos", "Colombia": "Colombia", "Croatia": "Croacia", "Germany": "Alemania", "Morocco": "Marruecos", "South Korea": "Corea del Sur", "Mexico": "México", "Algeria": "Argelia", "Belgium": "Bélgica", "Japan": "Japón", "Switzerland": "Suiza", "Uruguay": "Uruguay", "Ivory Coast": "Costa de Marfil", "Austria": "Austria", "Egypt": "Egipto", "Paraguay": "Paraguay", "Senegal": "Senegal", "Turkey": "Turquía", "Australia": "Australia", "Canada": "Canadá", "Cape Verde": "Cabo Verde", "Norway": "Noruega", "Tunisia": "Túnez", "South Africa": "Sudáfrica", "United States": "Estados Unidos", "Scotland": "Escocia", "New Zealand": "Nueva Zelanda", "Saudi Arabia": "Arabia Saudita", "Curaçao": "Curazao", "Iran": "Irán", "Iraq": "Irak", "Bosnia and Herzegovina": "Bosnia y Herzegovina", "Uzbekistan": "Uzbekistán", "Sweden": "Suecia", "Panama": "Panamá", "Jordan": "Jordania", "Ghana": "Ghana", "DR Congo": "República Democrática del Congo", "Qatar": "Catar", "Czech Republic": "República Checa", "Haiti": "Haití"
};

function getTeamDisplayName(team) { return teamDisplayNames[team] || team; }

const apiErrorMessages = {
    "MISSING_TEAM": "Debes seleccionar las dos selecciones.", "NULL_TEAM": "Debes seleccionar las dos selecciones.", "INVALID_TEAM_TYPE": "La selección indicada no tiene un formato válido.", "EMPTY_TEAM": "Debes seleccionar las dos selecciones.", "SAME_TEAM": "Selecciona dos selecciones diferentes.", "UNKNOWN_TEAM": "Una de las selecciones no está disponible.", "INVALID_TEAM_RATING": "Una de las selecciones no tiene una clasificación válida.", "MISSING_BODY": "No se recibió la solicitud del partido.", "UNSUPPORTED_MEDIA_TYPE": "El formato de la solicitud no es compatible.", "INVALID_JSON": "La solicitud contiene datos JSON no válidos.", "INVALID_JSON_PAYLOAD": "La solicitud debe incluir un objeto válido."
};

window.addEventListener("DOMContentLoaded", () => {
    initializeNavigation();
    loadTeams();
});

function initializeNavigation() {
    const header = document.querySelector(".site-header");
    const toggle = document.querySelector(".nav-toggle");
    const navigation = document.getElementById("site-navigation");
    if (!header || !toggle || !navigation) return;

    const menuLinks = navigation.querySelectorAll("a");
    const setMenuState = (isOpen) => {
        header.classList.toggle("menu-open", isOpen);
        toggle.setAttribute("aria-expanded", String(isOpen));
        toggle.setAttribute("aria-label", isOpen ? "Cerrar navegación" : "Abrir navegación");
        menuLinks.forEach(link => link.tabIndex = isOpen || window.innerWidth > 900 ? 0 : -1);
    };

    const closeMenu = () => setMenuState(false);
    setMenuState(false);
    toggle.addEventListener("click", () => setMenuState(!header.classList.contains("menu-open")));
    navigation.addEventListener("click", event => {
        if (event.target.closest("a")) closeMenu();
    });
    document.addEventListener("click", event => {
        if (header.classList.contains("menu-open") && !header.contains(event.target)) closeMenu();
    });
    document.addEventListener("keydown", event => {
        if (event.key === "Escape" && header.classList.contains("menu-open")) {
            closeMenu();
            toggle.focus();
        }
    });
    window.addEventListener("resize", () => {
        if (window.innerWidth > 900) {
            header.classList.remove("menu-open");
            toggle.setAttribute("aria-expanded", "false");
        }
        menuLinks.forEach(link => link.tabIndex = window.innerWidth > 900 || header.classList.contains("menu-open") ? 0 : -1);
    });
}

async function loadTeams() {
    const teamA = document.getElementById("teamA");
    const teamB = document.getElementById("teamB");
    const predictButton = document.getElementById("predictButton");
    const teamsStatus = document.getElementById("teamsStatus");
    if (!teamA || !teamB || !predictButton || !teamsStatus) return;
    teamsStatus.textContent = "Cargando selecciones...";
    teamA.disabled = true; teamB.disabled = true; predictButton.disabled = true;

    try {
        const [teamsResponse, flagsResponse] = await Promise.all([
            fetch(document.body.dataset.teamsUrl),
            fetch(document.body.dataset.flagsUrl)
        ]);
        if (!teamsResponse.ok || !flagsResponse.ok) throw new Error("Resource request failed.");
        const payload = await teamsResponse.json();
        flagCatalog = await flagsResponse.json();
        if (!payload || !Array.isArray(payload.teams) || payload.teams.length === 0 || payload.teams.some(team => typeof team !== "string" || !team.trim()) || new Set(payload.teams.map(team => team.toLowerCase())).size !== payload.teams.length) throw new Error("The team catalog response is invalid.");
        if (payload.teams.some(team => typeof flagCatalog[team] !== "string" || !flagCatalog[team].endsWith(".svg"))) throw new Error("The flag catalog response is invalid.");

        const localizedTeams = payload.teams.map(team => ({ canonicalName: team, displayName: getTeamDisplayName(team) })).sort((a, b) => a.displayName.localeCompare(b.displayName, "es"));
        for (const team of localizedTeams) {
            for (const selector of [teamA, teamB]) {
                const option = document.createElement("option");
                option.value = team.canonicalName;
                option.textContent = team.displayName;
                selector.appendChild(option);
            }
        }
        teamA.disabled = false; teamB.disabled = false; teamCatalogReady = true; teamsStatus.textContent = "";
        teamA.addEventListener("change", updateMatchupPreview);
        teamB.addEventListener("change", updateMatchupPreview);
        updateMatchupPreview();
        updatePredictButton();
    } catch (error) {
        console.error(error);
        teamsStatus.textContent = "No se pudo cargar el catálogo de selecciones. Inténtalo de nuevo más tarde.";
    }
}

function updatePredictButton() {
    const teamA = document.getElementById("teamA").value;
    const teamB = document.getElementById("teamB").value;
    document.getElementById("predictButton").disabled = !teamCatalogReady || !teamA || !teamB || teamA === teamB || simulationInProgress;
}

function updateMatchupPreview() {
    const teamA = document.getElementById("teamA").value;
    const teamB = document.getElementById("teamB").value;
    updateTeamPanel("A", teamA);
    updateTeamPanel("B", teamB);
    updatePredictButton();
}

function updateTeamPanel(side, team) {
    const panel = document.getElementById(`teamPanel${side}`);
    const name = document.getElementById(`teamName${side}`);
    name.textContent = team ? getTeamDisplayName(team) : `Selección ${side === "A" ? "1" : "2"}`;
    panel.style.backgroundImage = team && flagCatalog[team] ? `url("/static/images/flags/${flagCatalog[team]}")` : "none";
    panel.classList.toggle("has-team", Boolean(team));
}

async function simular() {
    if (!teamCatalogReady || simulationInProgress) return;
    const equipo_a = document.getElementById("teamA").value;
    const equipo_b = document.getElementById("teamB").value;
    if (!equipo_a || !equipo_b) { renderTextResult("Debes seleccionar las dos selecciones."); return; }
    if (equipo_a === equipo_b) { renderTextResult("Selecciona dos selecciones diferentes."); return; }
    simulationInProgress = true;
    const button = document.getElementById("predictButton");
    button.disabled = true;
    button.setAttribute("aria-busy", "true");
    document.getElementById("teamsStatus").textContent = "Simulando partido...";
    try {
        let response;
        try {
            response = await fetch(document.body.dataset.simulateUrl, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ equipo_a, equipo_b }) });
        } catch (error) { console.error(error); renderTextResult("Error de red al solicitar la simulación. Inténtalo de nuevo."); return; }
        let data;
        try { data = await response.json(); } catch (error) { console.error(error); renderTextResult("El servidor respondió con datos inesperados."); return; }
        if (!response.ok) { const code = data && data.error ? data.error.code : null; renderTextResult(apiErrorMessages[code] || "No fue posible simular el partido. Inténtalo de nuevo."); return; }
        if (!data || typeof data.equipo_a !== "string" || typeof data.equipo_b !== "string" || typeof data.goles_a !== "number" || typeof data.goles_b !== "number" || typeof data.resultado !== "string" || typeof data.prob_a !== "number" || typeof data.prob_empate !== "number" || typeof data.prob_b !== "number") { renderTextResult("El servidor respondió con datos inesperados."); return; }
        renderPredictionResult(data);
    } catch (error) { console.error(error); renderTextResult("No fue posible completar la simulación."); }
    finally { simulationInProgress = false; button.removeAttribute("aria-busy"); updatePredictButton(); document.getElementById("teamsStatus").textContent = ""; }
}

function createElement(tag, className, text) {
    const element = document.createElement(tag);
    if (className) element.className = className;
    if (text !== undefined) element.textContent = text;
    return element;
}

function renderTextResult(text) {
    const result = document.getElementById("resultado");
    result.replaceChildren(createElement("p", "result-message", text));
}

function createFlag(team, className) {
    const flag = document.createElement("img");
    flag.className = className;
    flag.src = `/static/images/flags/${flagCatalog[team]}`;
    flag.alt = `Bandera de ${getTeamDisplayName(team)}`;
    flag.width = 84; flag.height = 56;
    return flag;
}

function renderPredictionResult(data) {
    const result = document.getElementById("resultado");
    result.replaceChildren();
    const heading = createElement("h2", "eyebrow results-eyebrow", "//  Resultado de la simulación");
    const score = createElement("div", "result-score");
    const teamA = createElement("div", "result-team result-team--a"); teamA.append(createFlag(data.equipo_a, "result-team__flag"), createElement("strong", "", getTeamDisplayName(data.equipo_a)));
    const teamB = createElement("div", "result-team result-team--b"); teamB.append(createElement("strong", "", getTeamDisplayName(data.equipo_b)), createFlag(data.equipo_b, "result-team__flag"));
    const central = createElement("div", "result-score__central"); central.append(createElement("strong", "result-score__numbers", `${data.goles_a} - ${data.goles_b}`), createElement("span", "result-score__outcome", data.resultado === "Empate" ? "Empate" : `${getTeamDisplayName(data.resultado)} gana`));
    score.append(teamA, central, teamB);
    const probabilityTitle = createElement("h2", "probability-title", "Probabilidades del encuentro");
    const probabilityGrid = createElement("div", "probability-grid");
    const entries = [["Victoria de " + getTeamDisplayName(data.equipo_a), data.prob_a, "probability--a"], ["Empate", data.prob_empate, "probability--draw"], ["Victoria de " + getTeamDisplayName(data.equipo_b), data.prob_b, "probability--b"]];
    entries.forEach(([label, value, style]) => { const item = createElement("div", `probability ${style}`); item.append(createElement("span", "probability__label", label), createElement("strong", "probability__value", `${(value * 100).toFixed(1)}%`)); probabilityGrid.append(item); });
    const bar = createElement("div", "probability-bar"); entries.forEach(([, value, style]) => { const segment = createElement("span", `probability-bar__segment ${style}`); segment.style.width = `${Math.max(0, Math.min(100, value * 100))}%`; segment.setAttribute("aria-hidden", "true"); bar.append(segment); });
    const again = createElement("button", "button button--outline result-again", "↻  Volver a simular"); again.type = "button"; again.addEventListener("click", simular);
    result.append(heading, score, probabilityTitle, probabilityGrid, bar, again);
}
