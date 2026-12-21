# Preenche o campo "assunto" das fichas que ainda nao tem. Uso: python ferramentas/assunto.py data/fichas.json --grava
# A mesma regra existe no app (index.html, funcao assuntoDe). Mudou aqui, mude la.
import json, sys, collections, unicodedata
NORMAS = {"portaria","resolucao cib","resolucao","nota tecnica","decreto","lei","instrucao normativa","deliberacao"}
DINTIPO = {"consulta publica","edital","chamamento","chamamento publico","adesao"}
DINTEMA = {"financiamento","emendas","investimento"}
def n(s):
    s = unicodedata.normalize("NFD", str(s or "")).encode("ascii","ignore").decode().lower().strip()
    return s
def assunto_de(f):
    t = n(f.get("tipo"))
    if f.get("fonte") == "ig" or t in ("post","video"): return "Redes sociais"
    if f.get("prazo") or t in DINTIPO: return "Dinheiro e prazos"
    if t in NORMAS: return "Legislação"
    if n(f.get("tema")) in DINTEMA: return "Dinheiro e prazos"
    return "Notícias"
if __name__ == "__main__":
    p = sys.argv[1]; grava = len(sys.argv) > 2 and sys.argv[2] == "--grava"
    rawb = open(p, "rb").read(); crlf = b"\r\n" in rawb
    raw = rawb.decode("utf-8").replace("\r\n", "\n")
    F = json.loads(raw)
    c = collections.Counter()
    for f in F:
        a = f.get("assunto") or assunto_de(f)
        c[a] += 1
        if grava and not f.get("assunto"):
            novo = {}
            for k, v in f.items():
                novo[k] = v
                if k == "tema": novo["assunto"] = a
            if "assunto" not in novo: novo["assunto"] = a
            f.clear(); f.update(novo)
    print(len(F), dict(c))
    if len(sys.argv) > 2 and sys.argv[2] == "--teste":
        ind = 1 if raw.startswith("[\n ") else None
        print("ida e volta igual:", json.dumps(F, ensure_ascii=False, indent=ind) == raw.rstrip("\n"))
    if grava:
        # mesmo formato do arquivo original
        ind = 1 if raw.startswith("[\n ") else None
        open(p, "w", encoding="utf-8", newline="\r\n" if crlf else "\n").write(json.dumps(F, ensure_ascii=False, indent=ind) + ("\n" if raw.endswith("\n") else ""))
