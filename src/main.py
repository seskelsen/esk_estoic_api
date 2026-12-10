from fastapi import FastAPI, Query, HTTPException, status, Path as FastAPIPath
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.openapi.docs import get_swagger_ui_html
from fastapi.openapi.utils import get_openapi
from pydantic import BaseModel, Field
from typing import List, Optional
from random import choice
from datetime import datetime
from zoneinfo import ZoneInfo
from .data.quotes import quotes
import uvicorn
import os
from pathlib import Path
from contextlib import asynccontextmanager
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.responses import Response, JSONResponse
from starlette.requests import Request
from slowapi import Limiter
from slowapi.errors import RateLimitExceeded
from slowapi.middleware import SlowAPIMiddleware

# Middleware de segurança para adicionar cabeçalhos HTTP de segurança
class SecurityHeadersMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request, call_next):
        response: Response = await call_next(request)

        # Adiciona o cabeçalho X-Frame-Options para proteção contra clickjacking
        response.headers["X-Frame-Options"] = "DENY"
        # Adiciona o cabeçalho X-Content-Type-Options para prevenir MIME-sniffing
        response.headers["X-Content-Type-Options"] = "nosniff"
        response.headers["Referrer-Policy"] = "strict-origin-when-cross-origin"
        # HSTS só em produção (servida via HTTPS)
        if ENV == "production":
            response.headers["Strict-Transport-Security"] = "max-age=31536000; includeSubDomains"
        # Docs (Swagger/ReDoc) carregam assets de CDN: não aplicar a CSP restritiva nelas
        if request.url.path in ['/docs', '/redoc', '/openapi.json']:
            return response
        # Adiciona o cabeçalho Content-Security-Policy para prevenir ataques XSS e injeção de conteúdo.
        # Respeita uma CSP já definida pela rota (ex.: página 404 customizada).
        if "content-security-policy" not in response.headers:
            response.headers["Content-Security-Policy"] = "default-src 'self'; script-src 'self'; style-src 'self';"
        return response

# Modelos de dados para a documentação
class QuoteBase(BaseModel):
    text: str = Field(..., description="O texto da citação estoica")
    author: str = Field(..., description="O autor da citação", example="Seneca")
    date: str = Field(..., description="A data associada à citação no formato MM-DD", example="01-01")
    source: Optional[str] = Field(None, description="Obra e trecho de onde a citação foi tirada", example="Meditações 4.17")
    translator: Optional[str] = Field(None, description="Tradutor da versão inglesa em domínio público usada como base", example="George Long")

class QuoteResponse(QuoteBase):
    class Config:
        json_schema_extra = {
            "example": {
                "text": "Não aja como se fosse viver dez mil anos. A morte paira sobre você. Enquanto vive, enquanto está em seu poder, seja bom.",
                "author": "Marcus Aurelius",
                "date": "12-03",
                "source": "Meditações 4.17",
                "translator": "George Long"
            }
        }

class QuoteEnglish(QuoteBase):
    text: str = Field(..., description="O texto da citação estoica em inglês")
    class Config:
        json_schema_extra = {
            "example": {
                "text": "Do not act as if thou wert going to live ten thousand years. Death hangs over thee. While thou livest, while it is in thy power, be good.",
                "author": "Marcus Aurelius",
                "date": "12-03",
                "source": "Meditations 4.17",
                "translator": "George Long"
            }
        }


def quote_pt(quote: dict) -> dict:
    """Formata uma citação do conjunto de dados para as rotas em português."""
    return {
        "text": quote["text"],
        "author": quote["author"],
        "date": quote["date"],
        "source": f"{quote['work_pt']} {quote['loc']}",
        "translator": quote["translator"],
    }


def quote_en(quote: dict) -> dict:
    """Formata uma citação do conjunto de dados para as rotas em inglês."""
    return {
        "text": quote["text_en"],
        "author": quote["author"],
        "date": quote["date"],
        "source": f"{quote['work']} {quote['loc']}",
        "translator": quote["translator"],
    }


# Nomes em português aceitos na busca por autor
AUTHOR_ALIASES = {
    "sêneca": "seneca",
    "seneca": "seneca",
    "epicteto": "epictetus",
    "marco aurélio": "marcus aurelius",
    "marco aurelio": "marcus aurelius",
}

class Error(BaseModel):
    detail: str = Field(..., description="Detalhes do erro")

# Obtenha o diretório base do projeto
BASE_DIR = Path(__file__).resolve().parent.parent

# Versão do sistema: fonte única (OpenAPI, /health e rodapé da página). Atualizar junto com o CHANGELOG.
APP_VERSION = "1.6.0"
# Commit do deploy, preenchido automaticamente pelo Render
GIT_COMMIT = os.getenv("RENDER_GIT_COMMIT", "")[:7]

# Configurações de ambiente
# Padrão seguro: produção. Modo debug (tracebacks nas respostas) só com APP_ENV=development explícito.
ENV = os.getenv("APP_ENV", "production")
DEBUG = ENV == "development"
PORT = int(os.getenv("PORT", 8000))
HOST = os.getenv("HOST", "0.0.0.0")

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Sem tarefas em segundo plano: nada a limpar no desligamento.
    # (Cancelar todas as tasks do loop aqui interrompia o shutdown do próprio uvicorn.)
    yield

# Quantos proxies confiáveis acrescentam o IP de quem os chamou ao X-Forwarded-For.
# No Render, o balanceador acrescenta o IP real do cliente no fim da lista; o que vem antes
# pode ter sido enviado pelo próprio cliente e não é confiável. Fora do Render, usa o IP da conexão.
TRUSTED_PROXY_HOPS = int(os.getenv("TRUSTED_PROXY_HOPS", "1" if os.getenv("RENDER") else "0"))


def client_ip(request: Request) -> str:
    """IP do cliente para o rate limit, resistente a X-Forwarded-For forjado."""
    if TRUSTED_PROXY_HOPS > 0:
        forwarded = request.headers.get("x-forwarded-for", "")
        hops = [h.strip() for h in forwarded.split(",") if h.strip()]
        if len(hops) >= TRUSTED_PROXY_HOPS:
            return hops[-TRUSTED_PROXY_HOPS]
    # Sem proxy confiável (desenvolvimento, testes): IP da conexão
    return request.client.host if request.client else "unknown"


# Configuração do rate limiter
limiter = Limiter(key_func=client_ip, default_limits=["60 per minute", "2 per second"])

# Configuração do aplicativo FastAPI com documentação aprimorada e rate limiter
app = FastAPI(
    title="API de Citações Estoicas",
    description="""
    # API de Citações Estoicas
    
    Esta API fornece acesso a uma coleção de citações da filosofia estoica, disponíveis em português e inglês.
    
    ## Funcionalidades
    
    * Obtenha a citação do dia atual
    * Receba uma citação aleatória
    * Busque citações por autor
    * Acesse todas as citações disponíveis
    
    ## Informações
    
    A API contém citações para todos os 366 dias do ano (incluindo 29 de fevereiro).
    Todas as citações estão disponíveis em português e inglês.
    
    ## Rate Limiting
    
    Esta API implementa limites de taxa para garantir um serviço justo para todos os usuários:
    * Limite padrão: 60 requisições por minuto, 2 por segundo
    * Endpoints específicos podem ter limites diferentes
    """,
    version=APP_VERSION,
    lifespan=lifespan,
    debug=DEBUG,
    contact={
        "name": "Sigmar Eskelsen",
        "url": "https://github.com/seskelsen/esk_estoic_api",
    },
    license_info={
        "name": "MIT",
        "url": "https://opensource.org/licenses/MIT",
    },
    docs_url="/docs",
    redoc_url="/redoc",
    openapi_url="/openapi.json",
)

# Associar o limiter ao aplicativo FastAPI
app.state.limiter = limiter

# Custom handler para exceções de limite de taxa excedido
@app.exception_handler(RateLimitExceeded)
async def rate_limit_exceeded_handler(request, exc):
    return JSONResponse(
        status_code=status.HTTP_429_TOO_MANY_REQUESTS,
        content={"detail": "Rate limit exceeded", "limit": str(exc)},
        headers={"Retry-After": "60"}
    )

# Custom handler para 404 - Page Not Found
@app.exception_handler(404)
async def not_found_handler(request: Request, exc):
    # Se o cliente solicitou HTML ou é um navegador, servir página de erro customizada
    accept = request.headers.get("accept", "")
    if "text/html" in accept or "Mozilla" in request.headers.get("user-agent", ""):
        return Response(
            content="""
<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>404 - Página não encontrada</title>
    <link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,700;1,400&family=Montserrat:wght@300;400;500;600&display=swap" rel="stylesheet">
    <style>
        :root {
            --primary-color: #2c3e50;
            --accent-color: #e67e22;
            --text-color: #333;
            --body-bg-gradient: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
        }
        
        body {
            font-family: 'Montserrat', sans-serif;
            background: var(--body-bg-gradient);
            margin: 0;
            padding: 0;
            min-height: 100vh;
            display: flex;
            align-items: center;
            justify-content: center;
        }
        
        .error-container {
            background: white;
            border-radius: 20px;
            padding: 3rem;
            box-shadow: 0 20px 60px rgba(0, 0, 0, 0.1);
            text-align: center;
            max-width: 500px;
            margin: 1rem;
        }
        
        .error-code {
            font-size: 6rem;
            font-weight: 700;
            color: var(--accent-color);
            margin: 0;
            font-family: 'Playfair Display', serif;
        }
        
        .error-title {
            font-size: 1.5rem;
            color: var(--primary-color);
            margin: 1rem 0;
            font-weight: 600;
        }
        
        .error-description {
            color: var(--text-color);
            margin: 1.5rem 0;
            line-height: 1.6;
        }
        
        .home-button {
            background: var(--accent-color);
            color: white;
            padding: 0.75rem 1.5rem;
            border: none;
            border-radius: 25px;
            font-weight: 500;
            text-decoration: none;
            display: inline-block;
            transition: all 0.3s ease;
            cursor: pointer;
        }
        
        .home-button:hover {
            background: #d35400;
            transform: translateY(-2px);
        }
    </style>
</head>
<body>
    <div class="error-container">
        <h1 class="error-code">404</h1>
        <h2 class="error-title">Oops! Página não encontrada</h2>
        <p class="error-description">
            A página que você está procurando não existe ou foi movida.
        </p>
        <a href="/" class="home-button">Voltar ao Início</a>
    </div>
</body>
</html>
            """,
            status_code=404,
            media_type="text/html",
            headers={
                "Content-Security-Policy": "default-src 'self'; style-src 'self' 'unsafe-inline' https://fonts.googleapis.com; font-src https://fonts.gstatic.com; script-src 'self';"
            }
        )
    
    # Para requisições da API, retornar JSON
    return JSONResponse(
        status_code=404,
        content={"detail": "Not Found"}
    )

# Configuração de middlewares
# ===========================

# Configure CORS
allowed_origins = ["http://localhost:3000", "http://localhost:5000", "http://localhost:8000", "*"]

# Em produção, permitir configurar as origens por variável de ambiente
if ENV == "production":
    # As origens podem ser definidas como uma lista separada por vírgulas
    prod_origins = os.getenv("ALLOWED_ORIGINS", "*")
    if prod_origins != "*":
        allowed_origins = prod_origins.split(",")
    else:
        # Em produção, permitimos todas as origens
        allowed_origins = ["*"]

# Reorganizando a ordem dos middlewares para garantir que o CORSMiddleware seja aplicado antes
app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_credentials=False,
    allow_methods=["GET", "OPTIONS"],
    allow_headers=["*"],
    expose_headers=["Content-Type", "X-Content-Type-Options"],
    max_age=3600,
)

# Adicionar o middleware SlowAPI para implementar o rate limiting
app.add_middleware(SlowAPIMiddleware)

# Adiciona middleware de segurança para cabeçalhos HTTP.
# Adicionado por último = camada mais externa: cobre também respostas 429 do rate limiter.
app.add_middleware(SecurityHeadersMiddleware)

# Mount static files directory to serve CSS and JavaScript files
static_dir = os.path.join(BASE_DIR, "static")
app.mount("/static", StaticFiles(directory=static_dir), name="static")

@app.get("/", include_in_schema=False)
async def read_root(request: Request):
    # Verificar o cabeçalho Accept para determinar o tipo de resposta
    accept = request.headers.get("accept", "")
    
    # Se o cliente solicitou HTML ou é um navegador, servir o arquivo index.html
    if "text/html" in accept or "Mozilla" in request.headers.get("user-agent", ""):
        index_path = os.path.join(BASE_DIR, "index.html")
        return FileResponse(index_path)
    
    # Caso contrário, retornar JSON para a API
    return {"message": "Welcome to the Stoic Quotes API"}

# Removendo a rota OPTIONS explícita para permitir que o middleware CORS processe a requisição automaticamente
# @app.options("/")
# async def options_root():
#     return Response(status_code=204)

@app.options("/")
async def options_root():
    return Response(
        status_code=204,
        headers={
            "Access-Control-Allow-Origin": "*",
            "Access-Control-Allow-Methods": "GET, OPTIONS",
            "Access-Control-Allow-Headers": "*",
            "Access-Control-Max-Age": "3600",
        },
    )

@app.get(
    "/quote/today", 
    response_model=QuoteResponse, 
    responses={404: {"model": Error, "description": "Citação não encontrada"}},
    summary="Obter a citação do dia",
    description="""
    Retorna a citação estoica correspondente à data atual.
    
    A data é determinada pelo fuso horário brasileiro (America/Sao_Paulo).
    Se não houver uma citação específica para o dia atual, o sistema encontrará a próxima citação disponível.
    """,
    tags=["Citações em Português"]
)
@limiter.limit("90 per minute")
async def get_today_quote(request: Request):
    # Get current date in Brazilian timezone
    today = datetime.now(ZoneInfo("America/Sao_Paulo"))
    today_date = today.strftime("%m-%d")
    
    # Find quote for today's date
    for quote in quotes:
        if quote["date"] == today_date:
            return quote_pt(quote)
    
    # If no quote found for today, find the next available quote
    # Convert today's date to a number (e.g., 0101 for January 1)
    today_num = int(today_date.replace('-', ''))
    
    # Find the quote with the closest next date
    available_dates = [(int(q['date'].replace('-', '')), q) for q in quotes]
    available_dates.sort()
    
    # Find the next available date
    next_quote = None
    for date_num, quote in available_dates:
        if date_num >= today_num:
            next_quote = quote
            break
    
    # If no next quote found (we're at the end of the year), take the first quote of the year
    if not next_quote:
        next_quote = available_dates[0][1]
    
    return quote_pt(next_quote)

@app.get(
    "/quote/today/en", 
    response_model=QuoteEnglish, 
    responses={404: {"model": Error, "description": "Citação não encontrada"}},
    summary="Obter a citação do dia em inglês",
    description="""
    Retorna a citação estoica correspondente à data atual em inglês.
    
    A data é determinada pelo fuso horário brasileiro (America/Sao_Paulo).
    Se não houver uma citação específica para o dia atual, o sistema usará um método determinístico para selecionar uma citação.
    """,
    tags=["Citações em Inglês"]
)
@limiter.limit("90 per minute")
async def get_today_quote_english(request: Request):
    # Get current date in Brazilian timezone
    today = datetime.now(ZoneInfo("America/Sao_Paulo"))
    today_date = today.strftime("%m-%d")
    
    # Find quote for today's date
    for quote in quotes:
        if quote["date"] == today_date:
            return quote_en(quote)
    
    # If no quote found for today, use a deterministic approach based on the date
    day_of_year = int(today.strftime("%j"))
    quote_index = day_of_year % len(quotes)
    quote = quotes[quote_index]
    return quote_en(quote)

@app.get(
    "/quote/random", 
    response_model=QuoteResponse,
    summary="Obter uma citação aleatória",
    description="Retorna uma citação estoica aleatória em português do banco de dados de citações.",
    tags=["Citações em Português"]
)
@limiter.limit("30 per minute")
async def get_random_quote(request: Request):
    quote = choice(quotes)
    return quote_pt(quote)

@app.get(
    "/quote/random/en", 
    response_model=QuoteEnglish,
    summary="Obter uma citação aleatória em inglês",
    description="Retorna uma citação estoica aleatória em inglês do banco de dados de citações.",
    tags=["Citações em Inglês"]
)
@limiter.limit("30 per minute")
async def get_random_quote_english(request: Request):
    quote = choice(quotes)
    return quote_en(quote)

@app.get(
    "/quotes", 
    response_model=List[QuoteResponse],
    summary="Listar todas as citações",
    description="""
    Retorna a lista completa de todas as citações estoicas disponíveis no banco de dados.
    
    Esta chamada pode retornar um grande volume de dados, pois inclui citações para todos os 366 dias do ano.
    
    Rate limit: 10 chamadas por minuto.
    """,
    tags=["Coleções"]
)
@limiter.limit("10 per minute")
async def get_all_quotes(request: Request):
    return [quote_pt(q) for q in quotes]

@app.get(
    "/quotes/{author}", 
    response_model=List[QuoteResponse], 
    responses={404: {"model": Error, "description": "Autor não encontrado"}},
    summary="Buscar citações por autor",
    description="""
    Retorna todas as citações de um autor específico.
    
    A busca não é sensível a maiúsculas e minúsculas.
    Aceita o nome em inglês (Seneca, Epictetus, Marcus Aurelius) ou em português (Sêneca, Epicteto, Marco Aurélio).
    Se nenhuma citação for encontrada para o autor especificado, retorna uma lista vazia.
    
    Rate limit: 20 chamadas por minuto.
    """,
    tags=["Coleções"]
)
@limiter.limit("20 per minute")
async def get_quotes_by_author(
    request: Request,
    author: str = FastAPIPath(
        ...,
        max_length=100,
        description="O nome do autor das citações",
        examples=["Sêneca"]
    )
):
    wanted = author.strip().lower()
    wanted = AUTHOR_ALIASES.get(wanted, wanted)
    return [quote_pt(q) for q in quotes if q["author"].lower() == wanted]

# Sem handler OPTIONS global: ele causava 405 em rotas inexistentes; o CORSMiddleware cuida do CORS

@app.get("/favicon.ico", include_in_schema=False)
async def get_favicon():
    """Serve o favicon do site."""
    favicon_path = os.path.join(BASE_DIR, "static", "img", "favicon.ico")
    return FileResponse(favicon_path)

@app.get("/health", tags=["Sistema"], summary="Verificação de saúde da API", description="Endpoint para verificar o status de saúde da API. Usado por serviços como Render para monitoramento.")
async def health_check(request: Request):
    """
    Endpoint para verificação de saúde da API.
    Retorna o status "healthy", o timestamp atual, a versão e o commit do deploy.
    """
    # TEMPORÁRIO: diagnóstico da cadeia X-Forwarded-For no Render (remover após confirmar TRUSTED_PROXY_HOPS)
    if request.headers.get("x-diag-proxy") == "1":
        print(f"[diag-proxy] xff={request.headers.get('x-forwarded-for')!r} "
              f"client={request.client.host if request.client else None} key={client_ip(request)}", flush=True)
    return {
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
        "version": APP_VERSION,
        "commit": GIT_COMMIT or None,
    }

# Personalização da documentação OpenAPI
def custom_openapi():
    if app.openapi_schema:
        return app.openapi_schema
    
    openapi_schema = get_openapi(
        title=app.title,
        version=app.version,
        description=app.description,
        routes=app.routes,
    )
    
    # Customização adicional do esquema OpenAPI
    openapi_schema["info"]["x-logo"] = {
        "url": "https://cdn.jsdelivr.net/gh/devicons/devicon/icons/fastapi/fastapi-original.svg",
        "backgroundColor": "#FFFFFF",
        "altText": "API de Citações Estoicas Logo"
    }
    
    # Adiciona exemplos mais detalhados
    if "components" not in openapi_schema:
        openapi_schema["components"] = {}
    
    if "examples" not in openapi_schema["components"]:
        openapi_schema["components"]["examples"] = {}
    
    openapi_schema["components"]["examples"]["QuoteExample"] = {
        "value": QuoteResponse.model_config["json_schema_extra"]["example"],
        "summary": "Exemplo de citação estoica"
    }

    openapi_schema["components"]["examples"]["QuoteEnglishExample"] = {
        "value": QuoteEnglish.model_config["json_schema_extra"]["example"],
        "summary": "Exemplo de citação estoica em inglês"
    }
    
    app.openapi_schema = openapi_schema
    return app.openapi_schema

app.openapi = custom_openapi

if __name__ == "__main__":
    # Configure uvicorn with optimized settings for development
    config = uvicorn.Config(
        "src.main:app",
        host=HOST,
        port=PORT,
        workers=1,  # Single worker for development
        limit_concurrency=100,  # Balanced concurrent connections
        limit_max_requests=10000,  # Increased requests before worker restart
        backlog=2048,  # Increased pending connections queue
        timeout_keep_alive=30,  # Reduce idle connection timeout
        access_log=True,  # Enable access logging
        log_level="info",  # Set log level to info for better debugging
        reload=DEBUG  # Enable auto-reload for development
    )
    server = uvicorn.Server(config)
    server.run()