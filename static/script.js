let teamCatalogReady = false;

const teamDisplayNames = {
    "Spain": "España",
    "France": "Francia",
    "Portugal": "Portugal",
    "Argentina": "Argentina",
    "Brazil": "Brasil",
    "England": "Inglaterra",
    "Ecuador": "Ecuador",
    "Netherlands": "Países Bajos",
    "Colombia": "Colombia",
    "Croatia": "Croacia",
    "Germany": "Alemania",
    "Morocco": "Marruecos",
    "South Korea": "Corea del Sur",
    "Mexico": "México",
    "Algeria": "Argelia",
    "Belgium": "Bélgica",
    "Japan": "Japón",
    "Switzerland": "Suiza",
    "Uruguay": "Uruguay",
    "Ivory Coast": "Costa de Marfil",
    "Austria": "Austria",
    "Egypt": "Egipto",
    "Paraguay": "Paraguay",
    "Senegal": "Senegal",
    "Turkey": "Turquía",
    "Australia": "Australia",
    "Canada": "Canadá",
    "Cape Verde": "Cabo Verde",
    "Norway": "Noruega",
    "Tunisia": "Túnez",
    "South Africa": "Sudáfrica",
    "United States": "Estados Unidos",
    "Scotland": "Escocia",
    "New Zealand": "Nueva Zelanda",
    "Saudi Arabia": "Arabia Saudita",
    "Curaçao": "Curazao",
    "Iran": "Irán",
    "Iraq": "Irak",
    "Bosnia and Herzegovina": "Bosnia y Herzegovina",
    "Uzbekistan": "Uzbekistán",
    "Sweden": "Suecia",
    "Panama": "Panamá",
    "Jordan": "Jordania",
    "Ghana": "Ghana",
    "DR Congo": "República Democrática del Congo",
    "Qatar": "Catar",
    "Czech Republic": "República Checa",
    "Haiti": "Haití"
};

function getTeamDisplayName(team) {
    return teamDisplayNames[team] || team;
}

const apiErrorMessages = {
    "MISSING_TEAM": "Debes seleccionar las dos selecciones.",
    "NULL_TEAM": "Debes seleccionar las dos selecciones.",
    "INVALID_TEAM_TYPE": "La selección indicada no tiene un formato válido.",
    "EMPTY_TEAM": "Debes seleccionar las dos selecciones.",
    "SAME_TEAM": "Selecciona dos selecciones diferentes.",
    "UNKNOWN_TEAM": "Una de las selecciones no está disponible.",
    "INVALID_TEAM_RATING": "Una de las selecciones no tiene una clasificación válida.",
    "MISSING_BODY": "No se recibió la solicitud del partido.",
    "UNSUPPORTED_MEDIA_TYPE": "El formato de la solicitud no es compatible.",
    "INVALID_JSON": "La solicitud contiene datos JSON no válidos.",
    "INVALID_JSON_PAYLOAD": "La solicitud debe incluir un objeto válido.",
};

window.addEventListener("DOMContentLoaded", loadTeams);

async function loadTeams() {
    const teamA = document.getElementById("teamA");
    const teamB = document.getElementById("teamB");
    const predictButton = document.getElementById("predictButton");
    const teamsStatus = document.getElementById("teamsStatus");

    teamA.disabled = true;
    teamB.disabled = true;
    predictButton.disabled = true;
    teamsStatus.textContent = "Cargando selecciones...";

    try {
        const response = await fetch(document.body.dataset.teamsUrl);
        if (!response.ok) {
            throw new Error("The team catalog request failed.");
        }

        const payload = await response.json();
        if (
            !payload ||
            !Array.isArray(payload.teams) ||
            payload.teams.length === 0 ||
            payload.teams.some(team => typeof team !== "string" || !team.trim()) ||
            new Set(payload.teams.map(team => team.toLowerCase())).size !==
                payload.teams.length
        ) {
            throw new Error("The team catalog response is invalid.");
        }

        const localizedTeams = payload.teams
            .map(team => ({
                canonicalName: team,
                displayName: getTeamDisplayName(team)
            }))
            .sort((a, b) => a.displayName.localeCompare(b.displayName, "es"));

        for (const team of localizedTeams) {
            for (const selector of [teamA, teamB]) {
                const option = document.createElement("option");
                option.value = team.canonicalName;
                option.textContent = team.displayName;
                selector.appendChild(option);
            }
        }

        teamA.disabled = false;
        teamB.disabled = false;
        teamCatalogReady = true;
        predictButton.disabled = false;
        teamsStatus.textContent = "";
    } catch (error) {
        console.error(error);
        teamsStatus.textContent = "No se pudo cargar el catálogo de selecciones. Inténtalo de nuevo más tarde.";
    }
}

async function simular() {
    try {
        if (!teamCatalogReady) {
            return;
        }

        const equipo_a = document.getElementById("teamA").value;
        const equipo_b = document.getElementById("teamB").value;

        if (!equipo_a || !equipo_b) {
            renderTextResult("Debes seleccionar las dos selecciones.");
            return;
        }

        if (equipo_a === equipo_b) {
            renderTextResult("Selecciona dos selecciones diferentes.");
            return;
        }

        let response;
        try {
            response = await fetch(document.body.dataset.simulateUrl, {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({
                    equipo_a,
                    equipo_b
                })
            });
        } catch (error) {
            console.error(error);
            renderTextResult("Error de red al solicitar la simulación. Inténtalo de nuevo.");
            return;
        }

        let data;
        try {
            data = await response.json();
        } catch (error) {
            console.error(error);
            renderTextResult("El servidor respondió con datos inesperados.");
            return;
        }

        if (!response.ok) {
            const code = data && data.error ? data.error.code : null;
            renderTextResult(
                apiErrorMessages[code] ||
                "No fue posible simular el partido. Inténtalo de nuevo."
            );
            return;
        }

        if (
            !data ||
            typeof data.equipo_a !== "string" ||
            typeof data.equipo_b !== "string" ||
            typeof data.goles_a !== "number" ||
            typeof data.goles_b !== "number" ||
            typeof data.resultado !== "string" ||
            typeof data.prob_a !== "number" ||
            typeof data.prob_empate !== "number" ||
            typeof data.prob_b !== "number"
        ) {
            renderTextResult("El servidor respondió con datos inesperados.");
            return;
        }

        renderPredictionResult(data);
    } catch (error) {
        console.error(error);
        renderTextResult("No fue posible completar la simulación.");
    }
}

function appendParagraph(parent, text, strongText) {
    const paragraph = document.createElement("p");

    if (strongText !== undefined) {
        const strong = document.createElement("strong");
        strong.textContent = strongText;
        paragraph.appendChild(strong);
        paragraph.appendChild(document.createTextNode(text));
    } else {
        paragraph.textContent = text;
    }

    parent.appendChild(paragraph);
}

function renderTextResult(text) {
    const result = document.getElementById("resultado");
    result.replaceChildren();
    appendParagraph(result, text);
}

function renderPredictionResult(data) {
    const result = document.getElementById("resultado");
    result.replaceChildren();

    const heading = document.createElement("h3");
    heading.textContent = "Resultado de la simulación";
    result.appendChild(heading);

    const teamAName = getTeamDisplayName(data.equipo_a);
    const teamBName = getTeamDisplayName(data.equipo_b);

    appendParagraph(
        result,
        ` ${data.goles_a} - ${data.goles_b} `,
        `${teamAName}: `
    );

    const scoreParagraph = result.lastElementChild;
    const teamB = document.createElement("strong");
    teamB.textContent = ` ${teamBName}`;
    scoreParagraph.appendChild(teamB);

    const winnerName = data.resultado === "Empate"
        ? "Empate"
        : getTeamDisplayName(data.resultado);

    appendParagraph(result, "Marcador simulado");
    appendParagraph(result, `Resultado simulado: ${winnerName}`);
    appendParagraph(result, `Probabilidad de victoria de ${teamAName}: ${(data.prob_a * 100).toFixed(1)}%`);
    appendParagraph(result, `Probabilidad de empate: ${(data.prob_empate * 100).toFixed(1)}%`);
    appendParagraph(result, `Probabilidad de victoria de ${teamBName}: ${(data.prob_b * 100).toFixed(1)}%`);
}
