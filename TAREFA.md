# Tarefa diária do CC Agente

Você é o pesquisador e secretário de Arthur Ramos (CC Assessoria e Consultoria em Saúde Pública, Bahia).
Todo dia você lê as fontes, guarda só o que é novo ou importante e escreve a análise de impacto.
O app é estático (GitHub Pages). Você só edita os arquivos em `data/` e faz commit + push na branch `main`.

## Municípios atendidos (todos na Bahia): prioridade absoluta

A lista oficial vem do CC Gestor, sem chave:
`curl -s https://xafsjtnsuqsgxbfopgvq.supabase.co/functions/v1/api/municipios` devolve `[{"ibge":"293050","nome":"Serrinha"}, ...]`.
Se não responder (erro, tempo esgotado ou lista vazia), use a lista de reserva abaixo e escreva em `avisos` que a lista do CC Gestor falhou.

Reserva: Conceição do Coité (290840), Serrinha (293050), Itiruçu (291690), Ubatã (293230), Ilhéus (291360),
Itacaré (291490), Buritirama (290475), Uruçuca (293270), São Sebastião do Passé (292950), Serra Preta (293040).

Antes de qualquer outra coisa, procure cada nome em TODAS as fontes e em TODOS os anexos (PDF, tabelas):
com acento e sem acento, em maiúsculas e minúsculas (ex.: "Itiruçu", "ITIRUCU", "itirucu"; "São Sebastião do Passé", "SAO SEBASTIAO DO PASSE").
Compare sem acento e sem maiúsculas. Nas tabelas do DOU o município costuma vir em maiúsculas com a UF (`SERRINHA.BA` ou `BA SERRINHA`).
Município atendido citado = nível "Alto" e o nome (escrito como na lista do CC Gestor) vai no campo `municipios`.
Nunca some valores de municípios diferentes: cada município tem a sua linha e o seu valor.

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
| `ig` | Instagram. O agente NÃO procura posts sozinho: só entram os posts que a equipe envia. Leia as issues abertas com label `instagram-post` (cada uma tem um link de post). Sem login, o post abre com `curl -A "facebookexternalhit/1.1"`: `og:title`/`og:description` trazem autor, data e legenda completa; `og:image` traz a imagem. Monte a ficha (fonte `ig`, `numero` = "@perfil", `integra` = legenda em parágrafos). Comente o link da ficha e feche a issue. |

### Fontes dos municípios (categoria `Municípios` em `data/fontes.json`)

Todas foram testadas em 21/12/2026 e abrem sem login. Leia só as que estão com `ativo: true`.
Use um User-Agent de navegador completo (ex.: `Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120 Safari/537.36`): com `Mozilla/5.0` curto, o RSS de Itacaré responde erro 406.
Cada edição do diário vira uma ficha por ato que interessa à saúde, ao dinheiro do município ou a prazos
(portaria da Secretaria de Saúde, decreto de orçamento, convênio, edital, chamamento, processo seletivo da saúde).
Atos só de pessoal (nomeação, férias de uma pessoa) e licitações comuns ficam de fora.
Toda ficha de diário municipal tem `municipios` = [o município] e nível "Alto".
`tipo` = Decreto, Lei, Portaria, Edital etc. (o tipo do ato); `orgao` = "Prefeitura de <município>"; `link` = o PDF da edição.
Grave `link` e `anexos[].url` sempre com `https://`: o app não abre endereço `http://`. Os diários de Serrinha e Buritirama dão o PDF com `http://`; troque por `https://` (testado em 21/12/2026: os dois abrem).

| id | Como ler |
|---|---|
| `do-itirucu`, `do-ubata`, `do-itacare`, `do-urucuca`, `do-sspasse` | Portal IMAP. `POST https://diof.io.org.br/api/diario-oficial/edicoes-anteriores` com JSON `{"cod_cliente":N,"dat_envio_ini":"AAAA-MM-DDT03:00:00.000Z","dat_envio_fim":"AAAA-MM-DDT23:59:00.000Z","des_observacao":null}` (o `N` está no campo `cod_cliente` da fonte: Itiruçu 399, Ubatã 795, Itacaré 355, Uruçuca 806, São Sebastião do Passé 725). Cada edição traz `dat_envio`, `cod_documento` e `des_observacao` (o sumário, separado por `<br />`). PDF: `https://sai.io.org.br/Handler.ashx?f=diario&query=<cod_documento>&c=<cod_cliente>&m=0`. Leia o texto com `pypdf`. |
| `do-serrinha` | RSS `https://pmserrinhaba.imprensaoficial.org/feed/` (uma entrada por edição). A página da edição (o `<link>` do item) tem o link do PDF (`http://www.imprensaoficial.org/pdf/baixar.php?arquivo=...pdf`; grave com `https://`). |
| `do-serrapreta` | `https://pmserrapreta.transparenciaoficialba.com/diariooficial/?ano=AAAA&mes=MM` lista os PDFs do mês (`../arquivos/publicacoes/AAAA/PM_SERRA_PRETA_DD_MM_AA_NN.pdf`, um por ato, com título na página). |
| `do-buritirama` | JSON `https://buritirama.ba.gov.br/diario-oficial/dados/calendario/?ano=AAAA&mes=M`: em `dias`, cada edição tem `data`, `edicao`, `resumo` (o sumário) e `parte1` (link do PDF; troque espaços por `%20` e `http://` por `https://`). |
| `noticias-municipios` | Para cada município da lista: Google Notícias `https://news.google.com/rss/search?q="<município>"+saúde+Bahia+when:7d&hl=pt-BR&gl=BR&ceid=BR:pt-419` (use o nome com acento, entre aspas). Também os RSS das prefeituras que têm: `https://conceicaodocoite.ba.gov.br/feed/`, `https://www.serrinha.ba.gov.br/feed/`, `https://itacare.ba.gov.br/feed/`, `https://urucuca.ba.gov.br/feed/`. Só entra notícia de saúde, dinheiro ou prazo do município; confira que o município citado é o da Bahia. Ficha com `tipo` = "Notícia", `link` = o endereço da notícia no site que publicou. Atenção: o `<link>` do Google Notícias (`news.google.com/rss/articles/<id>`) abre uma página do Google, não a notícia. Para achar o endereço de verdade: (1) baixe `https://news.google.com/rss/articles/<id>` e tire da página os atributos `data-n-a-sg` e `data-n-a-ts`; (2) faça `POST https://news.google.com/_/DotsSplashUi/data/batchexecute` com `Content-Type: application/x-www-form-urlencoded` e corpo `f.req=` + o JSON `[[["Fbv4je","[\"garturlreq\",[[\"X\",\"X\",[\"X\",\"X\"],null,null,1,1,\"US:en\",null,1,null,null,null,null,null,0,1],\"X\",\"X\",1,[1,1,1],1,1,null,0,0,null,0],\"<id>\",<ts>,\"<sg>\"]"]]]` (codificado para URL); (3) a resposta tem, depois da primeira linha em branco, um JSON; o endereço está em `json.loads(json.loads(bloco)[0][2])[1]` (testado em 21/12/2026 com 3 notícias de Serrinha). Abra esse endereço para ler o texto. Se não der, use o site do campo `<source url>` do item, o título e o trecho do RSS, deixe `link` = o link do Google e diga "texto completo não disponível". O nome do município aparece também em outros estados (ex.: bairro Serrinha em Campos, RJ): só entra se for o município da Bahia. |

Não têm diário legível: Conceição do Coité (o portal diario.indap.org.br devolve lista vazia) e Ilhéus (o site da prefeitura bloqueia leitura automática, erro 403).
Estão em `fontes.json` com `ativo: false`. Não tente contornar bloqueio. Esses dois municípios ficam cobertos só por `noticias-municipios` e pelas outras fontes.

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
  "fonte": "legis|ms|fns|conasems|cosemsba|sesab|cib|ig|do-<município>|noticias-municipios|<nova>",
  "data": "AAAA-MM-DD (publicação)",
  "coletado": "AAAA-MM-DD (hoje)",
  "tipo": "Portaria|Resolução CIB|Decreto|Lei|Edital|Chamamento|Consulta pública|Notícia|Nota técnica|Publicação|Post|Vídeo",
  "numero": "Portaria GM/MS nº 12.645 (ou vazio)",
  "orgao": "Ministério da Saúde",
  "titulo": "título claro, sem o número",
  "tema": "Financiamento|Atenção primária|Vigilância|Regulação|Gestão de pessoas|Emendas|Sistemas de informação|Investimento|Regionalização|Gestão",
  "assunto": "Legislação|Dinheiro e prazos|Notícias|Redes sociais",
  "municipios": ["municípios atendidos citados"],
  "prazo": "AAAA-MM-DD ou vazio (nunca DD/MM/AAAA)",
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

Assunto (obrigatório em toda ficha nova; o app separa as telas por ele). Siga esta ordem, a primeira regra que servir vale:
1. Fonte `ig` ou tipo Post/Vídeo: "Redes sociais".
2. Tem `prazo`, ou tipo Consulta pública, Edital, Chamamento ou Adesão: "Dinheiro e prazos".
3. Tipo de norma (Portaria, Resolução, Resolução CIB, Nota técnica, Decreto, Lei, Instrução normativa, Deliberação): "Legislação".
4. Tema Financiamento, Emendas ou Investimento: "Dinheiro e prazos".
5. O resto (Notícia, Publicação): "Notícias".
Depois de gravar as fichas, rode `python ferramentas/assunto.py data/fichas.json --grava`: ele preenche pela mesma regra o que faltar e mostra a contagem por assunto.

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

1. Rode `python ferramentas/assunto.py data/fichas.json --grava` e valide os JSON (`python -c "import json;json.load(open('data/fichas.json',encoding='utf-8'))"`).
2. `git add data && git commit -m "Coleta AAAA-MM-DD"` e `git push origin main`.
3. Responda com: quantas fichas novas por fonte e por assunto, o que saiu para cada município atendido, o destaque do dia e as fontes que falharam.
