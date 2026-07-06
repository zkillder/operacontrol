# 🧩 DespachoControl → Plataforma Modular de Controle Operacional

> **Status:** 📋 ESTRATÉGIA DE PRODUTO — NENHUM CÓDIGO ALTERADO  
> **Data:** 2026-07-06  
> **Framework de Decisão:** VHX (Valor × Horizonte × Execução)

---

## 1. Como Unir os Dois Cenários

### O Dilema

| Cenário | Contexto | Necessidade | Risco se for o único foco |
|---------|---------|-------------|--------------------------|
| **1 — Uso interno** | Empresa do fundador, controle de despacho de peças | Sistema funcional, rápido, específico | Fica preso a um nicho, sem escala |
| **2 — SaaS comercial** | Vender para microempresas | Produto genérico o suficiente para vários segmentos | Perde a identidade e a profundidade que já tem |

### A Solução: Núcleo Genérico + Módulos Especializados

A ideia central é **não escolher entre os dois cenários**, mas construí-los como camadas:

```
┌─────────────────────────────────────────────────────────┐
│              CAMADA 3: MÓDULOS ESPECIALIZADOS           │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌────────┐  │
│  │ Despacho │  │  Vendas  │  │ Oficina  │  │ Futuro │  │
│  │ & Logís. │  │  Balcão  │  │ & Serv.  │  │  ...   │  │
│  └──────────┘  └──────────┘  └──────────┘  └────────┘  │
├─────────────────────────────────────────────────────────┤
│              CAMADA 2: NÚCLEO OPERACIONAL               │
│  Movimentações · Estoque · Produtos · Financeiro        │
│  Relatórios · Conferência · Notificações                │
├─────────────────────────────────────────────────────────┤
│              CAMADA 1: INFRAESTRUTURA SaaS              │
│  Multi-tenant · Auth · Permissões · Empresas · Planos   │
└─────────────────────────────────────────────────────────┘
```

**O que muda para o Cenário 1:** Nada. A empresa do fundador usa o módulo "Despacho & Logística" naturalmente — é o módulo que já existe e funciona.

**O que muda para o Cenário 2:** Novos clientes podem ativar apenas os módulos que precisam. Uma padaria não precisa de despacho — usa "Vendas Balcão" + "Estoque". Uma oficina mecânica usa "Oficina & Serviços" + "Estoque".

---

## 2. Nova Proposta de Valor do Produto

### De:
> *"Sistema de controle de despacho e conferência por código de barras"*

### Para:
> **"Plataforma de controle operacional para microempresas — estoque, movimentações, conferência e relatórios financeiros em um único sistema"**

### Proposta de valor resumida (elevator pitch):

> **OperaControl** (nome sugerido, ou manter DespachoControl com subtítulo) é a plataforma que microempresas usam para controlar suas operações do dia a dia: o que entra, o que sai, quanto tem e quanto faturou. Simples como uma planilha, poderoso como um ERP.

### Diferenciais competitivos (VHX — Valor):

| Diferencial | Por que é valioso | O que já existe no código |
|-------------|-------------------|--------------------------|
| **Movimentações flexíveis** | Cada empresa define seus tipos (despacho, venda, cortesia, etc.) | ✅ Tabela `tipos_movimentacao` com flags customizáveis |
| **Conferência por código de barras** | Scanner de câmera no celular — sem hardware extra | ✅ `conferencia_v2.html` + `scan_v2()` |
| **Confirmação de entrega com QR Code** | Assinatura digital + geolocalização | ✅ Fluxo completo `/confirmar/<token>` |
| **Multi-empresa nativo** | Cada empresa tem seus dados isolados | ✅ `empresa_id` em todas as tabelas + superadmin |
| **Zero instalação para o cliente** | SaaS web, acesso pelo celular | ✅ Responsivo, PWA-ready |
| **Relatórios financeiros** | Dashboard operacional + financeiro com gráficos | ✅ `dashboard.html`, `financeiro.html`, `relatorio.html` |

---

## 3. Posicionamento do SaaS

### Mercado-alvo

```
┌───────────────────────────────────────────────────┐
│  MICRO E PEQUENAS EMPRESAS (1-20 funcionários)    │
│                                                   │
│  ● Distribuidoras de peças (atual)                │
│  ● Autopeças e oficinas mecânicas                 │
│  ● Lojas de materiais de construção               │
│  ● Padarias e minimercados                        │
│  ● Depósitos e armazéns                           │
│  ● Comércios em geral com estoque físico          │
└───────────────────────────────────────────────────┘
```

### Posicionamento vs. concorrentes

| Concorrente | Ponto fraco | Nosso diferencial |
|-------------|------------|-------------------|
| **Planilhas Excel** | Sem conferência, sem multi-usuário, sem relatórios | Tudo que a planilha faz + conferência + relatórios |
| **ERPs pesados** (Bling, Tiny, Omie) | Complexos, caros, muita funcionalidade que a micro não usa | Simples, barato, foco no operacional do dia a dia |
| **Sistemas de PDV** | Foco em venda, não em operação logística | Cobre venda E operação (despacho, conferência, estoque) |
| **Controles manuais** (caderno, WhatsApp) | Zero rastreabilidade, sem dados históricos | Historial completo, código de barras, QR Code |

### Modelo de planos (campo `plano` já existe na tabela `empresas`)

| Plano | Módulos incluídos | Limite |
|-------|-------------------|--------|
| `gratuito` | Núcleo (estoque + movimentações básicas) | 1 usuário, 50 produtos |
| `basico` | Núcleo + 1 módulo | 3 usuários, 500 produtos |
| `pro` | Núcleo + todos os módulos | 10 usuários, ilimitado |
| `enterprise` | Pro + superadmin + multi-empresa | Ilimitado |

> [!NOTE]
> O campo `plano` já existe em `empresas` mas não é enforced em nenhuma rota. A modularização futura pode usar esse campo como gate.

---

## 4. Partes Atuais que Servem como Núcleo Comum

Estas funcionalidades **já são genéricas** e serviriam a qualquer tipo de microempresa, independente do segmento:

### ✅ Núcleo Operacional (já pronto, já genérico)

| Funcionalidade | Rotas | Templates | Tabelas |
|----------------|-------|-----------|---------|
| **Autenticação e sessão** | `/login`, `/logout`, `/minha_senha` | `login.html`, `minha_senha.html` | `consultores`, `empresas` |
| **Dashboard home** | `/` (index) | `index.html` | Agregações sobre `movimentacoes` |
| **Gestão de produtos** | `/produtos`, `/cadastrar_produto`, `/produtos/editar/<id>`, `/excluir_produto/<id>` | `produtos.html`, `cadastrar_produto.html` | `produtos` |
| **Busca de produto por código** | `/api/produto/busca` | — (API JSON) | `produtos` |
| **Estoque e histórico** | Embutido nas movimentações | — | `historico_estoque`, `vw_estoque_critico` |
| **Tipos de movimentação customizáveis** | `/tipos/novo`, `/tipos/editar/<id>` | Aba em `configuracoes.html` | `tipos_movimentacao` |
| **Relatórios** | `/relatorio`, `/relatorio/pdf` | `relatorio.html` | Agregações |
| **Dashboard operacional** | `/dashboard` | `dashboard.html` | Agregações |
| **Financeiro** | `/financeiro`, `/api/financeiro` | `financeiro.html` | Agregações |
| **Notificações** | `/notificacoes` | `notificacoes.html` | `notificacoes` |
| **Configurações** | `/configuracoes` | `configuracoes.html` | Multi-tabela |
| **Gestão de consultores** | `/consultores/*` | `consultores.html` | `consultores` |
| **Importação Excel** | `/importar`, `/modelo_excel` | `importar.html` | Multi-tabela |
| **Multi-empresa (superadmin)** | `/superadmin/empresas/*` | `empresas.html` | `empresas` |

### ✅ Modelo de dados genérico (já pronto)

| Tabela | Genérica? | Observação |
|--------|-----------|------------|
| `empresas` | ✅ Totalmente | Multi-tenant nativo |
| `consultores` | ✅ Totalmente | Poderia se chamar "usuários" mas a lógica é a mesma |
| `tipos_movimentacao` | ✅ Totalmente | O conceito de "tipos customizáveis com flags" é a espinha dorsal modular |
| `produtos` | ✅ Totalmente | Qualquer comércio tem produtos |
| `movimentacoes` | ✅ Quase | O schema é genérico; só a rota se chama `/despachos` |
| `itens_movimentacao` | ✅ Totalmente | Itens são itens em qualquer contexto |
| `historico_estoque` | ✅ Totalmente | Rastreamento universal |
| `notificacoes` | ✅ Totalmente | Sistema genérico de alertas |
| `log_conferencia` | 🟡 Parcial | Conferência é um feature — pode ser módulo |

---

## 5. Partes que Devem Virar Módulo de Despacho

Estas funcionalidades são **específicas de logística/despacho** e não fazem sentido para uma padaria ou oficina:

| Funcionalidade | Rota atual | Por que é específica |
|----------------|-----------|---------------------|
| **Conferência por scanner** | `/conferencia/<id>`, `/api/scan_v2`, `/finalizar_conferencia/<id>`, `/api/desfazer_item/<id>` | Conferência peça-a-peça é workflow de despacho/logística |
| **QR Code de entrega** | `/qrcode/<id>`, `/qrcode/download/<id>` | Confirmação de recebimento é logística |
| **Confirmação pública** | `/confirmar/<token>` | Assinatura + geolocalização = entrega |
| **Campo "destino"** na movimentação | Campo no cadastro | "Destino" implica transporte/envio |
| **Tipos pré-seed: Despacho, Transferência Matrix** | Dados iniciais | Específicos do segmento de peças |
| **Tipo: Requisição Oficina** | Dados iniciais | Específico de oficina mecânica |

### Composição do módulo "Despacho & Logística"

```
📦 Módulo: Despacho & Logística
├── Conferência de itens por código de barras (scanner/câmera)
├── QR Code de entrega (geração + envio)
├── Confirmação pública de recebimento (assinatura + GPS)
├── Visualização de mapa + comprovante de entrega
├── Tipo "Despacho" (pré-cadastrado)
├── Tipo "Transferência Matrix" (pré-cadastrado)
├── Campo "destino" na movimentação
└── Status: Aberto → Em Conferência → Conferido → Finalizado
```

> [!IMPORTANT]
> O fluxo de status (Aberto → Finalizado) **pertence ao núcleo**, não ao módulo. O módulo de despacho **adiciona** os estados intermediários "Em Conferência" e "Conferido" a esse fluxo.

---

## 6. Novos Módulos que Podem Existir Futuramente

### Análise VHX para priorização de módulos

| Módulo | V (Valor) | H (Horizonte) | X (Execução) | Prioridade |
|--------|-----------|---------------|---------------|------------|
| **Vendas Balcão** | 🔴 Alto — todo comércio vende | 🟢 Longo — mercado estável | 🟢 Fácil — tipo já existe | 🥇 **MVP** |
| **Oficina & Serviços** | 🟡 Médio — nicho de oficinas | 🟢 Longo — segmento sólido | 🟡 Médio — precisa OS | 🥈 V2 |
| **Compras & Fornecedores** | 🟡 Médio — complementar | 🟢 Longo | 🟡 Médio — tabela nova | 🥉 V2 |
| **Clientes (CRM leve)** | 🟡 Médio — base de clientes | 🟢 Longo | 🟢 Fácil — tabela simples | V2 |
| **Orçamentos** | 🟡 Médio — pré-venda | 🟢 Longo | 🟡 Médio — novo fluxo | V3 |
| **Fiscal / NFC-e** | 🔴 Alto — obrigatório legal | 🟡 Médio — legislação muda | 🔴 Difícil — API SEFAZ | V4+ |
| **Marketplace / Catálogo** | 🟡 Médio — vitrine online | 🟡 Médio | 🔴 Difícil — frontend novo | V4+ |

### Detalhamento dos módulos futuros prioritários

#### 🥇 Módulo: Vendas Balcão (MVP)
```
💰 Módulo: Vendas Balcão
├── Tipo "Venda Balcão" (já existe)
├── Tela de venda rápida (busca produto → adiciona → finaliza)
├── Resumo do caixa do dia
├── Relatório de vendas por período
└── Desconto por item ou total (já existe no schema)
```

**Custo de execução:** Baixo. O tipo "Venda Balcão" já existe. A tela de cadastro de movimentação já funciona. Bastaria criar uma tela otimizada para PDV rápido.

#### 🥈 Módulo: Oficina & Serviços
```
🔧 Módulo: Oficina & Serviços
├── Ordem de Serviço (OS) — nova entidade ou tipo de movimentação
├── Vinculação: veículo/equipamento → OS
├── Requisição de peças para a OS (tipo já existe: REQ_OFICINA)
├── Status da OS: Aberto → Em Andamento → Aguardando Peça → Concluído
└── Relatório de serviços por período/mecânico
```

#### 🥉 Módulo: Compras & Fornecedores
```
📥 Módulo: Compras & Fornecedores
├── Cadastro de fornecedores
├── Pedido de compra
├── Entrada de mercadoria (tipo já existe: ENTRADA_COMPRA)
├── Vinculação: fornecedor → entrada
└── Relatório de compras por fornecedor/período
```

---

## 7. Estrutura Recomendada do Produto: Núcleo + Módulos

### Arquitetura lógica do sistema modularizado

```
┌──────────────────────────────────────────────────────────────────┐
│                      APLICAÇÃO (app.py)                          │
│                                                                  │
│  ┌──────────────────── NÚCLEO ─────────────────────────┐         │
│  │                                                     │         │
│  │  Auth & Sessão          Empresas (multi-tenant)     │         │
│  │  Permissões (7 flags)   Consultores (usuários)      │         │
│  │  Produtos & Estoque     Movimentações (genérico)    │         │
│  │  Tipos de Movimentação  Itens de Movimentação       │         │
│  │  Histórico de Estoque   Notificações                │         │
│  │  Dashboard Home         Financeiro & Relatórios     │         │
│  │  Importação Excel       Configurações               │         │
│  │  Superadmin             Estoque Crítico (view)      │         │
│  │                                                     │         │
│  └─────────────────────────────────────────────────────┘         │
│                            │                                     │
│  ┌─────────────────── MÓDULOS ─────────────────────────┐         │
│  │                                                     │         │
│  │  ┌─────────────┐  ┌─────────────┐  ┌────────────┐  │         │
│  │  │  Despacho   │  │   Vendas    │  │  Oficina   │  │         │
│  │  │  & Logíst.  │  │   Balcão    │  │  & Serv.   │  │         │
│  │  │             │  │             │  │            │  │         │
│  │  │ Conferência │  │ PDV rápido  │  │ Ordem Serv │  │         │
│  │  │ QR Code     │  │ Caixa dia   │  │ Veículos   │  │         │
│  │  │ Entrega     │  │ Vendas ráp. │  │ Mecânicos  │  │         │
│  │  └─────────────┘  └─────────────┘  └────────────┘  │         │
│  │                                                     │         │
│  └─────────────────────────────────────────────────────┘         │
│                                                                  │
│  ┌──────────────── INFRAESTRUTURA ─────────────────────┐         │
│  │  PostgreSQL · Connection Pool · Helpers q()/qret()  │         │
│  │  Flask · Sessão · Templates Jinja2 · CSS/JS         │         │
│  └─────────────────────────────────────────────────────┘         │
└──────────────────────────────────────────────────────────────────┘
```

### Como os módulos se conectam ao núcleo

Os módulos **não são sistemas separados**. Eles são **extensões** que:

1. **Adicionam tipos de movimentação pré-definidos** (ex: "Despacho", "Venda Balcão")
2. **Adicionam telas especializadas** (ex: conferência, PDV rápido)
3. **Adicionam campos ou status extras** (ex: "destino", "Em Conferência")
4. **Adicionam seções no dashboard/relatórios** (ex: resumo de entregas)

O sistema de `tipos_movimentacao` já é o **motor de modularidade**. Cada tipo com suas flags (`afeta_estoque`, `afeta_financeiro`, `eh_saida`) já permite que o mesmo banco de dados sirva para despacho, venda, devolução, ajuste, etc.

### Implementação técnica sugerida (sem alterar código ainda)

```python
# Futuro: config de módulos no banco ou settings
MODULOS = {
    "despacho": {
        "nome": "Despacho & Logística",
        "rotas": ["/conferencia/*", "/qrcode/*", "/confirmar/*"],
        "tipos_padrao": ["DESPACHO", "TRANSF_MATRIX"],
        "planos": ["basico", "pro", "enterprise"],
    },
    "vendas": {
        "nome": "Vendas Balcão",
        "rotas": ["/vendas/*"],
        "tipos_padrao": ["VENDA_BALCAO"],
        "planos": ["basico", "pro", "enterprise"],
    },
    # ...
}
```

---

## 8. MVP Mais Inteligente para Lançar

### Análise VHX do MVP

| Dimensão | Decisão |
|----------|---------|
| **V (Valor)** | O máximo valor com o mínimo de mudança: reposicionar o que já existe como plataforma genérica |
| **H (Horizonte)** | Decisões reversíveis — não mudar o banco, apenas nomenclatura e organização |
| **X (Execução)** | Semanas, não meses. Renomear + reorganizar + landing page |

### O que é o MVP Modular

> **O MVP NÃO é construir módulos novos.**  
> **O MVP é reposicionar o que já existe como plataforma modular.**

### Checklist do MVP

| # | Ação | Tipo | Esforço |
|---|------|------|---------|
| 1 | Renomear "DespachoControl" → nome genérico (ou manter com subtítulo) | Branding | 🟢 1 dia |
| 2 | Renomear rota `/despachos` → `/movimentacoes` | Código (URL) | 🟢 1 dia |
| 3 | Renomear template `listar.html` → `movimentacoes.html` (ou alias) | Template | 🟢 1 dia |
| 4 | Sidebar: "Movimentações" já está correto, verificar outros labels | Template | 🟢 1 dia |
| 5 | Adicionar tabela `modulos_empresa` (empresa_id, modulo, ativo) | Schema | 🟡 2 dias |
| 6 | Esconder/mostrar rotas de conferência/QR baseado no módulo ativo | Código | 🟡 2 dias |
| 7 | No seed de nova empresa, perguntar quais módulos ativar | Código | 🟡 2 dias |
| 8 | Criar landing page do produto (estática, fora do app) | Marketing | 🟡 3-5 dias |
| 9 | Documentação: "Como usar para venda balcão", "Como usar para despacho" | Docs | 🟡 2 dias |

**Tempo total estimado do MVP:** 2-3 semanas

### O que NÃO fazer no MVP

- ❌ Não construir módulo de vendas (o tipo "Venda Balcão" já funciona)
- ❌ Não construir módulo de oficina
- ❌ Não criar cobrança/billing
- ❌ Não migrar o banco
- ❌ Não refatorar o app.py monolítico em blueprints (isso é otimização, não valor)

---

## 9. Como Adaptar o Banco Atual para Esse Modelo

### Princípio: Mudanças aditivas, nunca destrutivas

> [!CAUTION]
> **Não alterar nenhuma tabela existente.** Apenas adicionar tabelas ou colunas novas.

### Alterações propostas no banco (para o MVP)

#### Nova tabela: `modulos_empresa`

```sql
CREATE TABLE IF NOT EXISTS modulos_empresa (
    id          SERIAL PRIMARY KEY,
    empresa_id  INTEGER NOT NULL REFERENCES empresas(id) ON DELETE CASCADE,
    modulo      TEXT NOT NULL,        -- 'despacho', 'vendas', 'oficina'
    ativo       BOOLEAN NOT NULL DEFAULT TRUE,
    ativado_em  TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    UNIQUE(empresa_id, modulo)
);
```

#### Nova coluna sugerida em `empresas` (futura)

```sql
-- Não fazer agora. Apenas para referência futura.
ALTER TABLE empresas ADD COLUMN IF NOT EXISTS nome_fantasia TEXT;
ALTER TABLE empresas ADD COLUMN IF NOT EXISTS segmento TEXT;  -- 'autopecas', 'padaria', 'geral'
```

#### Nova coluna sugerida em `tipos_movimentacao` (futura)

```sql
-- Associar tipo ao módulo que o criou
ALTER TABLE tipos_movimentacao ADD COLUMN IF NOT EXISTS modulo TEXT DEFAULT 'nucleo';
-- Valores: 'nucleo', 'despacho', 'vendas', 'oficina'
```

### O que NÃO mudar no banco

| Tabela | Decisão | Razão |
|--------|---------|-------|
| `empresas` | ❌ Não alterar | Funciona perfeitamente |
| `consultores` | ❌ Não alterar | O nome "consultor" pode parecer específico, mas renomear quebraria todo o app |
| `tipos_movimentacao` | ❌ Não alterar | É o coração da modularidade — já funciona |
| `produtos` | ❌ Não alterar | Totalmente genérico |
| `movimentacoes` | ❌ Não alterar | O campo `destino` pode ser NULL para quem não usa despacho |
| `itens_movimentacao` | ❌ Não alterar | Totalmente genérico |
| `log_conferencia` | ❌ Não alterar | Se o módulo despacho não está ativo, essa tabela simplesmente não é usada |
| `historico_estoque` | ❌ Não alterar | Totalmente genérico |
| `notificacoes` | ❌ Não alterar | Totalmente genérico |

---

## 10. Quais Telas Atuais Devem Ser Mantidas

### Telas que permanecem inalteradas (núcleo)

| Template | Rota | Razão |
|----------|------|-------|
| `login.html` | `/login` | ✅ Genérico — login por empresa + consultor |
| `index.html` | `/` | ✅ Dashboard home — mostra stats da empresa |
| `produtos.html` | `/produtos` | ✅ Totalmente genérico |
| `cadastrar_produto.html` | `/cadastrar_produto` | ✅ Totalmente genérico |
| `financeiro.html` | `/financeiro` | ✅ Genérico — mostra faturamento da empresa |
| `dashboard.html` | `/dashboard` | ✅ Genérico — dashboard operacional |
| `relatorio.html` | `/relatorio` | ✅ Genérico — relatório por período |
| `configuracoes.html` | `/configuracoes` | ✅ Genérico — gestão de tipos, consultores, empresa |
| `consultores.html` | `/consultores` | ✅ Genérico (referenciado via configurações) |
| `tipos.html` | `/tipos` | ✅ Genérico (redireciona para configurações) |
| `notificacoes.html` | `/notificacoes` | ✅ Genérico |
| `minha_senha.html` | `/minha_senha` | ✅ Genérico |
| `empresas.html` | `/superadmin/empresas` | ✅ Genérico — superadmin |
| `importar.html` | `/importar` | ✅ Genérico — importa qualquer tipo de movimentação |
| `base.html` | — (layout) | ✅ Layout base — apenas ajustar branding |

**Total: 15 templates mantidos sem alteração funcional.**

---

## 11. Quais Telas Devem Ser Renomeadas ou Reorganizadas

### Renomeações necessárias

| Atual | Proposta | Razão | Impacto |
|-------|----------|-------|---------|
| `listar.html` | `movimentacoes.html` | "Listar" é genérico demais — "movimentações" é o conceito central | 🟢 Rename + ajustar `render_template` |
| `cadastrar.html` | `nova_movimentacao.html` | Idem — contextualizar como movimentação | 🟢 Rename |
| `editar.html` | `editar_movimentacao.html` | Idem | 🟢 Rename |
| Rota `/despachos` | `/movimentacoes` | A listagem não é só de despachos | 🟡 URL change + redirect |

### Reorganizações na sidebar

| Atual | Proposta | Razão |
|-------|----------|-------|
| Seção "Principal" → "Movimentações" (ícone caminhão) | Seção "Principal" → "Movimentações" (ícone genérico) | O ícone `fa-truck-ramp-box` implica despacho |
| Logo "DespachoControl" + ícone caminhão | Nome atualizado + ícone neutro (`fa-cubes` ou `fa-layer-group`) | Branding genérico |
| Subtítulo "Gestão de Estoque" | "Controle Operacional" ou nome da empresa | Reposicionar |

### Telas que devem ser condicionais (módulo despacho)

| Template | Rota | Condição |
|----------|------|----------|
| `conferencia_v2.html` | `/conferencia/<id>` | Só visível se módulo `despacho` ativo |
| `qrcode_modal.html` | `/qrcode/<id>` | Só visível se módulo `despacho` ativo |
| `confirmar.html` | `/confirmar/<token>` | **SEMPRE visível** (é rota pública) |
| `confirmar_erro.html` | erro de confirmação | **SEMPRE visível** |

> [!NOTE]
> As telas de conferência e QR Code não precisam ser deletadas — apenas escondidas via flag de módulo. O botão na interface some, mas a rota ainda pode existir.

---

## 12. Plano de Transição: Do Atual para o Modular

### Fase 0: Preparação Estratégica (ESTAMOS AQUI)
**Duração: 1-2 dias — Nenhum código alterado**

- [x] Mapear todo o sistema (rotas, templates, tabelas)
- [x] Identificar núcleo vs. módulos
- [x] Definir posicionamento de produto
- [x] Criar este documento de estratégia
- [ ] Decisão: manter nome "DespachoControl" ou renomear?
- [ ] Decisão: qual nome para o produto genérico?

### Fase 1: Rebranding Leve (sem alterar lógica)
**Duração: 2-3 dias**

```
Alterações:
├── base.html → atualizar logo, nome, subtítulo
├── login.html → atualizar branding
├── README.md → atualizar descrição do projeto
├── Sidebar → trocar ícone do logo (fa-truck-fast → fa-layer-group)
├── Sidebar → label "Movimentações" (já está correto!)
└── <title> → "OperaControl" ou "DespachoControl — Controle Operacional"
```

**Não alterar:** Rotas, banco de dados, lógica de negócio.

### Fase 2: Renomeação de Rotas e Templates
**Duração: 2-3 dias**

```
Alterações:
├── /despachos → /movimentacoes (+ redirect 301 do antigo)
├── listar.html → movimentacoes.html
├── cadastrar.html → nova_movimentacao.html  
├── editar.html → editar_movimentacao.html
├── Variáveis 'despachos' nos templates → 'movimentacoes'
└── Funções: listar() → listar_movimentacoes()
```

**Não alterar:** Banco de dados, tabelas, colunas.

### Fase 3: Infraestrutura de Módulos
**Duração: 3-5 dias**

```
Alterações:
├── schema.sql → ADD TABLE modulos_empresa
├── seed_dev.sql → seed com módulos padrão
├── app.py → helper modulo_ativo(nome) que lê da tabela
├── base.html → sidebar condicional (esconde conferência se módulo despacho inativo)
├── nova_empresa() → perguntar quais módulos ativar
└── configuracoes.html → nova aba "Módulos" para ativar/desativar
```

### Fase 4: Refinamento do MVP
**Duração: 3-5 dias**

```
Alterações:
├── Landing page estática do produto
├── Onboarding: ao criar empresa, wizard de "qual é o seu negócio?"
├── Templates de tipos por segmento (autopeças, padaria, etc.)
├── Documentação por caso de uso
└── Testes com 2-3 empresas reais
```

### Diagrama da transição

```mermaid
graph LR
    A["Fase 0<br/>Estratégia<br/>(este doc)"] --> B["Fase 1<br/>Rebranding<br/>Leve"]
    B --> C["Fase 2<br/>Renomear<br/>Rotas"]
    C --> D["Fase 3<br/>Infra de<br/>Módulos"]
    D --> E["Fase 4<br/>MVP<br/>Comercial"]
    
    style A fill:#4ade80,color:#000
    style B fill:#86efac,color:#000
    style C fill:#fde68a,color:#000
    style D fill:#fbbf24,color:#000
    style E fill:#2563eb,color:#fff
```

---

## 13. O que NÃO Deve Ser Alterado Ainda

> [!CAUTION]
> **Nenhuma destas ações deve ser executada sem aprovação explícita e planejamento dedicado.**

### Código

| Item | Razão para NÃO alterar |
|------|----------------------|
| **Lógica de negócio das rotas** | Funciona. Qualquer mudança arrisca introduzir bugs em produção. |
| **Queries SQL** | Otimizadas e testadas. Refatorar para "ficar bonito" é risco sem valor. |
| **Sistema de permissões (7 flags)** | Simples e funcional. Não trocar por RBAC/ACL até que realmente escale. |
| **Templates HTML** | Investir em refatorar templates antes de ter clientes pagantes é desperdício. |
| **CSS/JS** | Funcional e responsivo. Redesign vem depois do product-market fit. |
| **Estrutura monolítica do app.py** | Blueprints seria "melhor", mas não agrega valor ao usuário. Fazer quando dói. |

### Banco de Dados

| Item | Razão para NÃO alterar |
|------|----------------------|
| **Tabelas existentes** | Dados reais em produção. Schema changes são operações de risco. |
| **Nomes de colunas** | `consultor` poderia ser `usuario`, mas renomear quebra 200+ queries. |
| **Nomes de tabelas** | `consultores` poderia ser `usuarios`, mas o custo de renomear é muito alto. |
| **Trigger + Functions** | Funcionam e são testados. Reescrever sem razão = bug. |
| **Migração para Firebase** | O plano está documentado em `FIREBASE-MIGRATION-PLAN.md`, mas NÃO deve ser executado agora. O PostgreSQL é a escolha correta para um SaaS com relatórios financeiros pesados. |

### Decisões de Produto

| Item | Razão para NÃO decidir agora |
|------|------------------------------|
| **Modelo de billing/cobrança** | Primeiro prove que há clientes. Depois cobre. |
| **Qual framework frontend usar** | Jinja2 funciona. React/Vue/Next vem depois de 10+ clientes. |
| **Separar em microserviços** | Monolito é a escolha certa para 0-1000 usuários. |
| **Domínio customizado por empresa** | Feature avançada. Slug é suficiente por anos. |
| **App nativo (iOS/Android)** | PWA é suficiente. App nativo é quando o faturamento justificar. |

---

## Resumo Executivo

```
┌──────────────────────────────────────────────────────────────┐
│                    DECISÃO ESTRATÉGICA                       │
│                                                              │
│  O sistema atual JÁ É uma plataforma modular.               │
│  A tabela tipos_movimentacao JÁ É o motor de flexibilidade. │
│  O schema JÁ É genérico o suficiente.                       │
│                                                              │
│  O que falta NÃO é código.                                  │
│  O que falta é POSICIONAMENTO e PACKAGING.                  │
│                                                              │
│  ┌────────────────────────────────────────────────────────┐  │
│  │  MVP = Rebranding + Renomear rotas + Flag de módulos  │  │
│  │  Tempo: 2-3 semanas                                   │  │
│  │  Risco: Baixo (mudanças superficiais)                 │  │
│  │  Valor: Alto (novo mercado)                           │  │
│  └────────────────────────────────────────────────────────┘  │
│                                                              │
│  O sistema de tipos_movimentacao com flags (afeta_estoque,   │
│  afeta_financeiro, eh_saida) É a modularidade.              │
│  Cada "módulo" é um conjunto de tipos pré-configurados      │
│  + telas especializadas opcionais.                          │
│                                                              │
│  Não reescreva. Reposicione.                                │
└──────────────────────────────────────────────────────────────┘
```
