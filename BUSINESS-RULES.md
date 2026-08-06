# BUSINESS-RULES.md — OperaControl

> **Versão:** 1.0 — 2026-07-09
> **Status:** Documento vivo — deve ser atualizado a cada decisão de produto relevante.
> **Escopo:** Define as regras de negócio da plataforma OperaControl como SaaS modular de controle operacional para microempresas.

---

## 1. Conceito Central: Tudo é uma Movimentação

### 1.1 O que é uma Movimentação

A **Movimentação** é a entidade central do sistema. Toda operação que envolve produtos, valores ou fluxo de estoque é registrada como uma movimentação.

> Uma movimentação é qualquer evento que mova, altere ou registre produtos e/ou valores dentro da empresa.

Exemplos:
- Um despacho de peças para o cliente → Movimentação (tipo: Despacho)
- Uma venda no balcão → Movimentação (tipo: Venda Balcão)
- Uma devolução de mercadoria → Movimentação (tipo: Devolução)
- Um ajuste de inventário → Movimentação (tipo: Regularização Estoque)
- Uma entrada de compra → Movimentação (tipo: Entrada Compra)

### 1.2 O que define o comportamento de uma Movimentação

O comportamento é inteiramente determinado pelo **Tipo de Movimentação**, não pela tela ou pela rota. A mesma tela, a mesma lógica de backend e o mesmo banco de dados servem para qualquer tipo de operação.

### 1.3 Estrutura de uma Movimentação

| Campo | Obrigatório | Descrição |
|---|---|---|
| `empresa_id` | Sim | Isolamento multi-tenant |
| `tipo_id` | Sim | Define o comportamento |
| `numero_doc` | Não | NF, OS, pedido, ou qualquer identificador externo |
| `cliente` | Não | Nome livre (sem vinculação a cadastro por enquanto) |
| `consultor` | Sim | Usuário que criou |
| `data` | Sim | Data da operação |
| `destino` | Não | Usado pelo módulo Despacho |
| `observacao` | Não | Texto livre |
| `valor_total` | Calculado | Soma dos itens |
| `desconto` | Não | Valor em R$ aplicado ao total |
| `valor_final` | Calculado | `valor_total - desconto` (mínimo 0) |
| `status` | Sim | Estado atual da movimentação |
| `arquivado` | Bool | Movimentações arquivadas saem da listagem principal |
| `qr_token` | Auto | Token único para QR Code de confirmação |

### 1.4 Itens de uma Movimentação

Cada movimentação pode ter zero ou mais itens (`itens_movimentacao`). Cada item possui:
- Produto vinculado (opcional — pode ser item avulso sem cadastro)
- Código de barras e código do produto
- Descrição livre
- Quantidade e preço unitário
- `subtotal` calculado automaticamente (GENERATED ALWAYS)
- `qtd_conferida` — preenchida durante a conferência
- `status_item` — `Pendente`, `Conferido`, `Divergente`

> **Regra:** Um item sem `produto_id` é válido. Permite registrar itens não cadastrados no sistema de produtos sem bloquear a operação.

---

## 2. Regras de Tipos de Movimentação (`tipos_movimentacao`)

### 2.1 O que são

Tipos de movimentação são templates configuráveis por empresa que definem **como** uma movimentação se comporta. São o coração da modularidade do sistema.

### 2.2 Flags de comportamento

| Flag | Tipo | Regra |
|---|---|---|
| `afeta_estoque` | Boolean | Se `TRUE`: ao finalizar, executa baixa ou entrada no estoque via `fn_registrar_historico_estoque` |
| `afeta_financeiro` | Boolean | Se `TRUE`: a movimentação é incluída nos cálculos de faturamento e relatórios financeiros |
| `eh_saida` | Boolean | Se `TRUE`: saída de estoque (sinal negativo). Se `FALSE`: entrada de estoque (sinal positivo) |
| `requer_aprovacao` | Boolean | Se `TRUE`: ao criar, status inicial é `Aguardando Aprovação` em vez de `Aberto` |
| `ativo` | Boolean | Tipos inativos não aparecem no formulário de cadastro |

### 2.3 Combinações de flags e seu efeito

| `afeta_estoque` | `afeta_financeiro` | `eh_saida` | Exemplo de uso |
|---|---|---|---|
| TRUE | TRUE | TRUE | Venda Balcão, Despacho |
| TRUE | FALSE | TRUE | Cortesia, Requisição Oficina, Transferência |
| TRUE | FALSE | FALSE | Regularização, Entrada de Compra |
| TRUE | TRUE | FALSE | Devolução com reembolso |
| FALSE | TRUE | TRUE | Serviço prestado (sem produto físico) |
| FALSE | FALSE | FALSE | Tipo administrativo (sem impacto) |

### 2.4 Tipos pré-cadastrados (seed da empresa padrão)

| Código | Nome | Afeta Estoque | Afeta Financeiro | É Saída |
|---|---|---|---|---|
| `DESPACHO` | Despacho | Sim | Sim | Sim |
| `VENDA_BALCAO` | Venda Balcão | Sim | Sim | Sim |
| `REQ_OFICINA` | Requisição Oficina | Sim | Não | Sim |
| `CORTESIA` | Cortesia | Sim | Não | Sim |
| `TRANSF_MATRIX` | Transferência Matrix | Sim | Não | Sim |
| `REG_ESTOQUE` | Regularização Estoque | Sim | Não | Não |
| `DEVOLUCAO` | Devolução | Sim | Sim | Não |
| `ENTRADA_COMPRA` | Entrada Compra | Sim | Não | Não |

### 2.5 Regras de gestão de tipos

- Cada empresa gerencia seus próprios tipos. Isolamento por `empresa_id`.
- `codigo` deve ser único por empresa (`UNIQUE(codigo, empresa_id)`).
- Um tipo não pode ser excluído se houver movimentações vinculadas.
- Ao desativar um tipo (`ativo = FALSE`), movimentações existentes com esse tipo não são afetadas.
- A `ordem` define a sequência de exibição no formulário de cadastro.

---

## 3. Regras de Estoque

### 3.1 Quando o estoque é movimentado

O estoque **só é baixado (ou entrado) no momento da finalização**, não na criação. A regra é:

```
Se tipo.afeta_estoque = TRUE
E movimentacao.status IN ('Finalizado', 'Finalizado com Divergência')
E movimentacao.estoque_baixado = FALSE
→ Executar fn_registrar_historico_estoque() para cada item
→ Marcar movimentacao.estoque_baixado = TRUE
```

> **Regra crítica:** A flag `estoque_baixado` é idempotente — garante que o estoque não seja baixado duas vezes, mesmo que a rota de finalização seja chamada mais de uma vez.

### 3.2 Cálculo do delta de estoque

```
Se tipo.eh_saida = TRUE  → delta = -1 × quantidade do item
Se tipo.eh_saida = FALSE → delta = +1 × quantidade do item
```

### 3.3 Atualização do produto

A função `fn_registrar_historico_estoque` executa atomicamente:
1. Captura `estoque_antes` do produto
2. Aplica `estoque_atual = estoque_atual + delta`
3. Captura `estoque_depois`
4. Insere registro em `historico_estoque`

### 3.4 Estoque crítico

A view `vw_estoque_critico` identifica produtos onde `estoque_atual <= estoque_minimo`. Aparece no dashboard do índice como alerta. Aplica-se somente a produtos ativos.

### 3.5 Itens sem produto cadastrado

Um item de movimentação pode ter `produto_id = NULL`. Nesse caso:
- A movimentação é registrada normalmente
- O estoque **não é movimentado** (não há produto para atualizar)
- O item é incluído nos cálculos financeiros normalmente

### 3.6 Cancelamento e estoque

Movimentações canceladas **não revertem** o estoque automaticamente. Se o estoque já foi baixado antes do cancelamento, é necessário criar uma movimentação de regularização manualmente.

> **Decisão de produto:** Reversão automática de estoque no cancelamento é uma funcionalidade futura. Não implementada no MVP.

### 3.7 Recalculação de total (trigger)

O trigger `trg_recalcular_total` recalcula `valor_total` e `valor_final` da movimentação automaticamente após qualquer INSERT, UPDATE ou DELETE em `itens_movimentacao`. O campo `desconto` é preservado.

---

## 4. Regras de Financeiro

### 4.1 O que entra no faturamento

Uma movimentação é computada no faturamento se e somente se:
```
tipo.afeta_financeiro = TRUE
AND tipo.eh_saida = TRUE
AND movimentacao.status != 'Cancelado'
AND movimentacao.arquivado = FALSE
```

### 4.2 Devoluções no financeiro

Devoluções com `afeta_financeiro = TRUE` e `eh_saida = FALSE` podem ser usadas para representar crédito ou estorno. **Não há lógica automática de compensação** — o relatório financeiro mostra cada tipo separadamente.

### 4.3 Descontos

- `desconto` é aplicado ao total da movimentação (não por item)
- `valor_final = MAX(0, valor_total - desconto)`
- O desconto não pode resultar em valor_final negativo
- Desconto é preservado ao editar uma movimentação

### 4.4 Relatórios financeiros

O sistema calcula:
- Faturamento do dia, mês e ano
- Faturamento por tipo de movimentação
- Top clientes por valor
- Gráfico de série temporal

Todos os cálculos são feitos via agregações SQL em tempo real — não há tabela de cache de financeiro.

### 4.5 Movimentações arquivadas

Movimentações com `arquivado = TRUE` são **excluídas de todos os cálculos financeiros e dashboards**. Arquivar é uma forma de remover da visão operacional sem excluir o registro.

---

## 5. Regras de Status

### 5.1 Ciclo de vida de uma Movimentação

```
[Criação]
    │
    ▼
Aguardando Aprovação  ─── (se requer_aprovacao = TRUE) ───► Aberto
    │                                                          │
    │  (aprovação por admin)                                   │
    └─────────────────────────────────────────────────────────►│
                                                               │
                                                               ▼
                                                           Em Separação
                                                               │
                                                               ▼
                                                          Em Conferência
                                                               │
                                                               ▼
                                                           Conferido
                                                               │
                                                    ┌──────────┴──────────┐
                                                    ▼                     ▼
                                                Finalizado    Finalizado com Divergência
                                                    │
                                            (QR Code de entrega)
                                                    │
                                                    ▼
                                               Despachado
                                                    │
                                                    ▼
                                                Entregue / Retirado
                                                    
    ── Em qualquer estado ──► Cancelado
```

### 5.2 Estados disponíveis

| Status | Descrição | Baixa Estoque? |
|---|---|---|
| `Aberto` | Criada, aguardando operação | Não |
| `Aguardando Aprovação` | Criada com tipo que exige aprovação | Não |
| `Em Separação` | Separação física em andamento | Não |
| `Em Conferência` | Conferência de itens em andamento | Não |
| `Conferido` | Todos os itens conferidos | Não |
| `Despachado` | Enviado ao destino | Não |
| `Finalizado` | Concluída com sucesso | **Sim** |
| `Finalizado com Divergência` | Concluída com itens faltantes/excedentes | **Sim** |
| `Entregue` | Confirmação de recebimento via QR Code | Não (já estava finalizado) |
| `Retirado` | Cliente retirou pessoalmente | Não |
| `Cancelado` | Operação cancelada | Não |

### 5.3 Regras de transição de status

- A maioria das transições é livre (o usuário pode alterar manualmente via edição)
- A transição para `Finalizado` ou `Finalizado com Divergência` dispara a baixa de estoque
- A transição para `Entregue` só ocorre via QR Code (rota pública `/confirmar/<token>`)
- Transições disparam notificações automáticas para a empresa
- **`Cancelado`** não reverte estoque (ver regra 3.6)

### 5.4 Status e a conferência

Os estados `Em Conferência` e `Conferido` são usados pelo **módulo Despacho**. Uma empresa que não usa despacho pode ignorá-los — a movimentação vai direto de `Aberto` para `Finalizado`.

---

## 6. Regras de Aprovação

### 6.1 Quando se aplica

O fluxo de aprovação é ativado por tipo de movimentação via flag `requer_aprovacao = TRUE`.

### 6.2 Fluxo

1. Usuário cria movimentação com tipo que requer aprovação
2. Status inicial → `Aguardando Aprovação`
3. Apenas **administradores** podem aprovar (`is_admin = TRUE`)
4. Aprovação via botão na tela de edição → status → `Aberto`
5. Após aprovação, segue o fluxo normal

### 6.3 Restrições durante aprovação

- Movimentação em `Aguardando Aprovação` **não pode ser conferida**
- Movimentação em `Aguardando Aprovação` pode ser cancelada por qualquer usuário com permissão

### 6.4 Notificação

A criação de uma movimentação com `Aguardando Aprovação` deve gerar notificação para a empresa (implementação atual: notificação geral na tabela `notificacoes`).

---

## 7. Regras de Permissões

### 7.1 Modelo de permissões

O sistema usa um modelo plano de **7 flags booleanas** por usuário (`consultores`). Não há RBAC (Role-Based Access Control) hierárquico.

| Flag | Acesso concedido |
|---|---|
| `is_admin` | Acesso total + todas as permissões abaixo |
| `perm_financeiro` | Visualizar relatórios financeiros, dashboard, faturamento |
| `perm_configuracoes` | Acessar configurações: tipos, consultores, empresa, importação |
| `perm_excluir` | Excluir movimentações permanentemente |
| `perm_forcar_divergencia` | Finalizar conferência com divergência forçada |
| `perm_ver_todos` | Ver movimentações de todos os consultores (não apenas as próprias) |
| `notif_email` | Receber notificações por e-mail (funcionalidade futura) |

### 7.2 Regra de visibilidade de movimentações

```
Se perm_ver_todos = FALSE E is_admin = FALSE:
    → Usuário vê apenas movimentações onde movimentacao.consultor = session.consultor

Se perm_ver_todos = TRUE OU is_admin = TRUE:
    → Usuário vê todas as movimentações da empresa
```

### 7.3 Superadmin (empresa_id = 1)

Usuários com `is_admin = TRUE` **e** `empresa_id = 1` têm acesso à área de superadmin:
- Criar, editar e visualizar todas as empresas
- Acessar dados de qualquer empresa (isolamento é lógico, não físico no acesso do superadmin)

### 7.4 Isolamento multi-tenant

Todas as queries de dados filtram por `empresa_id = session.empresa_id`. Não há mecanismo de row-level security no banco — o isolamento é garantido pela aplicação.

> **Risco de segurança:** Se uma query esquecer o filtro `empresa_id`, dados de outra empresa podem vazar. Toda rota deve usar `get_eid()` e incluir `empresa_id` em todos os predicados.

### 7.5 Autenticação

- Login por nome + senha + slug da empresa
- Senha armazenada com hash `pbkdf2:sha256` (werkzeug)
- Sessão Flask com `SECRET_KEY`
- Sem tokens JWT — sessão server-side
- Sem "lembrar de mim" — sessão expira ao fechar o browser

---

## 8. Regras de Importação de Planilhas e XML

### 8.1 Importação de Produtos (Excel)

A rota `/importar` suporta importação de produtos via planilha Excel (`.xlsx`).

**Regras:**
- A planilha deve seguir o modelo disponível em `/modelo_excel`
- Colunas obrigatórias: `codigo_produto`, `descricao`
- Colunas opcionais: `codigo_barras`, `unidade`, `preco_venda`, `preco_custo`, `estoque_atual`, `estoque_minimo`, `categoria`
- Produtos com `codigo_produto` já existente para a empresa são **atualizados** (upsert)
- Produtos novos são **inseridos**
- Valores numéricos inválidos são substituídos por `0`
- A importação é atômica: ou todos os produtos são processados, ou nenhum (rollback em caso de erro)

### 8.2 Importação de Movimentações (Excel)

A rota `/importar` também suporta importação de movimentações via Excel.

**Regras:**
- Cada linha representa uma movimentação
- O `codigo` do tipo de movimentação deve existir na empresa
- Movimentações importadas iniciam com status `Aberto`
- Itens de movimentação podem ser importados junto (estrutura hierárquica na planilha)

### 8.3 Importação XML (NF-e)

**Status:** Estrutura presente na rota `/importar`, mas importação de XML de NF-e é funcionalidade futura.

**Regra futura:** O XML de NF-e seria parseado para criar automaticamente uma movimentação do tipo `ENTRADA_COMPRA` com os itens da nota.

### 8.4 Modelo de exportação

O sistema gera um modelo de planilha via `/modelo_excel` para guiar a importação. O modelo inclui cabeçalhos e linhas de exemplo.

---

## 9. Regras do Módulo Despacho

### 9.1 O que é o módulo Despacho

O módulo Despacho é o conjunto de funcionalidades específicas para operações de logística, separação, conferência e entrega de mercadorias. É o módulo original do sistema e o mais maduro.

### 9.2 Fluxo completo do módulo Despacho

```
1. Criação da movimentação (tipo: Despacho)
       ↓
2. Status: Aberto
       ↓
3. Acionar Conferência → /conferencia/<id>
       ↓
4. Status: Em Conferência
       ↓
5. Scanner de código de barras → item a item
       ↓
6. Todos conferidos → Status: Conferido
       ↓
7. Finalizar → Status: Finalizado (ou Finalizado com Divergência)
       → Estoque baixado
       ↓
8. QR Code gerado → /qrcode/<id>
       ↓
9. Cliente escaneia QR Code → /confirmar/<token>
       ↓
10. Coleta: assinatura digital + geolocalização + nome do recebedor
       ↓
11. Status: Entregue
```

### 9.3 Conferência por código de barras

- Acessível via `/conferencia/<id>`
- Scanner via câmera do celular (html5-qrcode) ou entrada manual
- Cada scan incrementa `qtd_conferida` do item correspondente
- Scan duplicado é detectado e bloqueado (ou permitido com confirmação)
- Log completo em `log_conferencia` com timestamp e consultor
- Suporte a lançamento por quantidade manual além do scanner

**Regras de divergência:**
- Se `qtd_conferida < quantidade` → item com divergência (faltando)
- Se `qtd_conferida > quantidade` → item com divergência (excedente)
- Finalização com divergência requer permissão `perm_forcar_divergencia` ou aprovação de admin

### 9.4 QR Code de entrega

- Gerado automaticamente no cadastro da movimentação
- Token único (`qr_token`) armazenado na movimentação
- QR Code aponta para `/confirmar/<token>` (rota pública, sem autenticação)
- QR Code é regenerado dinamicamente a cada visualização (suporte a ngrok/proxy)
- Download do PNG disponível em `/qrcode/download/<id>`

### 9.5 Confirmação pública de entrega

- Rota `/confirmar/<token>` é **pública** — acessível sem login
- Coleta: nome do recebedor, assinatura desenhada em canvas (base64), latitude e longitude (GPS)
- Após confirmação: status → `Entregue`, dados gravados em campos da movimentação
- Confirmação é idempotente — se já `Entregue`, exibe comprovante sem re-gravar
- Geolocalização é opcional (dispositivos sem GPS ou acesso via HTTP sem HTTPS confirmam sem GPS)

### 9.6 Campo "Destino"

- Campo `destino` na movimentação é específico do contexto de despacho
- Representa cidade, filial, ponto de entrega
- Opcional — `NULL` permitido para outros tipos de movimentação

### 9.7 Comprovante de entrega digital

Disponível na tela de edição após status `Entregue`:
- Nome do recebedor
- Data e hora da confirmação
- Assinatura digital (imagem base64)
- Coordenadas GPS + link Google Maps
- Mapa interativo Leaflet (se GPS disponível)

---

## 10. Regras Futuras — Módulo Vendas

### 10.1 Conceito

O módulo Vendas Balcão adiciona uma **tela de PDV (Ponto de Venda) rápido** otimizada para atendimento no balcão, sem alterar a estrutura de movimentações.

> O tipo `VENDA_BALCAO` já existe. O módulo apenas adiciona a interface especializada.

### 10.2 Regras planejadas

**Tela de PDV:**
- Busca rápida de produto por código ou nome (com autocomplete)
- Adição de itens com quantidade e preço
- Aplicação de desconto por item ou total
- Finalização em um clique (cria movimentação e já finaliza)

**Relatórios:**
- Resumo do caixa do dia (por consultor)
- Vendas por período
- Produtos mais vendidos

**Desconto por item:**
- Atualmente o desconto é aplicado ao total da movimentação
- O módulo Vendas Balcão pode introduzir desconto por item (nova coluna em `itens_movimentacao`)

### 10.3 O que NÃO será o módulo Vendas (MVP)

- ❌ Sem integração fiscal (NFC-e, NF-e) — V4+
- ❌ Sem integração com maquininha de cartão
- ❌ Sem caixa fechamento/sangria no MVP
- ❌ Sem múltiplos caixas simultâneos

### 10.4 Critério de ativação

O módulo Vendas será ativado por empresa via flag na tabela futura `modulos_empresa`.

---

## 11. Regras Futuras — Clientes e Fornecedores

### 11.1 Clientes

**Estado atual:** O campo `cliente` em `movimentacoes` é texto livre. Não há cadastro de clientes.

**Estado futuro planejado:**
- Tabela `clientes` com: nome, CPF/CNPJ, telefone, e-mail, endereço
- Vinculação opcional: `movimentacoes.cliente_id → clientes.id`
- Campo `cliente` (texto) mantido para retrocompatibilidade
- Histórico de movimentações por cliente
- CRM leve: total gasto, última compra, ticket médio

**Regras planejadas:**
- Cliente é opcional — movimentação sem cliente vinculado é válida
- Não há validação de CPF/CNPJ no MVP do módulo
- Um cliente pode estar vinculado a múltiplas empresas (via `empresa_id`)

### 11.2 Fornecedores

**Estado atual:** Não existe cadastro de fornecedores. Entradas de compra registram o fornecedor no campo `cliente` (por enquanto).

**Estado futuro planejado:**
- Tabela `fornecedores` com: razão social, CNPJ, contato, condições de pagamento
- Vinculação: `movimentacoes.fornecedor_id` para movimentações de entrada
- Histórico de compras por fornecedor
- Pedido de compra (nova entidade ou subtipo de movimentação)

**Regras planejadas:**
- Fornecedor é opcional — entrada de compra sem fornecedor vinculado é válida
- Um fornecedor pertence a uma empresa (por `empresa_id`)

---

## 12. Regras de Módulos por Empresa

### 12.1 Estrutura de módulos

Cada módulo é identificado por uma chave de texto (`slug`):

| Módulo | Slug | Status |
|---|---|---|
| Núcleo Operacional | `nucleo` | Sempre ativo, não pode ser desativado |
| Despacho & Logística | `despacho` | Ativo por padrão no seed atual |
| Vendas Balcão | `vendas` | Planejado — V2 |
| Oficina & Serviços | `oficina` | Planejado — V2 |
| Compras & Fornecedores | `compras` | Planejado — V2 |

### 12.2 Tabela `modulos_empresa` (futura)

```sql
CREATE TABLE modulos_empresa (
    id          SERIAL PRIMARY KEY,
    empresa_id  INTEGER NOT NULL REFERENCES empresas(id) ON DELETE CASCADE,
    modulo      TEXT NOT NULL,
    ativo       BOOLEAN NOT NULL DEFAULT TRUE,
    ativado_em  TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    UNIQUE(empresa_id, modulo)
);
```

### 12.3 Como um módulo afeta o sistema

Quando um módulo está **ativo** para uma empresa:
- Seus tipos de movimentação pré-definidos aparecem no formulário
- Suas rotas específicas ficam acessíveis (ex: `/conferencia/<id>`)
- Seus ícones e botões aparecem na interface

Quando um módulo está **inativo**:
- Suas rotas retornam 403 ou redirecionam
- Seus botões/ícones somem da interface
- Movimentações existentes com tipos desse módulo são mantidas (não apagadas)

### 12.4 Ativação de módulos

**Atual:** Todos os módulos estão sempre ativos (sem controle por empresa).

**Futuro:**
- Superadmin pode ativar/desativar módulos por empresa
- Admin da empresa pode ativar módulos dentro dos permitidos pelo plano
- Wizard de onboarding pergunta quais módulos a empresa precisa

### 12.5 Módulo e tipos de movimentação

Futuramente, cada `tipo_movimentacao` terá uma coluna `modulo` indicando a qual módulo pertence. Isso permite que ao desativar um módulo, seus tipos sejam ocultados do formulário automaticamente.

---

## 13. Regras de Planos e Limites

### 13.1 Planos disponíveis

O campo `plano` existe na tabela `empresas` mas **não é enforced** atualmente. Os limites abaixo são a especificação futura:

| Plano | Usuários | Produtos | Módulos | Movimentações/mês |
|---|---|---|---|---|
| `gratuito` | 1 | 50 | Núcleo apenas | 100 |
| `basico` | 3 | 500 | Núcleo + 1 módulo | Ilimitado |
| `pro` | 10 | Ilimitado | Todos os módulos | Ilimitado |
| `enterprise` | Ilimitado | Ilimitado | Todos + superadmin | Ilimitado |

### 13.2 Enforcement de limites (futuro)

Os limites serão verificados em:
- Criação de consultores → checar limite de usuários do plano
- Criação de produtos → checar limite de produtos do plano
- Ativação de módulos → checar módulos permitidos pelo plano
- Criação de movimentações → checar limite mensal (plano gratuito)

### 13.3 Upgrade de plano

O upgrade de plano é feito pelo superadmin alterando o campo `plano` na empresa. Não há billing integrado no MVP.

### 13.4 Trial

**Planejado:** Novas empresas iniciam no plano `pro` por 14 dias, depois passam automaticamente para `gratuito` se não contratarem.

---

## 14. O Que Deve Ser Implementado Agora (Fase 3 em diante)

> Estas são as próximas implementações aprovadas, em ordem de prioridade.

### 14.1 Fase 3 — Infraestrutura de Módulos

**Objetivo:** Criar o mecanismo técnico para controlar quais funcionalidades cada empresa acessa.

- [ ] Criar tabela `modulos_empresa` no banco
- [ ] Seed: inserir módulo `despacho` ativo para todas as empresas existentes
- [ ] Helper `modulo_ativo(empresa_id, modulo)` em `app.py`
- [ ] `base.html`: ocultar botões de Conferência e QR Code se módulo `despacho` inativo
- [ ] Tela de configurações: nova aba "Módulos" para ativar/desativar por empresa
- [ ] Rota `/configuracoes/modulos` protegida por admin
- [ ] Ao criar nova empresa: wizard de onboarding perguntando quais módulos ativar

**Regras de implementação:**
- Não alterar nenhuma tabela existente
- O módulo `nucleo` é implícito — nunca cadastrado na tabela (sempre ativo)
- Retrocompatibilidade: empresas sem registro em `modulos_empresa` tratadas como "todos ativos"

### 14.2 Fase 4 — Onboarding e Refinamento

- [ ] Wizard de criação de empresa (superadmin) com seleção de módulos e segmento
- [ ] Templates de tipos por segmento (autopeças, padaria, varejo)
- [ ] Landing page estática do produto (fora do app)
- [ ] Documentação por caso de uso

### 14.3 Melhorias imediatas (qualquer fase)

- [ ] Paginação na listagem de movimentações (performance com volume alto)
- [ ] Exportação da listagem em Excel/PDF
- [ ] Filtro por período de datas na listagem
- [ ] Busca por número de documento na listagem
- [ ] Campo de pesquisa global (já existe o atalho Ctrl+K na UI)

---

## 15. O Que Deve Ficar Para Depois

> Itens que **não devem ser implementados** no MVP e fases próximas.

### 15.1 Não fazer agora — código

| Item | Razão |
|---|---|
| Refatorar `app.py` em blueprints Flask | Custo alto, zero valor para o usuário agora |
| Migrar para Firebase/Firestore | PostgreSQL é a escolha correta para relatórios financeiros |
| Implementar RBAC completo | 7 flags são suficientes para o porte atual |
| Frontend React/Vue/Next.js | Jinja2 funciona e é suficiente |
| Testes automatizados (pytest) | Importante, mas não bloqueia o produto |
| Separar em microserviços | Monolito é correto para 0-1000 usuários |

### 15.2 Não fazer agora — produto

| Item | Razão |
|---|---|
| Integração fiscal (NFC-e, NF-e, SEFAZ) | Complexidade legal e técnica alta — V4+ |
| Módulo de Vendas Balcão completo | O tipo já existe; a tela especializada vem depois |
| Billing/cobrança integrada (Stripe, PagSeguro) | Primeiro provar clientes, depois cobrar |
| App nativo iOS/Android | PWA é suficiente; app nativo quando faturamento justificar |
| Domínio customizado por empresa | Slug é suficiente por anos |
| Marketplace / catálogo público | Escopo muito maior que o núcleo operacional |
| Orçamentos e propostas comerciais | V3 — depois de ter o módulo Vendas funcionando |
| Módulo de RH / ponto eletrônico | Fora do escopo da plataforma operacional |
| IA / análise preditiva | Sem dados históricos suficientes para treinar |

### 15.3 Banco de dados — o que nunca alterar sem planejamento dedicado

| Item | Razão |
|---|---|
| Renomear coluna `consultor` para `usuario` | Quebra 200+ queries |
| Renomear tabela `consultores` para `usuarios` | Quebra toda a aplicação |
| Alterar tabelas existentes (colunas/constraints) | Risco em produção — apenas operações aditivas |
| Remover triggers ou functions | Podem estar garantindo integridade silenciosamente |
| Alterar `fn_registrar_historico_estoque` | Função crítica — qualquer bug quebra o estoque |

---

## Apêndice: Glossário

| Termo | Definição |
|---|---|
| **Movimentação** | Qualquer operação registrada no sistema que envolva produtos e/ou valores |
| **Tipo de Movimentação** | Template configurável que define o comportamento de uma movimentação |
| **Consultor** | Usuário do sistema vinculado a uma empresa (pode ser operador, vendedor, etc.) |
| **Empresa** | Tenant do sistema — cada empresa tem seus dados isolados |
| **Módulo** | Conjunto de funcionalidades opcionais que podem ser ativadas por empresa |
| **Núcleo** | Conjunto de funcionalidades sempre disponíveis para qualquer empresa |
| **Superadmin** | Usuário administrador da empresa com `id = 1` (empresa matriz do SaaS) |
| **Arquivado** | Movimentação removida da visão operacional sem exclusão física |
| **Baixa de Estoque** | Execução de `fn_registrar_historico_estoque` ao finalizar movimentação |
| **Divergência** | Diferença entre quantidade pedida e quantidade conferida em um item |

---

*OperaControl — Regras de Negócio v1.0*
*Última atualização: 2026-07-09*
*Não altere este documento sem aprovação. Mudanças aqui devem refletir mudanças no produto.*
