
import requests
from pathlib import Path

API = "https://api.cobalt.tools/"
PASTA = Path("downloads")
PASTA.mkdir(exist_ok=True)


def baixar_story(link):
    resposta = requests.post(
        API,
        json={"url": link},
        headers={
            "Accept": "application/json",
            "Content-Type": "application/json"
        },
        timeout=30
    )

    resposta.raise_for_status()
    dados = resposta.json()

    if dados.get("status") not in ("tunnel", "redirect"):
        print("Não foi possível obter o Story:", dados)
        return

    arquivo = PASTA / Path(
        dados.get("filename", "story.mp4")
    ).name

    with requests.get(
        dados["url"], stream=True, timeout=60
    ) as download:
        download.raise_for_status()

        with open(arquivo, "wb") as f:
            for bloco in download.iter_content(8192):
                f.write(bloco)

    print(f"Story salvo em: {arquivo}")


while True:
    link = input("\nCole o link do Story (0 para sair): ").strip()

    if link == "0":
        break

    try:
        baixar_story(link)
    except Exception as e:
        print(f"Erro: {e}")
