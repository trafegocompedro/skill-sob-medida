"""Confere uma skill e, se pedido, monta o .zip para instalar. Só usa o que já vem com o Python.

  python3 conferir_skill.py <pasta da skill>
  python3 conferir_skill.py <pasta da skill> --zip <pasta de saída>

Sai com código 1 e a lista de erros se algo impedir o uso. AVISO não impede.
"""
import pathlib
import re
import sys
import zipfile

FORA = {"__pycache__", "node_modules", ".git", ".DS_Store"}
TEXTO = {".md", ".txt", ".py", ".js", ".ts", ".json", ".csv", ".html", ".css", ".sh", ".yaml", ".yml", ".toml"}
CHAVES = {
    "chave de API": r"\bsk-[A-Za-z0-9_-]{16,}|\bAIza[A-Za-z0-9_-]{20,}|\bAKIA[A-Z0-9]{16}\b",
    "token": r"\bgh[pousr]_[A-Za-z0-9]{20,}|\bgithub_pat_\w{20,}|\bEAA[A-Za-z0-9]{20,}|\bxox[abp]-[A-Za-z0-9-]{10,}",
    "chave privada": r"-----BEGIN [A-Z ]*PRIVATE KEY-----",
    "senha escrita no texto": r"(?i)\b(?:senha|password|client_secret|access_token)\s*[:=]\s*[\"'][^\"'\s]{6,}[\"']",
}


def arquivos(pasta):
    return sorted(p for p in pasta.rglob("*") if p.is_file() and not FORA & set(p.relative_to(pasta).parts))


def cabecalho(texto):
    """Lê o topo do SKILL.md. Devolve (campos, erros)."""
    m = re.match(r"---\r?\n(.*?)\r?\n---\r?\n", texto, re.S)
    if not m:
        return {}, ["o SKILL.md não começa com o cabeçalho entre duas linhas ---"]
    campos, erros = {}, []
    for linha in m.group(1).splitlines():
        if not linha.strip() or linha[0] in " \t#":
            continue
        chave, sep, valor = linha.partition(":")
        valor = valor.strip()
        if not sep:
            erros.append(f"linha do cabeçalho sem dois-pontos: {linha[:60]}")
            continue
        if chave in ("name", "description"):
            if valor[:1] in (">", "|"):
                erros.append(f"{chave}: escreva numa linha só, sem {valor[:1]}")
            entre_aspas = len(valor) > 1 and valor[0] == valor[-1] and valor[0] in "\"'"
            if entre_aspas:
                valor = valor[1:-1]
            elif re.search(r":\s|\s#", valor) or valor[:1] in "\"'[{&*!%@`":
                erros.append(f"{chave}: tem um sinal que quebra o cabeçalho (dois-pontos com espaço, # ou aspas no começo)")
        campos[chave.strip()] = valor
    return campos, erros


def conferir(pasta):
    md = pasta / "SKILL.md"
    if not md.is_file():
        return ["não achei o SKILL.md nesta pasta"], []
    erros, avisos = [], []
    textos = {}
    for p in arquivos(pasta):
        if p.suffix.lower() not in TEXTO:
            continue
        try:
            textos[p.relative_to(pasta).as_posix()] = p.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            erros.append(f"{p.relative_to(pasta)}: salve em UTF-8")
    if "SKILL.md" not in textos:
        return erros, avisos
    texto = textos["SKILL.md"]
    campos, erros_topo = cabecalho(texto)
    erros += erros_topo
    nome, descricao = campos.get("name", ""), campos.get("description", "")
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", nome) or len(nome) > 64:
        erros.append("name: use só letras minúsculas sem acento, números e hífen, até 64 caracteres")
    elif nome != pasta.name:
        erros.append(f"name ({nome}) diferente do nome da pasta ({pasta.name})")
    if not descricao:
        erros.append("description: está vazia")
    elif len(descricao) > 1024:
        erros.append(f"description: tem {len(descricao)} caracteres; o limite é 1024")
    elif len(descricao) > 200:
        avisos.append(f"description: tem {len(descricao)} caracteres; acima de 200 o app do Claude pode recusar o envio")
    if re.search(r"[<>]", descricao):
        erros.append("description: tire os sinais de menor e maior")
    if len(texto.splitlines()) > 500:
        avisos.append("SKILL.md com mais de 500 linhas: mova detalhes para referencias/")
    # arquivos citados que não existem, e arquivos que ninguém cita
    citados = set()
    for conteudo in (c for n, c in textos.items() if n.endswith(".md")):
        citados |= set(re.findall(r"(?:referencias|references|modelos|assets|scripts|exemplos?)/[\w./-]*\w\.\w+", conteudo))
    for c in sorted(citados):
        if not (pasta / c).exists():
            erros.append(f"arquivo citado que não existe: {c}")
    tudo = "\n".join(textos.values())
    for n in textos:
        if "/" in n and pathlib.PurePosixPath(n).name not in tudo:
            avisos.append(f"{n}: nenhum texto da skill cita este arquivo, então ele não será lido")
    for n, conteudo in textos.items():
        for rotulo, padrao in CHAVES.items():
            if re.search(padrao, conteudo):
                erros.append(f"{n}: parece ter {rotulo}. Tire e troque no serviço")
        if re.search(r"/Users/\w|/home/\w|[A-Z]:\\Users\\", conteudo):
            avisos.append(f"{n}: cita uma pasta do seu computador; em outro computador não funciona")
    return erros, avisos


def main():
    args = sys.argv[1:]
    if len(args) not in (1, 3) or (len(args) == 3 and args[1] != "--zip"):
        sys.exit(__doc__)
    pasta = pathlib.Path(args[0]).expanduser().resolve()
    if not pasta.is_dir():
        sys.exit(f"Pasta não encontrada: {pasta}")
    erros, avisos = conferir(pasta)
    for a in avisos:
        print("AVISO:", a)
    if erros:
        print("A skill ainda não está pronta:\n- " + "\n- ".join(erros))
        sys.exit(1)
    print(f"Conferida: {pasta.name}, {len(arquivos(pasta))} arquivo(s), sem erros.")
    if len(args) == 3:
        saida = pathlib.Path(args[2]).expanduser().resolve()
        if saida == pasta or pasta in saida.parents:
            sys.exit("A pasta de saída não pode ficar dentro da skill.")
        saida.mkdir(parents=True, exist_ok=True)
        destino = saida / f"{pasta.name}.zip"
        with zipfile.ZipFile(destino, "w", zipfile.ZIP_DEFLATED) as z:
            for p in arquivos(pasta):
                z.write(p, f"{pasta.name}/{p.relative_to(pasta).as_posix()}")
        print(f"Arquivo para instalar: {destino}")


if __name__ == "__main__":
    main()
