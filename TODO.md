# TODO - API de Citações Estoicas

Objetivo do projeto: **produto público e peça de portfólio**. A prioridade é credibilidade (citações reais, com fonte verificável) e um deploy que funcione de ponta a ponta. Recursos novos vêm depois.

Revisado em 2026-12-10 a partir do estado real do código, do deploy e da auditoria de fontes ([docs/quote-audit.md](docs/quote-audit.md)).

## P0 - Dados (credibilidade)

Concluído em 2026-12-10 (v1.6.0): `src/data/quotes.py` foi refeito com 366 citações (uma por dia, incluindo 29/02), todas transcritas literalmente de traduções inglesas em domínio público e conferidas contra o texto da obra no trecho citado. Marco Aurélio 136, Sêneca 140, Epicteto 90.

- [ ] Revisão humana das traduções para o português (feitas a partir do inglês, não do grego/latim)
- [ ] Opcional: incluir o link da edição de origem (Standard Ebooks / Gutenberg) em cada citação

## P1 - Deploy e configuração

- [x] Definir uma única forma de publicação: o Render serve a API e a página
- [x] Remover o workflow do GitHub Pages (`deploy.yml`)
- [x] Desativar o GitHub Pages do repositório (o site em `seskelsen.github.io/esk_estoic_api` não funcionava sem a API)
- [x] Deploy único: Auto-Deploy do Render em "After CI Checks Pass" (painel e `render.yaml`); removido o workflow `deploy-render.yml`, que nunca funcionou (secrets inválidos, HTTP 401) e mascarava o erro como sucesso
- [x] API key antiga "esk-estoic-api" (classic, acesso total, nunca usada) revogada no Render; removido o environment `RENDER_API_KEY` do GitHub, que guardava a chave como variável em texto puro
- [x] Trocar domínios, e-mail e URLs fictícios pelos reais: contato do OpenAPI aponta para o repositório, README com a URL do Render, SECURITY.md usa o reporte privado do GitHub
- [x] Rate limit atrás do proxy do Render: a chave é o IP real do cliente, 3º a partir do fim do `X-Forwarded-For` (`TRUSTED_PROXY_HOPS`); antes o limite era burlado trocando o cabeçalho
- [x] Servir as fontes localmente (`static/fonts`, licença OFL): a CSP `style-src 'self'` bloqueava o Google Fonts e a página caía na fonte padrão
- [ ] Cold start do plano gratuito do Render: documentar no README ou manter a instância acordada

## P2 - API

- [ ] `GET /quote/{MM-DD}` e `/quote/{MM-DD}/en`, com validação de formato e 404 para data inexistente
- [ ] Busca por autor sem acento (`Seneca`, `Marco Aurelio` e `Epicteto` já funcionam; falta normalizar acentos em geral)
- [ ] Paginação em `/quotes` com `limit` e `offset` opcionais; sem parâmetros continua retornando tudo; total no header `X-Total-Count`
- [ ] `GET /quotes/search?q=` em português e inglês, sem diferenciar acentos, `q` com 2 a 100 caracteres
- [ ] Compressão com `GZipMiddleware`
- [ ] Headers `Cache-Control`: `/quote/today` até a meia-noite de Brasília, listas e datas com cache longo, aleatória com `no-store`
- [ ] Remover a lógica de fallback que nunca executa em `/quote/today` e `/quote/today/en`
- [ ] Corrigir avisos de depreciação restantes (`class Config` → `ConfigDict` nos modelos Pydantic)

## P3 - Portfólio e documentação

- [ ] README em inglês, com link para a demo, para a documentação (`/docs`) e exemplos de `curl`
- [ ] Badges de CI e cobertura no README
- [x] CHANGELOG: registrar a atualização de segurança de 2026-12-10 (dependências, headers, Docker) como 1.5.2
- [x] Versão e commit no `/health`
- [ ] Logs estruturados (método, rota, status, tempo)

## Descartado por enquanto

Sem uso ou sem demanda até haver usuários que justifiquem:

- Autenticação para endpoints administrativos (não existem endpoints administrativos)
- Endpoint de estatísticas de uso (exige banco de dados)
- Mais idiomas além de português e inglês
- Widgets para outros sites
- Slideshow, galeria de imagens, animações e opção de fonte/tamanho na interface

## Concluído

- Conjunto de citações refeito e auditado (366 entradas com obra, trecho e tradutor); campos `source` e `translator` nas respostas; teste de integridade dos dados; arquivos antigos (`authentic_quotes.py`, `quotes.js`, `quote_coverage.md`) removidos
- Interface web responsiva com tema escuro, favoritos, compartilhamento e alternância PT/EN
- Rate limiting, headers de segurança (CSP, HSTS, X-Frame-Options, nosniff, Referrer-Policy) e CORS
- Dependências atualizadas sem vulnerabilidades conhecidas (pip-audit, 2026-12-10)
- Docker com usuário sem root e `.dockerignore`
- CI com testes e deploy no Render
- Documentação Swagger/OpenAPI, guia de contribuição e instalação
- Testes de endpoints, middleware, rate limit e arquivos estáticos
