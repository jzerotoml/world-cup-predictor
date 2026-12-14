const teams = [
"Spain",
"France",
"Portugal",
"Argentina",
"Brazil",
"England",
"Ecuador",
"Netherlands",
"Colombia",
"Croatia",
"Germany",
"Morocco",
"South Korea",
"Mexico",
"Algeria",
"Belgium",
"Japan",
"Switzerland",
"Uruguay",
"Ivory",
"Austria",
"Egypt",
"Paraguay",
"Senegal",
"Turkey",
"Australia",
"Canada",
"Cape Verde",
"Norway",
"Tunisia",
"South Africa",
"United States",
"Scotland",
"New Zealand",
"Saudi Arabia",
"Curaçao",
"Iran",
"Iraq",
"Bosnia and Herzegovina",
"Uzbekistan",
"Sweden",
"Panama",
"Jordan",
"Ghana",
"DR Congo",
"Qatar",
"Czech Republic",
"Haiti"
];

window.onload = () => {

    const teamA = document.getElementById("teamA");
    const teamB = document.getElementById("teamB");

    teams.forEach(team => {

        const optionA = document.createElement("option");
        optionA.value = team;
        optionA.textContent = team;
        teamA.appendChild(optionA);

        const optionB = document.createElement("option");
        optionB.value = team;
        optionB.textContent = team;
        teamB.appendChild(optionB);
    });
};

async function simular() {

    try {

        const equipo_a = document.getElementById("teamA").value;
        const equipo_b = document.getElementById("teamB").value;

        if (!equipo_a || !equipo_b || equipo_a === equipo_b) {

            document.getElementById("resultado").innerHTML =
                "Please select two different teams.";

            return;
        }

        const response = await fetch("http://127.0.0.1:5000/simular", {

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
