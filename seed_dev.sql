-- ═══════════════════════════════════════════════════════════════
--  DespachoControl — Seed de Desenvolvimento Local
--  ⚠️  APENAS PARA DESENVOLVIMENTO LOCAL — NÃO USE EM PRODUÇÃO!
--
--  Senhas geradas com werkzeug.security.generate_password_hash
--  conforme o sistema utiliza (check_password_hash na rota /login).
--
--  Usuários:
--    Admin        → admin123
--    João Silva   → joao123
--    Maria Santos → maria123
--
--  Como rodar no Docker:
--    docker exec -i despachocontrol-db psql -U postgres -d despacho < seed_dev.sql
-- ═══════════════════════════════════════════════════════════════

BEGIN;

-- ─── 1. EMPRESA PADRÃO ──────────────────────────────────────────
INSERT INTO empresas (id, nome, slug, plano, ativo, email_contato)
VALUES (1, 'Empresa Padrão', 'default', 'pro', TRUE, 'dev@localhost')
ON CONFLICT (slug) DO UPDATE SET ativo = TRUE;

-- Garantir que a sequência esteja sincronizada
SELECT setval('empresas_id_seq', (SELECT COALESCE(MAX(id),0) FROM empresas));


-- ─── 2. TIPOS DE MOVIMENTAÇÃO PADRÃO ────────────────────────────
INSERT INTO tipos_movimentacao (empresa_id, nome, codigo, descricao, icone, cor, afeta_estoque, afeta_financeiro, eh_saida, requer_aprovacao, ordem)
VALUES
  (1, 'Despacho',             'DESPACHO',       'Pedido enviado por transportadora',   'fa-truck',            '#2563eb', TRUE,  TRUE,  TRUE,  FALSE, 1),
  (1, 'Venda Balcão',         'VENDA_BALCAO',   'Venda direta no balcão',              'fa-cash-register',    '#10b981', TRUE,  TRUE,  TRUE,  FALSE, 2),
  (1, 'Requisição Oficina',   'REQ_OFICINA',    'Peças para uso na oficina interna',   'fa-wrench',           '#f59e0b', TRUE,  FALSE, TRUE,  FALSE, 3),
  (1, 'Cortesia',             'CORTESIA',       'Item fornecido gratuitamente',        'fa-gift',             '#8b5cf6', TRUE,  FALSE, TRUE,  FALSE, 4),
  (1, 'Transferência Matrix', 'TRANSF_MATRIX',  'Transferência para filial/matriz',    'fa-building-columns', '#06b6d4', TRUE,  FALSE, TRUE,  FALSE, 5),
  (1, 'Regularização Estoque','REG_ESTOQUE',    'Ajuste de inventário',                'fa-sliders',          '#64748b', TRUE,  FALSE, FALSE, FALSE, 6),
  (1, 'Devolução',            'DEVOLUCAO',      'Produto devolvido pelo cliente',      'fa-rotate-left',      '#ef4444', TRUE,  TRUE,  FALSE, FALSE, 7),
  (1, 'Entrada Compra',       'ENTRADA_COMPRA', 'Entrada de mercadoria via compra',    'fa-boxes-stacking',   '#0ea5e9', TRUE,  FALSE, FALSE, FALSE, 8)
ON CONFLICT (codigo, empresa_id) DO NOTHING;


-- ─── 3. CONSULTORES (ADMIN + OPERADORES) ────────────────────────
--  Hashes gerados via: python -c "from werkzeug.security import generate_password_hash; print(generate_password_hash('...'))"

-- Admin (admin123) — todas as permissões
INSERT INTO consultores (empresa_id, nome, email, senha, is_admin, perm_financeiro, perm_configuracoes, perm_excluir, perm_forcar_divergencia, perm_ver_todos, ativo)
VALUES (
  1, 'Admin', 'admin@localhost',
  'scrypt:32768:8:1$vo7GGGklxxazT17t$d6f5d65628fcc1f0787087351491627e3fc11330f595d5598a23ffc2f1f481cac34d10f85750c65ea30e99807e66483b87c77f4b3be06e1d71a960df39ef64cf',
  TRUE, TRUE, TRUE, TRUE, TRUE, TRUE, TRUE
)
ON CONFLICT (nome, empresa_id) DO UPDATE SET
  senha = EXCLUDED.senha,
  is_admin = TRUE,
  ativo = TRUE;

-- João Silva (joao123) — consultor padrão com permissão financeira
INSERT INTO consultores (empresa_id, nome, email, senha, is_admin, perm_financeiro, perm_configuracoes, perm_excluir, perm_forcar_divergencia, perm_ver_todos, ativo)
VALUES (
  1, 'João Silva', 'joao@localhost',
  'scrypt:32768:8:1$CzybJ07UKQzd744t$520bd022b5c8016cb9f45ab81077abb46ef05fdf34af85520122396b705d71adcf3d30e9a14f9ab4d7bc72c6c2d92f4cb3b4ba521c3da63046bfba1c3ba63f1f',
  FALSE, TRUE, FALSE, FALSE, FALSE, FALSE, TRUE
)
ON CONFLICT (nome, empresa_id) DO UPDATE SET
  senha = EXCLUDED.senha,
  ativo = TRUE;

-- Maria Santos (maria123) — consultor padrão sem permissões extras
INSERT INTO consultores (empresa_id, nome, email, senha, is_admin, perm_financeiro, perm_configuracoes, perm_excluir, perm_forcar_divergencia, perm_ver_todos, ativo)
VALUES (
  1, 'Maria Santos', 'maria@localhost',
  'scrypt:32768:8:1$gE5ZOuoc7vJFlIcY$a70a19e8634f423fa77ed0e637bc69d9713cebaafe6be258f38c74b8d18db131f79667f4c37bc17ad8f628bff3df61a3b52cb4bd6e39105ea62796f7be99a719',
  FALSE, FALSE, FALSE, FALSE, FALSE, FALSE, TRUE
)
ON CONFLICT (nome, empresa_id) DO UPDATE SET
  senha = EXCLUDED.senha,
  ativo = TRUE;


-- ─── 4. PRODUTOS DE TESTE ───────────────────────────────────────
INSERT INTO produtos (empresa_id, codigo_barras, codigo_produto, descricao, unidade, preco_venda, preco_custo, estoque_atual, estoque_minimo, categoria, ativo)
VALUES
  (1, '7891234560011', 'FILT-OLEO-001',  'Filtro de Óleo Motor',          'UN', 45.90,  22.00, 120, 20, 'Filtros',       TRUE),
  (1, '7891234560028', 'FILT-AR-002',    'Filtro de Ar',                  'UN', 38.50,  15.00,  85, 15, 'Filtros',       TRUE),
  (1, '7891234560035', 'PAST-FREIO-003', 'Pastilha de Freio Dianteira',   'JG', 89.90,  42.00,  60, 10, 'Freios',        TRUE),
  (1, '7891234560042', 'DISCO-FR-004',   'Disco de Freio Ventilado',      'UN', 175.00, 90.00,  30,  5, 'Freios',        TRUE),
  (1, '7891234560059', 'OLEO-5W30-005',  'Óleo Motor 5W30 Sintético 1L', 'UN', 42.00,  28.00, 200, 50, 'Lubrificantes', TRUE),
  (1, '7891234560066', 'CORR-DENT-006',  'Correia Dentada',               'UN', 65.00,  30.00,  45, 10, 'Correias',      TRUE),
  (1, '7891234560073', 'VELA-IGN-007',   'Vela de Ignição Iridium',       'UN', 55.00,  25.00,  90, 20, 'Ignição',       TRUE),
  (1, '7891234560080', 'AMORT-DT-008',   'Amortecedor Dianteiro',         'UN', 250.00, 140.00, 15,  4, 'Suspensão',     TRUE),
  -- Produto com estoque crítico (estoque_atual <= estoque_minimo) para testar alertas
  (1, '7891234560097', 'LAMP-FAR-009',   'Lâmpada Farol H7',             'UN', 35.00,  12.00,   3, 10, 'Elétrica',      TRUE),
  (1, '7891234560103', 'BAT-60AH-010',   'Bateria 60Ah',                  'UN', 420.00, 280.00,  2,  5, 'Elétrica',      TRUE)
ON CONFLICT (codigo_produto, empresa_id) DO NOTHING;


-- ─── 5. MOVIMENTAÇÃO DE EXEMPLO (para o dashboard não ficar vazio) ──
-- Insere uma movimentação de Venda Balcão finalizada hoje
INSERT INTO movimentacoes (empresa_id, tipo_id, numero_doc, cliente, consultor, data, destino, observacao, valor_total, desconto, valor_final, status, arquivado, estoque_baixado)
VALUES (
  1,
  (SELECT id FROM tipos_movimentacao WHERE codigo = 'VENDA_BALCAO' AND empresa_id = 1 LIMIT 1),
  'NF-DEV-0001',
  'Cliente Teste Ltda',
  'Admin',
  CURRENT_DATE,
  'Balcão',
  'Movimentação de teste — seed de desenvolvimento',
  134.40,
  0.00,
  134.40,
  'Finalizado',
  FALSE,
  FALSE
);

-- Itens da movimentação de exemplo
INSERT INTO itens_movimentacao (movimentacao_id, produto_id, codigo_barras, codigo_produto, descricao, quantidade, preco_unitario, qtd_conferida, status_item)
VALUES
  (
    (SELECT id FROM movimentacoes WHERE numero_doc = 'NF-DEV-0001' AND empresa_id = 1 LIMIT 1),
    (SELECT id FROM produtos WHERE codigo_produto = 'FILT-OLEO-001' AND empresa_id = 1),
    '7891234560011', 'FILT-OLEO-001', 'Filtro de Óleo Motor',
    2, 45.90, 2, 'Conferido'
  ),
  (
    (SELECT id FROM movimentacoes WHERE numero_doc = 'NF-DEV-0001' AND empresa_id = 1 LIMIT 1),
    (SELECT id FROM produtos WHERE codigo_produto = 'OLEO-5W30-005' AND empresa_id = 1),
    '7891234560059', 'OLEO-5W30-005', 'Óleo Motor 5W30 Sintético 1L',
    1, 42.00, 1, 'Conferido'
  );

-- Uma movimentação aberta (Despacho) para testar lista de pendentes
INSERT INTO movimentacoes (empresa_id, tipo_id, numero_doc, cliente, consultor, data, destino, observacao, valor_total, desconto, valor_final, status, arquivado, estoque_baixado)
VALUES (
  1,
  (SELECT id FROM tipos_movimentacao WHERE codigo = 'DESPACHO' AND empresa_id = 1 LIMIT 1),
  'NF-DEV-0002',
  'Distribuidora ABC',
  'João Silva',
  CURRENT_DATE,
  'Transportadora XYZ',
  'Despacho pendente — seed de desenvolvimento',
  250.00,
  0.00,
  250.00,
  'Aberto',
  FALSE,
  FALSE
);

INSERT INTO itens_movimentacao (movimentacao_id, produto_id, codigo_barras, codigo_produto, descricao, quantidade, preco_unitario, qtd_conferida, status_item)
VALUES
  (
    (SELECT id FROM movimentacoes WHERE numero_doc = 'NF-DEV-0002' AND empresa_id = 1 LIMIT 1),
    (SELECT id FROM produtos WHERE codigo_produto = 'AMORT-DT-008' AND empresa_id = 1),
    '7891234560080', 'AMORT-DT-008', 'Amortecedor Dianteiro',
    1, 250.00, 0, 'Pendente'
  );


-- ─── 6. NOTIFICAÇÃO DE BOAS-VINDAS ──────────────────────────────
INSERT INTO notificacoes (empresa_id, tipo, mensagem)
VALUES (1, 'info', '🎉 Ambiente de desenvolvimento configurado com sucesso! Dados de teste carregados.');


COMMIT;

-- ═══════════════════════════════════════════════════════════════
--  ✅  Seed aplicado com sucesso!
--
--  Logins disponíveis (empresa: default):
--    Admin        / admin123   (administrador, todas as permissões)
--    João Silva   / joao123    (consultor, permissão financeira)
--    Maria Santos / maria123   (consultor, sem permissões extras)
--
--  ⚠️  TROQUE TODAS AS SENHAS ANTES DE USAR EM PRODUÇÃO!
-- ═══════════════════════════════════════════════════════════════
