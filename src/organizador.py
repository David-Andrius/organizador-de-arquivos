from pathlib import Path
import shutil
import sys

CATEGORIAS = {
    "Imagens": {".jpg", ".jpeg", ".png", ".gif", ".webp", ".bmp", ".svg", ".ico"},
    "Documentos": {".pdf", ".doc", ".docx", ".txt", ".rtf", ".odt", ".ppt", ".pptx", ".md"},
    "Planilhas": {".xls", ".xlsx", ".csv", ".ods"},
    "Instaladores": {".exe", ".msi", ".dmg", ".pkg", ".deb", ".rpm", ".apk"},
    "Compactados": {".zip", ".rar", ".7z", ".tar", ".gz"},
}


def obter_arquivo_atual() -> set[Path]:
    """Retorna os caminhos do script ou .exe em execução para evitar auto-movimentação."""
    protegidos = set()
    if getattr(sys, "frozen", False):
        protegidos.add(Path(sys.executable).resolve())
    else:
        protegidos.add(Path(__file__).resolve())
    return protegidos


def descobrir_categoria(extensao: str) -> str:
    """Retorna o nome da subpasta de acordo com a extensão do arquivo."""
    ext = extensao.lower()
    for categoria, extensoes in CATEGORIAS.items():
        if ext in extensoes:
            return categoria
    return "Outros"


def resolver_destino(pasta_destino: Path, nome_arquivo: str) -> Path:
    """Evita sobrescrever arquivos existentes adicionando (1), (2), etc."""
    candidato = pasta_destino / nome_arquivo
    if not candidato.exists():
        return candidato

    base = Path(nome_arquivo)
    stem = base.stem
    sufixo = base.suffix
    contador = 1

    while True:
        novo_nome = f"{stem} ({contador}){sufixo}"
        candidato = pasta_destino / novo_nome
        if not candidato.exists():
            return candidato
        contador += 1


def organizar_pasta(pasta_alvo: Path) -> dict:
    """Organiza os arquivos da pasta_alvo em subpastas por categoria."""
    protegidos = obter_arquivo_atual()
    resumo = {cat: 0 for cat in CATEGORIAS}
    resumo["Outros"] = 0
    movidos = []
    erros = []

    for item in pasta_alvo.iterdir():
        if not item.is_file():
            continue

        if item.resolve() in protegidos:
            continue

        categoria = descobrir_categoria(item.suffix)
        subpasta = pasta_alvo / categoria
        destino = resolver_destino(subpasta, item.name)

        try:
            subpasta.mkdir(parents=True, exist_ok=True)
            shutil.move(str(item), str(destino))
            resumo[categoria] += 1
            movidos.append((item.name, categoria, destino.name))
        except (OSError, shutil.Error) as erro:
            erros.append((item.name, str(erro)))

    return {
        "resumo": resumo,
        "movidos": movidos,
        "erros": erros,
    }


def exibir_relatorio(pasta_alvo: Path, resultado: dict) -> None:
    """Exibe um resumo detalhado no terminal após a organização."""
    resumo = resultado["resumo"]
    movidos = resultado["movidos"]
    erros = resultado["erros"]

    print("\n=== RELATÓRIO DE ORGANIZAÇÃO ===")
    print(f"Pasta analisada: {pasta_alvo}\n")

    if movidos:
        print("Arquivos movidos:")
        for nome_original, categoria, nome_final in movidos:
            if nome_original != nome_final:
                print(f"  - {nome_original} -> {categoria}/{nome_final} (renomeado por conflito)")
            else:
                print(f"  - {nome_original} -> {categoria}/{nome_final}")
        print()
    else:
        print("Nenhum arquivo novo foi movido.\n")

    print("Resumo por categoria:")
    for categoria, total in resumo.items():
        print(f"  - {categoria}: {total}")

    print(f"\nTotal de arquivos movidos: {len(movidos)}")

    if erros:
        print("\nOcorreram erros ao mover alguns arquivos:")
        for nome_arquivo, mensagem in erros:
            print(f"  - {nome_arquivo}: {mensagem}")

    print("=" * 32 + "\n")


def solicitar_pasta() -> Path | None:
    """Lê e valida o caminho da pasta a ser organizada."""
    print("\nDigite o caminho da pasta que deseja organizar")
    print("ou pressione ENTER para usar a pasta atual onde o programa está.")
    caminho_digitado = input("Caminho: ").strip().strip('"')

    if not caminho_digitado:
        if getattr(sys, "frozen", False):
            return Path(sys.executable).resolve().parent
        return Path.cwd()

    caminho = Path(caminho_digitado).expanduser()

    if not caminho.exists():
        print("\nErro: o caminho informado não existe.\n")
        return None

    if not caminho.is_dir():
        print("\nErro: o caminho informado não é uma pasta.\n")
        return None

    return caminho.resolve()


def main() -> None:
    while True:
        print("=== ORGANIZADOR AUTOMÁTICO DE ARQUIVOS ===")
        print("1. Organizar uma pasta")
        print("2. Sair")

        escolha = input("\nEscolha uma opção: ").strip()

        if escolha == "1":
            pasta_alvo = solicitar_pasta()
            if pasta_alvo:
                resultado = organizar_pasta(pasta_alvo)
                exibir_relatorio(pasta_alvo, resultado)
        elif escolha == "2":
            print("\nEncerrando o Organizador de Arquivos. Até mais!\n")
            break
        else:
            print("\nOpção inválida. Escolha 1 ou 2.\n")


if __name__ == "__main__":
    main()