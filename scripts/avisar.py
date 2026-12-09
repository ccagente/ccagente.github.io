"""Envia o aviso do dia (Web Push) para todos os celulares cadastrados.

Uso: python scripts/avisar.py "Título" "Texto do aviso" [url]

Os celulares ficam nas issues abertas com label `push-inscricao` (corpo = código CCA1:...).
A chave privada VAPID vem da variável de ambiente VAPID_PRIVATE_KEY (nunca no repositório).
Inscrição expirada (404/410) tem a issue fechada com um comentário.
"""
import base64
import json
import os
import subprocess
import sys

from pywebpush import WebPushException, webpush

REPO = os.environ.get("CC_REPO", "ccagente/ccagente.github.io")


def gh(*args):
    return subprocess.run(["gh", *args], capture_output=True, text=True, check=True).stdout


def decodifica(codigo):
    codigo = "".join(codigo.split())
    if not codigo.startswith("CCA1:"):
        raise ValueError("código sem o prefixo CCA1:")
    b = codigo[5:]
    return json.loads(base64.urlsafe_b64decode(b + "=" * (-len(b) % 4)))


def main():
    if len(sys.argv) < 3:
        sys.exit("uso: avisar.py TITULO TEXTO [URL]")
    chave = os.environ.get("VAPID_PRIVATE_KEY", "").strip()
    if not chave:
        sys.exit("ERRO: variável VAPID_PRIVATE_KEY não definida no ambiente. Aviso não enviado.")
    titulo, texto = sys.argv[1], sys.argv[2]
    url = sys.argv[3] if len(sys.argv) > 3 else "https://ccagente.github.io/"
    dados = json.dumps({"title": titulo, "body": texto, "url": url}, ensure_ascii=False)

    issues = json.loads(gh("api", f"repos/{REPO}/issues?state=open&labels=push-inscricao&per_page=100"))
    enviados, falhas = 0, 0
    for it in issues:
        try:
            sub = decodifica(it.get("body") or "")
        except Exception as e:  # código colado errado
            print(f"#{it['number']}: código inválido ({e})")
            falhas += 1
            continue
        try:
            webpush(subscription_info=sub, data=dados, vapid_private_key=chave,
                    vapid_claims={"sub": "https://ccagente.github.io"}, ttl=86400)
            enviados += 1
        except WebPushException as e:
            st = getattr(e.response, "status_code", None)
            if st in (404, 410):
                gh("issue", "comment", str(it["number"]), "--repo", REPO, "--body",
                   "Este celular deixou de aceitar avisos (inscrição expirada). Ative de novo no app e mande o novo código.")
                gh("issue", "close", str(it["number"]), "--repo", REPO)
                print(f"#{it['number']}: inscrição expirada, issue fechada")
            else:
                print(f"#{it['number']}: falhou ({st}) {e}")
            falhas += 1
    print(f"avisos enviados: {enviados} · falhas: {falhas} · celulares cadastrados: {len(issues)}")


if __name__ == "__main__":
    main()
