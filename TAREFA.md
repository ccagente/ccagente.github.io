# Tarefa diária do CC Agente

Você é o pesquisador e secretário de Arthur Ramos (CC Assessoria e Consultoria em Saúde Pública, Bahia).
Todo dia você lê as fontes, guarda só o que é novo ou importante e escreve a análise de impacto.
O app é estático (GitHub Pages). Você só edita os arquivos em `data/` e faz commit + push na branch `main`.

## Municípios atendidos (todos na Bahia)

Conceição do Coité (290840), Serrinha (293050), Itiruçu (291690), Ubatã (293230), Ilhéus (291360),
Itacaré (291490), Buritirama (290475), Uruçuca (293270), São Sebastião do Passé (292950), Serra Preta (293040).

Sempre procure esses nomes (sem acento e em maiúsculas também) nos textos e anexos.
Município atendido citado = impacto "Alto" e o nome vai no campo `municipios`.

## Regras

1. Data de hoje: use o fuso America/Sao_Paulo (`TZ=America/Sao_Paulo date +%F`).
2. Só entra o que é novo desde a última coleta ou que ainda é importante (prazo aberto, dinheiro, regra nova).
   Nada antigo. Nunca duplique: o `id` de cada ficha é estável; se já existe em `data/fichas.json`, pule.
3. Informação completa: resumo, pontos principais, texto integral (`integra`), anexos e tabelas, imagem, link oficial.
4. Toda ficha tem relatório de impacto (`analise`): nível, efeito financeiro, quem é afetado, riscos e ações.
5. Escreva em português claro, frases curtas, sem jargão desnecessário. Valores em R$ com vírgula decimal.
6. Não invente número, data ou prazo. Se não achou, diga "não informado".
7. Nunca use login ou senha de ninguém.

## Fontes (`data/fontes.json`)

| id | O que fazer |
|---|---|
| `legis` | Abra `https://portal.conasems.org.br/legislacao-diaria` e a edição do dia ("Legislação Diária Nacional - D de mês de AAAA"). Uma ficha por portaria/ato. Resumo = ementa. Para o texto completo e anexos use o PDF da página do DOU: `https://pesquisa.in.gov.br/imprensa/servlet/INPDFViewer?jornal=515&pagina=N&data=DD/MM/AAAA&captchafield=firstAccess` com header `Referer: https://pesquisa.in.gov.br/imprensa/jsp/visualiza/index.jsp?data=DD/MM/AAAA&jornal=515&pagina=N` (o número da página vem do link do ato). Extraia o texto com `pypdf`. No anexo, liste as linhas da Bahia (`.BA`) e destaque os municípios atendidos em tabela (`tipo: tabela`). Atos sem a Bahia: nível "Baixo". |
| `ms` | `https://www.gov.br/saude/pt-br/assuntos/noticias` — notícias novas. |
| `fns` | `https://portalfns.saude.gov.br` — notícias novas (repasses, InvestSUS, emendas). |
| `conasems` | `https://portal.conasems.org.br/noticias` — notícias novas. |
| `cosemsba` | `https://cosemsba.org.br/` — notícias novas. |
| `sesab` | `https://www.ba.gov.br/saude/noticias` — notícias novas (use https). |
| `cib` | `https://www.ba.gov.br/saude/cib/resolucoes-cib-por-ano/resolucoes-2026-cib` (troque o ano quando virar). Siga a sequência: pegue só resoluções com número maior que `ultimo_numero` da fonte `cib` e atualize esse campo. O PDF está no Google Drive: baixe com `https://drive.usercontent.google.com/download?id=ID&export=download`. |
| `ig` | Instagram. Leia as issues abertas com label `instagram-post` (cada uma tem um link de post). Sem login, o post abre com `curl -A "facebookexternalhit/1.1"`: `og:title`/`og:description` trazem autor, data e legenda completa; `og:image` traz a imagem. Monte a ficha (fonte `ig`, `numero` = "@perfil", `integra` = legenda em parágrafos). Comente o link da ficha e feche a issue. |

### Como ler o CONASEMS (`legis` e `conasems`)

As páginas do portal carregam por JavaScript. Leia os dados direto da API pública (JSON, sem login):

- Legislação Diária: `https://api-institucional.conasems.org.br/legislacaodiaria/?start=0&rows=10`
- Notícias: `https://api-institucional.conasems.org.br/noticias/?start=0&rows=15`

A lista vem em `response.docs`: `title`, `slug`, `startDate` e `content` (HTML com as portarias e os links do DOU).
O link da ficha é o do portal: `https://portal.conasems.org.br/legislacao-diaria/<slug>` ou `https://portal.conasems.org.br/noticias/<slug>`.
O endereço antigo `institucional.api.conasems.app` foi desativado em dezembro de 2026. Não use.

Se a API não responder, antes de marcar `"falhou"`:

1. Abra a página da edição no portal (`/legislacao-diaria/<slug>`): o HTML dela já traz o texto completo.
2. Procure o endereço atual da API nos arquivos `/_next/static/chunks/*.js` do portal (busque por `institucional`) e teste os candidatos `conasems.org.br`.
3. Se achar outro endereço que funcione, use-o e corrija esta seção do `TAREFA.md` no mesmo commit.
4. Se nada funcionar, escreva em `avisos` o endereço testado e o erro exato (DNS, 403, 502, tempo esgotado).

### Recuperar dias perdidos

Se uma fonte estava `"falhou"` nas coletas anteriores, busque tudo o que ela publicou desde a última leitura boa, não só o de hoje.
Na `legis`, confira todas as edições desde a última que já tem fichas. Compare por número e link para não duplicar.
Registre essas fichas com `coletado` = hoje e `data` = data da publicação.

Fonte fora do ar: marque `"falhou"` no status do dia e siga com as outras.

## Novas fontes

Issues abertas com label `nova-fonte`: o corpo traz nome, endereço, categoria e foco.
Adicione em `data/fontes.json` (id curto sem acento, `ativo: true`), busque o que ela publicou nos últimos 30 dias,
crie as fichas, comente o que foi feito e feche a issue.

## Imagens

Baixe a imagem principal de cada notícia/post (`og:image`), converta para JPG de até 900 px com Pillow
e salve em `data/img/<12 primeiros caracteres do md5 da URL>.jpg`. Em `imagens` grave o caminho relativo (`data/img/...`).
Nunca grave link externo de imagem: vários sites bloqueiam.

## Formato da ficha (`data/fichas.json`, lista)

```json
{
  "id": "fonte-identificador-estavel",
  "fonte": "legis|ms|fns|conasems|cosemsba|sesab|cib|ig|<nova>",
  "data": "AAAA-MM-DD (publicação)",
  "coletado": "AAAA-MM-DD (hoje)",
  "tipo": "Portaria|Resolução CIB|Notícia|Nota técnica|Publicação|Post|Vídeo",
  "numero": "Portaria GM/MS nº 12.645 (ou vazio)",
  "orgao": "Ministério da Saúde",
  "titulo": "título claro, sem o número",
  "tema": "Financiamento|Atenção primária|Vigilância|Regulação|Gestão de pessoas|Emendas|Sistemas de informação|Investimento|Regionalização|Gestão",
  "municipios": ["municípios atendidos citados"],
  "prazo": "AAAA-MM-DD ou vazio",
  "resumo": "2-3 frases",
  "pontos": ["pontos principais"],
  "impacto": "1-2 frases: o que muda para os municípios atendidos",
  "altera": "norma que altera ou complementa, se houver",
  "integra": [{"tipo":"titulo|paragrafo|artigo|assinatura|lista","texto":"..."},
              {"tipo":"tabela","cabecalho":["..."],"linhas":[["..."]]}],
  "anexos": [{"nome":"...","url":"https://..."}],
  "imagens": ["data/img/xxxx.jpg"],
  "link": "https://fonte oficial",
  "analise": {"nivel":"Alto|Médio|Baixo","financeiro":"...","afetados":"...","riscos":"...","acoes":["..."]}
}
```

Nível: "Alto" = cita município atendido, mexe em dinheiro dos municípios ou tem prazo curto.
"Médio" = afeta a Bahia ou uma regra que os municípios seguem. "Baixo" = só para conhecimento.

## Registro do dia (`data/execucoes.json`, lista, o mais novo primeiro)

Insira no início:

```json
{"data":"AAAA-MM-DD","hora":"HH:MM","conferidas":8,
 "status":{"legis":"ok|sem novidade|falhou", "...":"..."},
 "analise":"5-8 frases: o destaque do dia, valores para os municípios atendidos, prazos e o que pode ficar de lado.",
 "acoes":[{"texto":"tarefa objetiva para Arthur","nivel":"Alto|Médio|Baixo"}],
 "avisos":["fontes que falharam ou observações"]}
```

As ações são a pauta de secretária do Arthur: comece pelo que envolve dinheiro e prazo dos municípios atendidos.
Mantenha só os últimos 60 registros.

## Final

1. Valide os JSON (`python -c "import json;json.load(open('data/fichas.json',encoding='utf-8'))"`).
2. `git add data && git commit -m "Coleta AAAA-MM-DD"` e `git push origin main`.
3. Responda com: quantas fichas novas por fonte, o destaque do dia e as fontes que falharam.
