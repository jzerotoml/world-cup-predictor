let teamCatalogReady = false;

window.addEventListener("DOMContentLoaded", loadTeams);

async function loadTeams() {
    const teamA = document.getElementById("teamA");
    const teamB = document.getElementById("teamB");
    const predictButton = document.getElementById("predictButton");
    const teamsStatus = document.getElementById("teamsStatus");

    teamA.disabled = true;
    teamB.disabled = true;
    predictButton.disabled = true;
    teamsStatus.textContent = "Loading teams...";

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

        for (const team of payload.teams) {
            for (const selector of [teamA, teamB]) {
                const option = document.createElement("option");
                option.value = team;
                option.textContent = team;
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
        teamsStatus.textContent = "Unable to load teams. Please try again later.";
    }
}

async function simular() {

    try {

        if (!teamCatalogReady) {
            return;
        }

        const equipo_a = document.getElementById("teamA").value;
        const equipo_b = document.getElementById("teamB").value;

        if (!equipo_a || !equipo_b || equipo_a === equipo_b) {

            document.getElementById("resultado").innerHTML =
                "Please select two different teams.";

            return;
        }

        const response = await fetch(document.body.dataset.simulateUrl, {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                equipo_a,
                equipo_b
            })
        });

        const data = await response.json();

        document.getElementById("resultado").innerHTML = `
            <h3>Prediction Result</h3>

            <p>
                <strong>${data.equipo_a}</strong>
                ${data.goles_a}
                -
                ${data.goles_b}
                <strong>${data.equipo_b}</strong>
            </p>

            <p>Winner: ${data.resultado}</p>

            <p>${data.equipo_a}: ${(data.prob_a * 100).toFixed(1)}%</p>
            <p>Draw: ${(data.prob_empate * 100).toFixed(1)}%</p>
            <p>${data.equipo_b}: ${(data.prob_b * 100).toFixed(1)}%</p>
        `;

    } catch (error) {

        console.error(error);

        document.getElementById("resultado").innerHTML =
            "Error connecting to server.";
    }
}
