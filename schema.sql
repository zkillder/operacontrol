-- ═══════════════════════════════════════════════════════════════
--  DespachoControl v4 — Schema PostgreSQL (Supabase)
--  Execute no SQL Editor do Supabase (Settings > SQL Editor)
-- ═══════════════════════════════════════════════════════════════

CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

-- EMPRESAS
CREATE TABLE IF NOT EXISTS empresas (
    id              SERIAL PRIMARY KEY,
    nome            TEXT NOT NULL,
    slug            TEXT NOT NULL UNIQUE,
    plano           TEXT NOT NULL DEFAULT 'basico',
    ativo           BOOLEAN NOT NULL DEFAULT TRUE,
    email_contato   TEXT,
    criado_em       TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

-- CONSULTORES
CREATE TABLE IF NOT EXISTS consultores (
    id          SERIAL PRIMARY KEY,
    empresa_id  INTEGER NOT NULL REFERENCES empresas(id) ON DELETE CASCADE,
    nome        TEXT NOT NULL,
    email       TEXT,
    senha       TEXT NOT NULL,
    is_admin    BOOLEAN NOT NULL DEFAULT FALSE,
    notif_email BOOLEAN NOT NULL DEFAULT FALSE,
    ativo       BOOLEAN NOT NULL DEFAULT TRUE,
    perm_financeiro BOOLEAN NOT NULL DEFAULT FALSE,
    perm_configuracoes BOOLEAN NOT NULL DEFAULT FALSE,
    perm_excluir BOOLEAN NOT NULL DEFAULT FALSE,
    perm_forcar_divergencia BOOLEAN NOT NULL DEFAULT FALSE,
    perm_ver_todos BOOLEAN NOT NULL DEFAULT FALSE,
    criado_em   TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    UNIQUE(nome, empresa_id)
);

-- TIPOS DE MOVIMENTAÇÃO (personalizável por empresa)
CREATE TABLE IF NOT EXISTS tipos_movimentacao (
    id                SERIAL PRIMARY KEY,
    empresa_id        INTEGER NOT NULL REFERENCES empresas(id) ON DELETE CASCADE,
    nome              TEXT NOT NULL,
    codigo            TEXT NOT NULL,
    descricao         TEXT,
    icone             TEXT DEFAULT 'fa-arrow-right-arrow-left',
    cor               TEXT DEFAULT '#2563eb',
    afeta_estoque     BOOLEAN NOT NULL DEFAULT TRUE,
    afeta_financeiro  BOOLEAN NOT NULL DEFAULT TRUE,
    eh_saida          BOOLEAN NOT NULL DEFAULT TRUE,
    requer_aprovacao  BOOLEAN NOT NULL DEFAULT FALSE,
    ativo             BOOLEAN NOT NULL DEFAULT TRUE,
    ordem             INTEGER NOT NULL DEFAULT 0,
    UNIQUE(codigo, empresa_id)
);

-- PRODUTOS
CREATE TABLE IF NOT EXISTS produtos (
    id              SERIAL PRIMARY KEY,
    empresa_id      INTEGER NOT NULL REFERENCES empresas(id) ON DELETE CASCADE,
    codigo_barras   TEXT,
    codigo_produto  TEXT NOT NULL,
    descricao       TEXT NOT NULL,
    unidade         TEXT NOT NULL DEFAULT 'UN',
    preco_venda     NUMERIC(12,2) NOT NULL DEFAULT 0,
    preco_custo     NUMERIC(12,2) NOT NULL DEFAULT 0,
    estoque_atual   INTEGER NOT NULL DEFAULT 0,
    estoque_minimo  INTEGER NOT NULL DEFAULT 0,
    categoria       TEXT,
    ativo           BOOLEAN NOT NULL DEFAULT TRUE,
    criado_em       TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    atualizado_em   TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    UNIQUE(codigo_produto, empresa_id)
);

-- MOVIMENTAÇÕES
CREATE TABLE IF NOT EXISTS movimentacoes (
    id              SERIAL PRIMARY KEY,
    empresa_id      INTEGER NOT NULL REFERENCES empresas(id) ON DELETE CASCADE,
    tipo_id         INTEGER NOT NULL REFERENCES tipos_movimentacao(id),
    numero_doc      TEXT,
    cliente         TEXT,
    consultor       TEXT NOT NULL,
    data            DATE NOT NULL DEFAULT CURRENT_DATE,
    destino         TEXT,
    observacao      TEXT,
    valor_total     NUMERIC(12,2) NOT NULL DEFAULT 0,
    desconto        NUMERIC(12,2) NOT NULL DEFAULT 0,
    valor_final     NUMERIC(12,2) NOT NULL DEFAULT 0,
    status          TEXT NOT NULL DEFAULT 'Aberto',
    arquivado       BOOLEAN NOT NULL DEFAULT FALSE,
    criado_em       TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    finalizado_em   TIMESTAMPTZ,
    estoque_baixado BOOLEAN NOT NULL DEFAULT FALSE,
    qr_token        TEXT UNIQUE DEFAULT gen_random_uuid()::TEXT
);

-- ITENS DA MOVIMENTAÇÃO
CREATE TABLE IF NOT EXISTS itens_movimentacao (
    id              SERIAL PRIMARY KEY,
    movimentacao_id INTEGER NOT NULL REFERENCES movimentacoes(id) ON DELETE CASCADE,
    produto_id      INTEGER REFERENCES produtos(id),
    codigo_barras   TEXT,
    codigo_produto  TEXT NOT NULL,
    descricao       TEXT NOT NULL,
    quantidade      NUMERIC(10,3) NOT NULL DEFAULT 1,
    preco_unitario  NUMERIC(12,2) NOT NULL DEFAULT 0,
    subtotal        NUMERIC(12,2) GENERATED ALWAYS AS (quantidade * preco_unitario) STORED,
    qtd_conferida   NUMERIC(10,3) NOT NULL DEFAULT 0,
    status_item     TEXT NOT NULL DEFAULT 'Pendente'
);

-- LOG DE CONFERÊNCIA
CREATE TABLE IF NOT EXISTS log_conferencia (
    id              SERIAL PRIMARY KEY,
    movimentacao_id INTEGER NOT NULL REFERENCES movimentacoes(id) ON DELETE CASCADE,
    item_id         INTEGER REFERENCES itens_movimentacao(id),
    codigo_barras   TEXT,
    descricao       TEXT,
    quantidade      NUMERIC(10,3) NOT NULL DEFAULT 1,
    tipo_lancamento TEXT NOT NULL DEFAULT 'Scanner',
    consultor       TEXT,
    data_hora       TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

-- HISTÓRICO DE ESTOQUE
CREATE TABLE IF NOT EXISTS historico_estoque (
    id              SERIAL PRIMARY KEY,
    empresa_id      INTEGER NOT NULL REFERENCES empresas(id) ON DELETE CASCADE,
    produto_id      INTEGER NOT NULL REFERENCES produtos(id),
    movimentacao_id INTEGER REFERENCES movimentacoes(id),
    tipo_mov        TEXT NOT NULL,
    quantidade      NUMERIC(10,3) NOT NULL,
    estoque_antes   INTEGER NOT NULL,
    estoque_depois  INTEGER NOT NULL,
    custo_unitario  NUMERIC(12,2),
    observacao      TEXT,
    consultor       TEXT,
    data_hora       TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

-- NOTIFICAÇÕES
CREATE TABLE IF NOT EXISTS notificacoes (
    id          SERIAL PRIMARY KEY,
    empresa_id  INTEGER NOT NULL REFERENCES empresas(id) ON DELETE CASCADE,
    tipo        TEXT NOT NULL,
    mensagem    TEXT NOT NULL,
    lida        BOOLEAN NOT NULL DEFAULT FALSE,
    criado_em   TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

-- ÍNDICES
CREATE INDEX IF NOT EXISTS idx_mov_empresa  ON movimentacoes(empresa_id);
CREATE INDEX IF NOT EXISTS idx_mov_data     ON movimentacoes(data);
CREATE INDEX IF NOT EXISTS idx_mov_status   ON movimentacoes(status);
CREATE INDEX IF NOT EXISTS idx_itens_mov    ON itens_movimentacao(movimentacao_id);
CREATE INDEX IF NOT EXISTS idx_prod_empresa ON produtos(empresa_id);
CREATE INDEX IF NOT EXISTS idx_notif        ON notificacoes(empresa_id, lida);

-- VIEW: ESTOQUE CRÍTICO
CREATE OR REPLACE VIEW vw_estoque_critico AS
SELECT p.empresa_id, p.id, p.codigo_produto, p.descricao,
       p.estoque_atual, p.estoque_minimo, p.preco_venda,
       (p.estoque_atual - p.estoque_minimo) AS diferenca
FROM produtos p
WHERE p.ativo = TRUE AND p.estoque_atual <= p.estoque_minimo
ORDER BY diferenca ASC;

-- FUNÇÃO: REGISTRAR HISTÓRICO E ATUALIZAR ESTOQUE
CREATE OR REPLACE FUNCTION fn_registrar_historico_estoque(
    p_empresa_id    INTEGER,
    p_produto_id    INTEGER,
    p_mov_id        INTEGER,
    p_tipo          TEXT,
    p_quantidade    NUMERIC,
    p_custo         NUMERIC DEFAULT NULL,
    p_obs           TEXT DEFAULT NULL,
    p_consultor     TEXT DEFAULT NULL
) RETURNS VOID AS $$
DECLARE
    v_antes INTEGER;
    v_depois INTEGER;
BEGIN
    SELECT estoque_atual INTO v_antes FROM produtos WHERE id = p_produto_id;
    UPDATE produtos SET estoque_atual = estoque_atual + p_quantidade, atualizado_em = NOW()
    WHERE id = p_produto_id AND empresa_id = p_empresa_id;
    SELECT estoque_atual INTO v_depois FROM produtos WHERE id = p_produto_id;
    INSERT INTO historico_estoque
        (empresa_id, produto_id, movimentacao_id, tipo_mov, quantidade, estoque_antes, estoque_depois, custo_unitario, observacao, consultor)
    VALUES
        (p_empresa_id, p_produto_id, p_mov_id, p_tipo, p_quantidade, v_antes, v_depois, p_custo, p_obs, p_consultor);
END;
$$ LANGUAGE plpgsql;

-- TRIGGER: RECALCULAR TOTAL DA MOVIMENTAÇÃO
CREATE OR REPLACE FUNCTION fn_recalcular_total_mov()
RETURNS TRIGGER AS $$
BEGIN
    UPDATE movimentacoes
    SET valor_total = (SELECT COALESCE(SUM(subtotal),0) FROM itens_movimentacao WHERE movimentacao_id = COALESCE(NEW.movimentacao_id, OLD.movimentacao_id)),
        valor_final = (SELECT COALESCE(SUM(subtotal),0) FROM itens_movimentacao WHERE movimentacao_id = COALESCE(NEW.movimentacao_id, OLD.movimentacao_id))
                    - desconto
    WHERE id = COALESCE(NEW.movimentacao_id, OLD.movimentacao_id);
    RETURN COALESCE(NEW, OLD);
END;
$$ LANGUAGE plpgsql;

DROP TRIGGER IF EXISTS trg_recalcular_total ON itens_movimentacao;
CREATE TRIGGER trg_recalcular_total
AFTER INSERT OR UPDATE OR DELETE ON itens_movimentacao
FOR EACH ROW EXECUTE FUNCTION fn_recalcular_total_mov();

-- ─── DADOS INICIAIS ───────────────────────────────────────────

INSERT INTO empresas (nome, slug, plano)
VALUES ('Empresa Padrão', 'default', 'pro')
ON CONFLICT (slug) DO NOTHING;

INSERT INTO tipos_movimentacao (empresa_id, nome, codigo, descricao, icone, cor, afeta_estoque, afeta_financeiro, eh_saida, ordem)
VALUES
  (1,'Despacho',             'DESPACHO',       'Pedido enviado por transportadora', 'fa-truck',              '#2563eb',TRUE,TRUE,TRUE,1),
  (1,'Venda Balcão',         'VENDA_BALCAO',   'Venda direta no balcão',            'fa-cash-register',      '#10b981',TRUE,TRUE,TRUE,2),
  (1,'Requisição Oficina',   'REQ_OFICINA',    'Peças para uso na oficina interna', 'fa-wrench',             '#f59e0b',TRUE,FALSE,TRUE,3),
  (1,'Cortesia',             'CORTESIA',       'Item fornecido gratuitamente',      'fa-gift',               '#8b5cf6',TRUE,FALSE,TRUE,4),
  (1,'Transferência Matrix', 'TRANSF_MATRIX',  'Transferência para filial/matriz',  'fa-building-columns',   '#06b6d4',TRUE,FALSE,TRUE,5),
  (1,'Regularização Estoque','REG_ESTOQUE',    'Ajuste de inventário',              'fa-sliders',            '#64748b',TRUE,FALSE,FALSE,6),
  (1,'Devolução',            'DEVOLUCAO',      'Produto devolvido pelo cliente',    'fa-rotate-left',        '#ef4444',TRUE,TRUE,FALSE,7),
  (1,'Entrada Compra',       'ENTRADA_COMPRA', 'Entrada de mercadoria via compra',  'fa-boxes-stacking',     '#0ea5e9',TRUE,FALSE,FALSE,8)
ON CONFLICT (codigo, empresa_id) DO NOTHING;

-- Admin padrão (senha: admin123) — TROQUE APÓS PRIMEIRO LOGIN
-- Para gerar hash: python -c "from werkzeug.security import generate_password_hash; print(generate_password_hash('admin123'))"
-- Insira manualmente após gerar o hash, pois bcrypt varia a cada execução.
-- Exemplo (não use em produção — gere o seu):
INSERT INTO consultores (empresa_id, nome, senha, is_admin)
VALUES (1, 'Admin', 'pbkdf2:sha256:600000$placeholder$hash_gerado_pelo_flask', TRUE)
ON CONFLICT (nome, empresa_id) DO NOTHING;
