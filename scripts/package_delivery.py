"""Build a reviewed source snapshot and document bundle; never delete or publish files."""

import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath
import re
import shutil
import subprocess
import zipfile

ROOT = Path(__file__).resolve().parents[1]
BLOCKED_DIRS = {
    ".git",
    ".venv",
    "venv",
    "env",
    "node_modules",
    "__pycache__",
    ".cache",
    ".pytest_cache",
    ".ruff_cache",
    ".mypy_cache",
    ".tox",
    ".hypothesis",
    ".ipynb_checkpoints",
    "htmlcov",
    "reports",
    "backups",
    "imports",
    "entrega",
    "dist",
    "build",
    ".vscode",
}
BLOCKED_SUFFIXES = {
    ".db",
    ".sqlite",
    ".sqlite3",
    ".dump",
    ".bak",
    ".log",
    ".tmp",
    ".pyc",
    ".pyo",
    ".zip",
    ".pem",
    ".key",
    ".pfx",
    ".p12",
    ".swp",
    ".swo",
    ".crt",
    ".p7b",
}
TOP_FILES = {
    ".gitignore",
    ".gitattributes",
    ".dockerignore",
    ".env.example",
    "compose.yaml",
    "Dockerfile",
    "README.md",
    "APRESENTACAO.md",
    "COMANDOS_APRESENTACAO.txt",
    "ENTREGA_FINAL.md",
    "CHECKLIST_FINAL.md",
    "fintrack.cmd",
    "apresentar-docker.cmd",
    "apresentar-testes.cmd",
    "index.html",
    "package.json",
    "package-lock.json",
    "npm-shrinkwrap.json",
    "yarn.lock",
    "pnpm-lock.yaml",
    "uv.lock",
    "poetry.lock",
    "Pipfile",
    "Pipfile.lock",
    "pyproject.toml",
    "pytest.ini",
    "requirements-dev.txt",
    "LICENSE",
    "LICENSE.md",
}
SECRET_PATTERNS = {
    "private-key": rb"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----",
    "github-token": rb"gh[pousr]_[A-Za-z0-9]{30,}",
    "aws-key": rb"AKIA[0-9A-Z]{16}",
    "jwt": rb"eyJ[A-Za-z0-9_-]{15,}\.eyJ[A-Za-z0-9_-]{15,}\.[A-Za-z0-9_-]{15,}",
    "bearer": rb"Bearer [A-Za-z0-9_.-]{32,}",
}


def digest(data):
    return hashlib.sha256(data).hexdigest()


def forbidden(name):
    path = PurePosixPath(name)
    parts = [part.lower() for part in path.parts]
    leaf = path.name.lower()
    return (
        path.is_absolute()
        or ".." in parts
        or any(part in BLOCKED_DIRS for part in parts)
        or (leaf.startswith(".env") and leaf != ".env.example")
        or leaf.startswith((".coverage", "~$"))
        or path.suffix.lower() in BLOCKED_SUFFIXES
        or ".db-" in leaf
        or ".sqlite" in leaf
        or leaf in {"thumbs.db", ".ds_store"}
    )


def selected(name):
    return not forbidden(name) and (
        name in TOP_FILES
        or name.startswith(("backend/", "src/", "tests/", "scripts/", ".github/"))
        or name.startswith(("deploy/", "docs/projeto-final/", "docs/requisitos_professor/"))
        or name == "docs/requirements.txt"
    )


def inspect_file(root, name):
    path = root / name
    if not path.resolve().is_relative_to(root.resolve()) or any(
        part.is_symlink() for part in [path, *path.parents] if part != root
    ):
        raise ValueError(f"Link ou caminho fora do projeto: {name}")
    content = path.read_bytes()
    for rule, pattern in SECRET_PATTERNS.items():
        if re.search(pattern, content):
            raise ValueError(f"Revisar possível segredo ({rule}) em {name}; valor não exibido.")
    if re.search(rb"^(?:<{7} |>{7} )", content, re.MULTILINE):
        raise ValueError(f"Conflito de merge não resolvido: {name}")
    return content


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT).decode("utf8")


def build(output):
    output = output.resolve()
    delivery = (ROOT / "entrega").resolve()
    if not delivery.is_relative_to(ROOT.resolve()) or not output.is_relative_to(delivery) or output == delivery:
        raise ValueError("Destino deve ser uma nova subpasta dentro de entrega/.")
    if output.exists():
        raise ValueError("Destino já existe; escolha outra subpasta. Nada foi sobrescrito.")
    tracked = set(filter(None, git("ls-files", "-z").split("\0")))
    candidates = tracked | set(filter(None, git("ls-files", "--others", "--exclude-standard", "-z").split("\0")))
    blocked_tracked = sorted(name for name in tracked if forbidden(name))
    if blocked_tracked:
        raise ValueError("Arquivos proibidos já rastreados: " + ", ".join(blocked_tracked))
    files = sorted(name for name in candidates if selected(name) and (ROOT / name).is_file())
    required = {
        "README.md",
        "compose.yaml",
        ".env.example",
        "package.json",
        "backend/requirements.txt",
        "backend/requirements-dev.txt",
        "backend/migrations/versions/0001_initial.py",
        "fintrack.cmd",
        "scripts/apresentacao.py",
    }
    if missing := required - set(files):
        raise ValueError("Arquivos essenciais ausentes: " + ", ".join(sorted(missing)))
    content = {name: inspect_file(ROOT, name) for name in files}
    pdfs = [name for name in files if re.fullmatch(r"docs/projeto-final/0[1-7]_[^/]+\.pdf", name)]
    editables = [name for name in files if re.fullmatch(r"docs/projeto-final/0[1-7]_[^/]+\.(?:docx|pptx)", name)]
    if len(pdfs) != 7 or len(editables) != 7:
        raise ValueError("O pacote configurado espera os sete PDFs e sete editáveis da série 01–07.")
    metadata = {
        "project": "FinTrack",
        "base_commit": git("rev-parse", "HEAD").strip(),
        "kind": "working-tree snapshot; local modifications included; not an academic approval",
        "files": {name: digest(data) for name, data in content.items()},
        "excluded": sorted(candidates - set(files)),
        "security_scan": "Known token/key patterns; not a complete secret-detection certification.",
    }
    output.mkdir(parents=True, exist_ok=False)
    primary = output / "Para_o_professor"
    primary.mkdir()
    archive = primary / "FinTrack_Fonte.zip"
    with zipfile.ZipFile(archive, "w", compression=zipfile.ZIP_DEFLATED) as target:
        for name, data in content.items():
            target.writestr("FinTrack/" + name, data)
        target.writestr("FinTrack/VERSAO_ENTREGA.json", json.dumps(metadata, ensure_ascii=False, indent=2))
    with zipfile.ZipFile(archive) as check:
        if check.testzip() is not None:
            raise ValueError("Falha de integridade no ZIP.")
        for name, expected in metadata["files"].items():
            if digest(check.read("FinTrack/" + name)) != expected:
                raise ValueError("Conteúdo divergente no ZIP: " + name)
    for name in pdfs:
        if PurePosixPath(name).name[:2] in {"01", "02", "03", "04", "05"}:
            shutil.copyfile(ROOT / name, primary / PurePosixPath(name).name)
    shutil.copyfile(
        ROOT / "docs/projeto-final/06_Apresentacao_FinTrack.pptx", primary / "06_Apresentacao_FinTrack.pptx"
    )
    (primary / "LEIA-ME_ENTREGA.txt").write_text(
        "FinTrack - Projeto final de Backend\n"
        "Grupo: Arthur Clemente, Wendel Cavalcante e Wadson Venancio.\n"
        "Repositorio: https://github.com/rth-ur/controle_financeiro\n"
        "Commit-base: " + metadata["base_commit"] + "\n"
        "O ZIP inclui ajustes locais posteriores; VERSAO_ENTREGA.json dentro dele identifica cada arquivo.\n\n"
        "01-05: documentos em PDF. 03 inclui diagramas. 06: slides para a apresentacao em sala.\n"
        "FinTrack_Fonte.zip: extrair e seguir README.md dentro de FinTrack/.\n"
        "Os PDFs de 13/12 sao registros historicos; auditoria e validacao atualizadas estao dentro do ZIP.\n\n"
        "Pendencias declaradas: cronograma confirmado, divisao individual de tarefas, arquitetura/Clean Code "
        "parciais e ensaio/apresentacao em sala. Nao se declara a entrega academica concluida.\n",
        encoding="utf8",
    )
    for name in files:
        if name.startswith("docs/") or name in {
            "README.md",
            "ENTREGA_FINAL.md",
            "CHECKLIST_FINAL.md",
            "APRESENTACAO.md",
        }:
            destination = output / "Documentos" / name
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(ROOT / name, destination)
    (output / "VERSAO_ENTREGA.json").write_text(json.dumps(metadata, ensure_ascii=False, indent=2), encoding="utf8")
    (output / "LEIA-ME.md").write_text(
        "# FinTrack — pacote de entrega\n\n"
        "A pasta [Para_o_professor](Para_o_professor/) reúne cinco PDFs, slides, ZIP e identificação. "
        "Os demais arquivos são apoio da equipe.\n\n"
        "Extraia [FinTrack_Fonte.zip](Para_o_professor/FinTrack_Fonte.zip) em pasta nova. Execute os comandos do README dentro de FinTrack/.\n\n"
        "- [Guia de entrega e pendências](Documentos/ENTREGA_FINAL.md)\n"
        "- [Checklist final](Documentos/CHECKLIST_FINAL.md)\n"
        "- [Validação e limites da reprodução](Documentos/docs/projeto-final/VALIDACAO_ENTREGA.md)\n"
        "- [BRD PDF](Documentos/docs/projeto-final/01_BRD_FinTrack.pdf)\n"
        "- [Evidências PDF](Documentos/docs/projeto-final/05_Documento_Evidencias_FinTrack.pdf)\n\n"
        "Os demais PDFs, editáveis, diagramas e evidências estão em Documentos/docs/projeto-final/. "
        "Os documentos também estão no ZIP, preservando links e comandos.\n\n"
        "VERSAO_ENTREGA.json identifica o commit-base e cada arquivo. SHA256SUMS.txt cobre o pacote. "
        "Há pendências obrigatórias: pacote preparado não significa aprovação ou entrega acadêmica concluída.\n",
        encoding="utf8",
    )
    sums = [
        f"{digest(path.read_bytes())}  {path.relative_to(output).as_posix()}"
        for path in sorted(output.rglob("*"))
        if path.is_file()
    ]
    (output / "SHA256SUMS.txt").write_text("\n".join(sums) + "\n", encoding="utf8")
    print(f"Pacote criado: {output}\nArquivos fonte: {len(files)}\nZIP SHA256: {digest(archive.read_bytes())}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True, help="Nova subpasta em entrega/; não sobrescreve.")
    try:
        build(parser.parse_args().output)
    except (OSError, ValueError, subprocess.CalledProcessError) as error:
        raise SystemExit(str(error)) from None
