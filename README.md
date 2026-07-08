# OperaControl

Plataforma SaaS de controle operacional e relatórios para microempresas — estoque, movimentações, conferência por código de barras e relatórios financeiros em um único sistema.

Inclui módulo de despacho com conferência por scanner/câmera e confirmação de entrega premium via QR Code (assinatura digital + geolocalização e mapa Leaflet).

> **Fase 2 — Rotas:** O conceito central é **Movimentações**. A rota principal é `/movimentacoes`. A rota `/despachos` é mantida como redirect para compatibilidade com URLs antigas.

---

## 🚀 Funcionalidades Principais

1. **Movimentações Flexíveis**: Tipos de movimentação customizáveis (Despacho, Venda Balcão, Devolução, Entrada de Compra, etc.) com flags que controlam impacto em estoque e financeiro.
2. **Gestão de Estoque**: Controle de produtos, estoque mínimo, alertas de estoque crítico e histórico completo de movimentações.
3. **Conferência por Código de Barras**: Scanner via câmera do celular com bips sonoros e controle de scan duplicado.
4. **Confirmação de Entrega via QR Code**: Coleta de assinatura desenhada na tela e geolocalização exata no momento da entrega.
5. **Relatórios e Dashboards**: Dashboard operacional, financeiro com gráficos e relatório exportável em PDF.
6. **Multi-Empresa (SaaS)**: Cada empresa opera com dados isolados, gerenciáveis por um superadmin.
7. **Tema Escuro (Dark Mode)**: Chaveamento inteligente de cores com persistência em `localStorage`.

---

## 🛠️ Tecnologias

- **Backend:** Python 3 + Flask + Connection Pooling (psycopg2)
- **Frontend:** HTML5 (Canvas para assinaturas), CSS3 (Variáveis CSS), Vanilla JS
- **Bibliotecas Externas:**
  - LeafletJS (Mapas interativos - CDN)
  - html5-qrcode (Scanner de câmera - CDN)
  - reportlab (Geração de PDFs), openpyxl (Geração e leitura de planilhas Excel)
- **Banco de Dados:** PostgreSQL (exigido em desenvolvimento e produção)

---

## 📦 Instalação e Execução Local

### 1. Banco de Dados PostgreSQL (Docker)

Inicie uma instância local do PostgreSQL usando o docker-compose fornecido:

```bash
docker-compose up -d
```

*Isso iniciará o banco de dados rodando na porta local `5432`.*

### 2. Configurar o Ambiente (.env)

Crie ou edite o arquivo `.env` na raiz do projeto com as credenciais do banco:

```env
SECRET_KEY=sua_chave_secreta_aqui
DATABASE_URL=postgresql://postgres:postgrespassword@localhost:5432/despacho
```

### 3. Instalar Dependências e Iniciar

Instale os pacotes python e inicie o servidor:

```bash
pip install -r requirements.txt
python app.py
```

*Acesse: http://localhost:5000*
*(As migrações de novas tabelas e colunas de entrega rodam automaticamente no primeiro acesso).*

---

## Usuários Padrão (só para desenvolvimento)

| Nome         | Senha    |
| ------------ | -------- |
| Admin        | admin123 |
| João Silva  | joao123  |
| Maria Santos | maria123 |

> **Importante:** Troque as senhas pelo painel `/consultores` imediatamente após subir em produção.
