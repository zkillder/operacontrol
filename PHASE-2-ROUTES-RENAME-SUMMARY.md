# PHASE-2-ROUTES-RENAME-SUMMARY

Resumo técnico da **Fase 2 — Renomeação de Rotas e Templates** do projeto OperaControl.

---

## 1. Arquivos Alterados

| Arquivo | Tipo de Alteração |
|---|---|
| `app.py` | Rotas renomeadas, funções renomeadas, render_template atualizado |
| `templates/base.html` | Links da sidebar atualizados |
| `templates/index.html` | Links atualizados (sidebar e botões) |
| `templates/qrcode_modal.html` | Link Voltar e botão Nova Movimentação atualizados |
| `templates/conferencia_v2.html` | Link Voltar atualizado |
| `README.md` | Nota sobre Fase 2 adicionada |

## 2. Rotas Novas

| Rota | Função | Template |
|---|---|---|
| `GET /movimentacoes` | `listar_movimentacoes()` | `movimentacoes.html` |
| `GET/POST /nova-movimentacao` | `nova_movimentacao()` | `nova_movimentacao.html` |
| `GET/POST /editar/<id>` | `editar_movimentacao()` | `editar_movimentacao.html` |

> A rota `/editar/<id>` manteve a mesma URL — apenas o nome da função mudou.

## 3. Rotas Antigas Mantidas como Redirect

| Rota antiga | Redireciona para | Função |
|---|---|---|
| `GET /despachos` | `/movimentacoes` | `listar()` → `redirect(listar_movimentacoes)` |
| `GET/POST /cadastrar` | `/nova-movimentacao` | `cadastrar()` → `redirect(nova_movimentacao)` |

> Qualquer bookmark ou link externo para `/despachos` ou `/cadastrar` continuará funcionando (HTTP 302).
> Os query params de filtro (ex: `/despachos?status=Aberto`) são propagados corretamente.

## 4. Templates Renomeados (Novos Criados)

| Template antigo | Template novo | Status |
|---|---|---|
| `listar.html` | `movimentacoes.html` | Criado — antigo mantido intacto |
| `cadastrar.html` | `nova_movimentacao.html` | Criado — antigo mantido intacto |
| `editar.html` | `editar_movimentacao.html` | Criado — antigo mantido intacto |

> Os templates antigos NÃO foram deletados.

## 5. Funções Renomeadas

| Função antiga | Função nova | Endpoint Flask |
|---|---|---|
| `listar()` | `listar_movimentacoes()` | `listar_movimentacoes` |
| `cadastrar()` | `nova_movimentacao()` | `nova_movimentacao` |
| `editar()` | `editar_movimentacao()` | `editar_movimentacao` |

Funções antigas mantidas como stubs de compatibilidade (redirect):
- `listar()` → redirect para `listar_movimentacoes`
- `cadastrar()` → redirect para `nova_movimentacao`
- `editar(id)` → helper de compatibilidade (não decorado com @app.route)

### Redirects internos atualizados em app.py

Todas as chamadas `url_for("listar")` foram atualizadas para `url_for("listar_movimentacoes")` nas funções:
- `editar_movimentacao`, `arquivar`, `desarquivar`, `excluir_despacho`, `finalizar`, `cancelar`, `conferencia`, `ver_qrcode`

## 6. Textos Alterados

| Local | Texto antigo | Texto novo |
|---|---|---|
| `editar_movimentacao.html` — title | `Editar #... — OperaControl` | `Editar Movimentação #... — OperaControl` |
| `editar_movimentacao.html` — page_title | `Editar Despacho #...` | `Editar Movimentação #...` |
| `editar_movimentacao.html` — h2 | `Editar Despacho #...` | `Editar Movimentação #...` |
| `editar_movimentacao.html` — popup Leaflet | `Despacho #...` | `Movimentação #...` |
| `editar_movimentacao.html` — confirm excluir | `...este despacho?` | `...esta movimentação?` |
| `qrcode_modal.html` — botão | `Novo Despacho` | `Nova Movimentação` |

### Textos preservados intencionalmente (regra 7)
- "Conferência", "Conferido", "Finalizar e despachar"
- "QR Code de entrega", "Confirmação de entrega"
- "Destino", "Despacho" onde é contexto operacional

## 7. O Que NÃO Foi Alterado

- Banco de dados: schema.sql, tabelas, colunas, triggers, views, functions
- Queries SQL (nenhuma alterada)
- Regras de negócio: estoque, financeiro, aprovação, conferência, QR Code
- CSS / JS (static/)
- Firebase (não existe neste projeto)
- Rotas: /finalizar, /cancelar, /arquivar, /conferencia, /qrcode, /confirmar, /relatorio, /financeiro, /dashboard, /configuracoes, etc.
- Templates: conferencia_v2.html, confirmar.html, dashboard.html, financeiro.html, etc. (exceto links de navegação)
- Templates antigos: listar.html, cadastrar.html, editar.html (mantidos, apenas não são mais servidos como rota primária)

## 8. Como Testar

### Rotas novas
```
GET  /movimentacoes          → Lista de movimentações (template: movimentacoes.html)
GET  /nova-movimentacao      → Formulário de criação (template: nova_movimentacao.html)
GET  /editar/<id>            → Formulário de edição (template: editar_movimentacao.html)
```

### Rotas antigas (redirect HTTP 302)
```
GET  /despachos              → deve redirecionar para /movimentacoes
GET  /despachos?status=Aberto → deve redirecionar para /movimentacoes?status=Aberto
POST /cadastrar              → deve redirecionar para /nova-movimentacao
```

### Navegação interna
1. Login → clicar "Movimentações" na sidebar → vai para `/movimentacoes`
2. Dashboard → clicar "Nova Movimentação" → vai para `/nova-movimentacao`
3. Dashboard → clicar "Ver todas" → vai para `/movimentacoes`
4. Criar movimentação → redireciona para QR Code → botão "Nova Movimentação" funciona
5. Clicar Editar em qualquer linha → abre `/editar/<id>` com template novo
6. Salvar edição → redireciona para `/movimentacoes`
7. Arquivar / Excluir → redireciona para `/movimentacoes`
8. Conferência → botão Voltar → vai para `/movimentacoes`

## 9. Riscos de Regressão

| Risco | Probabilidade | Mitigação |
|---|---|---|
| Bookmarks em `/despachos` | Baixo | Redirect HTTP 302 ativo com query params |
| `url_for('listar')` em templates legados | Baixo | Templates legados não servidos como primário |
| `url_for('cadastrar')` em código externo | Médio | Redirect HTTP 302 + função `cadastrar()` mantida |
| `url_for('editar', id=...)` em templates | Baixo | Função `editar(id)` mantida como helper |
| Filtros de URL perdidos no redirect | Baixo | `**request.args` propagado no redirect de `/despachos` |

## 10. Confirmação: Banco e Regras de Negócio Não Alterados

**CONFIRMADO**: Nenhuma alteração foi feita em:

- schema.sql
- Tabelas PostgreSQL (movimentacoes, itens_movimentacao, etc.)
- Queries SQL (SELECT, INSERT, UPDATE, DELETE)
- Funções de negócio: baixar_estoque(), notificar_status(), criar_notif(), gerar_qrcode()
- Lógica de aprovação, conferência, estoque, financeiro
- Triggers e views do banco
- Autenticação e permissões (login_required, admin_required, permission_required)

---

*Gerado em: 2026-07-08 — Fase 2 concluída.*
