import json
from urllib.error import URLError
from urllib.request import Request, urlopen


URL = "http://127.0.0.1:5000/simular"


def main():
    payload = json.dumps({
        "equipo_a": "Spain",
        "equipo_b": "Brazil",
    }).encode("utf-8")
    request = Request(
        URL,
        data=payload,
        headers={"Content-Type": "application/json"},
        method="POST",
    )

    try:
        with urlopen(request, timeout=10) as response:
            print(json.dumps(json.loads(response.read().decode("utf-8")), ensure_ascii=False))
    except URLError as error:
        print(f"No se pudo conectar al servidor: {error}")


if __name__ == "__main__":
    main()
