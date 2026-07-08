import os, qrcode, openpyxl, secrets, base64, io, smtplib
from datetime import datetime, date, timedelta
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from functools import wraps

from flask import (
    Flask,
    render_template,
    request,
    redirect,
    url_for,
    flash,
    session,
    send_from_directory,
    jsonify,
    send_file,
    g,
)
from werkzeug.security import generate_password_hash, check_password_hash
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.lib import colors
from reportlab.lib.units import cm
import psycopg2, psycopg2.extras
from psycopg2 import pool as pg_pool
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY") or secrets.token_hex(32)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
QR_DIR = os.path.join(BASE_DIR, "static", "qrcodes")
os.makedirs(QR_DIR, exist_ok=True)

_pool = None


def get_pool():
    global _pool
    if _pool is None or _pool.closed:
        _pool = pg_pool.ThreadedConnectionPool(
            minconn=1,
            maxconn=10,
            dsn=os.environ["DATABASE_URL"],
            cursor_factory=psycopg2.extras.RealDictCursor,
        )
    return _pool


MAIL_SERVER = os.environ.get("MAIL_SERVER", "smtp.gmail.com")
MAIL_PORT = int(os.environ.get("MAIL_PORT", 587))
MAIL_USER = os.environ.get("MAIL_USER", "")
MAIL_PASSWORD = os.environ.get("MAIL_PASSWORD", "")
MAIL_FROM = os.environ.get("MAIL_FROM", MAIL_USER)


_migrations_run = False

def run_migrations():
    global _migrations_run
    if _migrations_run:
        return
    try:
        conn = get_pool().getconn()
        conn.cursor_factory = psycopg2.extras.RealDictCursor
        with conn.cursor() as cur:
            cur.execute("ALTER TABLE movimentacoes ADD COLUMN IF NOT EXISTS entrega_latitude NUMERIC(10,8)")
            cur.execute("ALTER TABLE movimentacoes ADD COLUMN IF NOT EXISTS entrega_longitude NUMERIC(11,8)")
            cur.execute("ALTER TABLE movimentacoes ADD COLUMN IF NOT EXISTS entrega_assinatura TEXT")
            cur.execute("ALTER TABLE movimentacoes ADD COLUMN IF NOT EXISTS entrega_recebedor TEXT")
            cur.execute("ALTER TABLE movimentacoes ADD COLUMN IF NOT EXISTS estoque_baixado BOOLEAN DEFAULT FALSE")
        conn.commit()
        _migrations_run = True
        print("Migrações de colunas de entrega executadas com sucesso.")
    except Exception as e:
        print("Erro ao executar migrações de colunas:", e)
        try:
            conn.rollback()
        except:
            pass
    finally:
        try:
            get_pool().putconn(conn)
        except Exception:
            try:
                conn.close()
            except Exception:
                pass

def get_db():
    if 'db' not in g:
        g.db = get_pool().getconn()
        g.db.cursor_factory = psycopg2.extras.RealDictCursor
    
    global _migrations_run
    if not _migrations_run:
        run_migrations()
        
    return g.db


@app.teardown_appcontext
def teardown_db(exception):
    db = g.pop('db', None)
    if db is not None:
        try:
            get_pool().putconn(db)
        except Exception:
            try:
                db.close()
            except Exception:
                pass


def close_db(conn=None):
    # Tornando close_db um no-op para evitar quebras em chamadas antigas.
    # O encerramento real e retorno ao pool é gerenciado pelo teardown_db.
    pass


def q(conn, sql, params=(), one=False):
    with conn.cursor() as cur:
        cur.execute(sql, params)
        if one:
            return cur.fetchone()
        try:
            return cur.fetchall()
        except:
            return []


def qret(conn, sql, params=()):
    with conn.cursor() as cur:
        cur.execute(sql, params)
        return cur.fetchone()


def login_required(f):
    @wraps(f)
    def d(*a, **kw):
        if "consultor" not in session:
            return redirect(url_for("login"))
        return f(*a, **kw)

    return d


def admin_required(f):
    @wraps(f)
    def d(*a, **kw):
        if "consultor" not in session:
            return redirect(url_for("login"))
        if not session.get("is_admin"):
            flash("Acesso restrito ao administrador.", "danger")
            return redirect(url_for("index"))
        return f(*a, **kw)

    return d


def permission_required(perm):
    def decorator(f):
        @wraps(f)
        def d(*a, **kw):
            if "consultor" not in session:
                return redirect(url_for("login"))
            if not session.get(perm) and not session.get("is_admin"):
                flash("Acesso restrito. Permissão insuficiente.", "danger")
                return redirect(url_for("index"))
            return f(*a, **kw)
        return d
    return decorator


def get_eid():
    return session.get("empresa_id", 1)


@app.context_processor
def inject_globals():
    notif_count = 0
    if "empresa_id" in session:
        try:
            conn = get_db()
            r = q(
                conn,
                "SELECT COUNT(*) AS c FROM notificacoes WHERE empresa_id=%s AND lida=FALSE",
                (get_eid(),),
                one=True,
            )
            notif_count = r["c"] if r else 0
            close_db(conn)
        except:
            pass
    return {
        "hoje": date.today().isoformat(),
        "session": session,
        "now": datetime.now().strftime("%d/%m/%Y"),
        "notif_count": notif_count,
    }


def gerar_qrcode(mov_id, token, base_url):
    img = qrcode.make(f"{base_url.rstrip('/')}/confirmar/{token}")
    img.save(os.path.join(QR_DIR, f"qr_{mov_id}.png"))


def qr_b64(mov_id):
    p = os.path.join(QR_DIR, f"qr_{mov_id}.png")
    if not os.path.exists(p):
        return ""
    with open(p, "rb") as f:
        return base64.b64encode(f.read()).decode()


def criar_notif(conn, eid, tipo, msg):
    try:
        q(
            conn,
            "INSERT INTO notificacoes (empresa_id,tipo,mensagem) VALUES (%s,%s,%s)",
            (eid, tipo, msg),
        )
    except:
        pass


def notificar_status(conn, mov, novo):
    e = {
        "Finalizado": "✅",
        "Cancelado": "❌",
        "Em Conferência": "🔍",
        "Conferido": "📦",
    }.get(novo, "📋")
    criar_notif(
        conn,
        mov["empresa_id"],
        "status",
        f"{e} Mov. #{mov['id']} ({mov.get('tipo_nome','')}) → {novo} — {mov.get('cliente','')}",
    )


def baixar_estoque(conn, mov_id, eid, consultor):
    mov = q(
        conn,
        """SELECT m.*, tm.afeta_estoque, tm.eh_saida, tm.codigo AS tipo_codigo
        FROM movimentacoes m JOIN tipos_movimentacao tm ON tm.id=m.tipo_id
        WHERE m.id=%s AND m.empresa_id=%s""",
        (mov_id, eid),
        one=True,
    )
    if not mov or not mov["afeta_estoque"] or mov.get("estoque_baixado"):
        return
    itens = q(
        conn,
        "SELECT * FROM itens_movimentacao WHERE movimentacao_id=%s AND produto_id IS NOT NULL",
        (mov_id,),
    )
    sinal = -1 if mov["eh_saida"] else 1
    for item in itens:
        delta = sinal * float(item["quantidade"])
        q(
            conn,
            "SELECT fn_registrar_historico_estoque(%s,%s,%s,%s,%s,%s,%s,%s)",
            (
                eid,
                item["produto_id"],
                mov_id,
                mov["tipo_codigo"],
                delta,
                float(item["preco_unitario"]),
                f"Movimentação #{mov_id}",
                consultor,
            ),
        )
    q(
        conn,
        "UPDATE movimentacoes SET estoque_baixado=TRUE WHERE id=%s",
        (mov_id,),
    )


@app.route("/login", methods=["GET", "POST"])
def login():
    slug = request.args.get("empresa", "default")
    if request.method == "POST":
        nome = request.form.get("nome", "").strip()
        senha = request.form.get("senha", "").strip()
        slug = request.form.get("empresa_slug", "default").strip()
        try:
            conn = get_db()
            emp = q(
                conn,
                "SELECT * FROM empresas WHERE slug=%s AND ativo=TRUE",
                (slug,),
                one=True,
            )
            if not emp:
                flash("Empresa não encontrada.", "danger")
            else:
                user = q(
                    conn,
                    "SELECT * FROM consultores WHERE nome=%s AND empresa_id=%s AND ativo=TRUE",
                    (nome, emp["id"]),
                    one=True,
                )
                if user and check_password_hash(user["senha"], senha):
                    session.update(
                        {
                            "consultor": user["nome"],
                            "is_admin": bool(user["is_admin"]),
                            "empresa_id": emp["id"],
                            "empresa_nome": emp["nome"],
                            "empresa_slug": emp["slug"],
                            "plano": emp["plano"],
                            "perm_financeiro": bool(user.get("perm_financeiro")) or bool(user["is_admin"]),
                            "perm_configuracoes": bool(user.get("perm_configuracoes")) or bool(user["is_admin"]),
                            "perm_excluir": bool(user.get("perm_excluir")) or bool(user["is_admin"]),
                            "perm_forcar_divergencia": bool(user.get("perm_forcar_divergencia")) or bool(user["is_admin"]),
                            "perm_ver_todos": bool(user.get("perm_ver_todos")) or bool(user["is_admin"]),
                        }
                    )
                    flash(f'Bem-vindo, {user["nome"]}!', "success")
                    close_db(conn)
                    return redirect(url_for("index"))
                flash("Nome ou senha incorretos.", "danger")
            close_db(conn)
        except Exception as e:
            flash(f"Erro de conexão: {e}", "danger")
    try:
        conn2 = get_db()
        empresa = q(conn2, "SELECT * FROM empresas WHERE slug=%s", (slug,), one=True)
        close_db(conn2)
    except:
        empresa = None
    return render_template("login.html", empresa=empresa, slug=slug)


@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))


@app.route("/")
@login_required
def index():
    eid = get_eid()
    hoje = date.today().isoformat()
    hoje_obj = date.today()
    inicio_mes = hoje_obj.replace(day=1).isoformat()
    fim_mes = (
        (hoje_obj.replace(day=28) + timedelta(days=4)).replace(day=1)
        - timedelta(days=1)
    ).isoformat()
    inicio_ano = hoje_obj.replace(month=1, day=1).isoformat()
    fim_ano = hoje_obj.replace(month=12, day=31).isoformat()
    conn = get_db()
    stats = None
    chart_7d = []
    fin_mes = []
    alertas = []

    if session.get("perm_financeiro") or session.get("is_admin"):

        def cnt(st):
            return q(
                conn,
                "SELECT COUNT(*) AS c FROM movimentacoes WHERE empresa_id=%s AND status=%s AND arquivado=FALSE",
                (eid, st),
                one=True,
            )["c"]

        def fat(d_ini, d_fim):
            r = q(
                conn,
                """SELECT COALESCE(SUM(m.valor_final),0) AS t FROM movimentacoes m
                JOIN tipos_movimentacao tm ON tm.id=m.tipo_id
                WHERE m.empresa_id=%s AND m.data BETWEEN %s AND %s AND m.status!='Cancelado'
                  AND m.arquivado=FALSE AND tm.afeta_financeiro=TRUE AND tm.eh_saida=TRUE""",
                (eid, d_ini, d_fim),
                one=True,
            )
            return float(r["t"]) if r else 0.0

        stats = {
            "hoje": q(
                conn,
                "SELECT COUNT(*) AS c FROM movimentacoes WHERE empresa_id=%s AND data=%s AND arquivado=FALSE",
                (eid, hoje),
                one=True,
            )["c"],
            "aberto": cnt("Aberto"),
            "conferencia": cnt("Em Conferência"),
            "conferido": cnt("Conferido"),
            "finalizado": cnt("Finalizado"),
            "fat_hoje": fat(hoje, hoje),
            "fat_mes": fat(inicio_mes, fim_mes),
            "fat_ano": fat(inicio_ano, fim_ano),
        }
        for i in range(6, -1, -1):
            d = (date.today() - timedelta(days=i)).isoformat()
            r = q(
                conn,
                """SELECT COUNT(*) AS qtd,
                COALESCE(SUM(CASE WHEN tm.afeta_financeiro AND tm.eh_saida THEN m.valor_final ELSE 0 END),0) AS fat
                FROM movimentacoes m JOIN tipos_movimentacao tm ON tm.id=m.tipo_id
                WHERE m.empresa_id=%s AND m.data=%s AND m.status!='Cancelado' AND m.arquivado=FALSE """,
                (eid, d),
                one=True,
            )
            chart_7d.append(
                {"dia": d[8:10] + "/" + d[5:7], "qtd": r["qtd"], "fat": float(r["fat"])}
            )
        fin_mes = q(
            conn,
            """SELECT tm.nome, tm.cor, tm.icone, COUNT(m.id) AS qtd,
               COALESCE(SUM(m.valor_final),0) AS total
            FROM movimentacoes m JOIN tipos_movimentacao tm ON tm.id=m.tipo_id
            WHERE m.empresa_id=%s AND m.data BETWEEN %s AND %s AND m.status!='Cancelado' AND m.arquivado=FALSE
            GROUP BY tm.nome, tm.cor, tm.icone ORDER BY total DESC""",
            (eid, inicio_mes, fim_mes),
        )
        alertas = q(
            conn, "SELECT * FROM vw_estoque_critico WHERE empresa_id=%s LIMIT 5", (eid,)
        )

    recentes = q(
        conn,
        """SELECT m.*, tm.nome AS tipo_nome, tm.icone, tm.cor
        FROM movimentacoes m JOIN tipos_movimentacao tm ON tm.id=m.tipo_id
        WHERE m.empresa_id=%s AND m.arquivado=FALSE
        ORDER BY m.id DESC LIMIT 8""",
        (eid,),
    )
    close_db(conn)
    return render_template(
        "index.html",
        stats=stats,
        chart_7d=chart_7d,
        fin_mes=fin_mes,
        alertas=alertas,
        recentes=recentes,
    )


@app.route("/api/financeiro")
@permission_required("perm_financeiro")
def api_financeiro():
    eid = get_eid()
    modo = request.args.get("modo", "mes")
    ref = request.args.get("ref", date.today().isoformat())
    conn = get_db()
    ref_d = date.fromisoformat(ref)
    if modo == "dia":
        inicio = fim = ref_d.isoformat()
    elif modo == "mes":
        inicio = ref_d.replace(day=1).isoformat()
        fim = (
            (ref_d.replace(day=28) + timedelta(days=4)).replace(day=1)
            - timedelta(days=1)
        ).isoformat()
    else:
        inicio = ref_d.replace(month=1, day=1).isoformat()
        fim = ref_d.replace(month=12, day=31).isoformat()
    serie = q(
        conn,
        """SELECT m.data::TEXT AS data,
        COALESCE(SUM(CASE WHEN tm.afeta_financeiro AND tm.eh_saida THEN m.valor_final ELSE 0 END),0) AS faturamento,
        COUNT(m.id) AS qtd_movs
        FROM movimentacoes m JOIN tipos_movimentacao tm ON tm.id=m.tipo_id
        WHERE m.empresa_id=%s AND m.data BETWEEN %s AND %s AND m.status!='Cancelado' AND m.arquivado=FALSE
        GROUP BY m.data ORDER BY m.data""",
        (eid, inicio, fim),
    )
    por_tipo = q(
        conn,
        """SELECT tm.nome, tm.codigo, tm.cor, tm.afeta_financeiro, tm.eh_saida,
        COUNT(m.id) AS qtd, COALESCE(SUM(m.valor_final),0) AS total, COALESCE(SUM(m.desconto),0) AS desconto
        FROM movimentacoes m JOIN tipos_movimentacao tm ON tm.id=m.tipo_id
        WHERE m.empresa_id=%s AND m.data BETWEEN %s AND %s AND m.status!='Cancelado' AND m.arquivado=FALSE
        GROUP BY tm.nome, tm.codigo, tm.cor, tm.afeta_financeiro, tm.eh_saida ORDER BY total DESC""",
        (eid, inicio, fim),
    )
    totais = q(
        conn,
        """SELECT
        COALESCE(SUM(CASE WHEN tm.afeta_financeiro AND tm.eh_saida THEN m.valor_final ELSE 0 END),0) AS faturamento,
        COALESCE(SUM(CASE WHEN NOT tm.afeta_financeiro AND tm.eh_saida THEN m.valor_final ELSE 0 END),0) AS sem_financeiro,
        COALESCE(SUM(m.desconto),0) AS descontos, COUNT(DISTINCT m.cliente) AS clientes, COUNT(m.id) AS total_movs
        FROM movimentacoes m JOIN tipos_movimentacao tm ON tm.id=m.tipo_id
        WHERE m.empresa_id=%s AND m.data BETWEEN %s AND %s AND m.status!='Cancelado' AND m.arquivado=FALSE""",
        (eid, inicio, fim),
        one=True,
    )
    top_cli = q(
        conn,
        """SELECT m.cliente, COUNT(m.id) AS qtd, COALESCE(SUM(m.valor_final),0) AS total
        FROM movimentacoes m JOIN tipos_movimentacao tm ON tm.id=m.tipo_id
        WHERE m.empresa_id=%s AND m.data BETWEEN %s AND %s AND m.status!='Cancelado'
          AND tm.afeta_financeiro=TRUE AND tm.eh_saida=TRUE AND m.cliente IS NOT NULL AND m.cliente!=''
        GROUP BY m.cliente ORDER BY total DESC LIMIT 8""",
        (eid, inicio, fim),
    )
    close_db(conn)
    return jsonify(
        {
            "serie": [dict(r) for r in serie],
            "por_tipo": [dict(r) for r in por_tipo],
            "totais": dict(totais) if totais else {},
            "top_clientes": [dict(r) for r in top_cli],
            "periodo": {"inicio": inicio, "fim": fim, "modo": modo},
        }
    )


@app.route("/financeiro")
@permission_required("perm_financeiro")
def financeiro():
    return render_template("financeiro.html")


@app.route("/dashboard")
@permission_required("perm_financeiro")
def dashboard():
    eid = get_eid()
    inicio = request.args.get("inicio", date.today().isoformat())
    fim = request.args.get("fim", date.today().isoformat())
    conn = get_db()
    totais = q(
        conn,
        """SELECT COUNT(m.id) AS total_movs,
        COALESCE(SUM(im.total_itens),0) AS total_itens,
        COALESCE(SUM(im.total_conferidos),0) AS total_conferidos,
        COALESCE(SUM(CASE WHEN tm.afeta_financeiro AND tm.eh_saida THEN m.valor_final ELSE 0 END),0) AS faturamento,
        COALESCE(SUM(CASE WHEN NOT tm.afeta_financeiro AND tm.eh_saida THEN m.valor_final ELSE 0 END),0) AS sem_financeiro,
        COUNT(DISTINCT m.consultor) AS total_consultores
        FROM movimentacoes m
        JOIN tipos_movimentacao tm ON tm.id = m.tipo_id
        LEFT JOIN (
            SELECT movimentacao_id, 
                   SUM(quantidade) AS total_itens, 
                   SUM(qtd_conferida) AS total_conferidos
            FROM itens_movimentacao
            GROUP BY movimentacao_id
        ) im ON im.movimentacao_id = m.id
        WHERE m.empresa_id=%s AND m.data BETWEEN %s AND %s AND m.status != 'Cancelado' AND m.arquivado=FALSE""",
        (eid, inicio, fim),
        one=True,
    )
    por_dia_raw = q(
        conn,
        """SELECT m.data::TEXT AS dia, COUNT(DISTINCT m.id) AS qtd,
        COALESCE(SUM(CASE WHEN tm.afeta_financeiro AND tm.eh_saida THEN m.valor_final ELSE 0 END),0) AS fat
        FROM movimentacoes m JOIN tipos_movimentacao tm ON tm.id=m.tipo_id
        WHERE m.empresa_id=%s AND m.data BETWEEN %s AND %s AND m.status != 'Cancelado'
        GROUP BY m.data ORDER BY m.data""",
        (eid, inicio, fim),
    )
    por_dia = [
        {
            "dia": r["dia"][8:10] + "/" + r["dia"][5:7],
            "qtd": r["qtd"],
            "fat": float(r["fat"]),
        }
        for r in por_dia_raw
    ]
    por_tipo = q(
        conn,
        """SELECT tm.nome, tm.cor, tm.icone, tm.afeta_financeiro, tm.eh_saida,
        COUNT(m.id) AS qtd, 
        COALESCE(SUM(im.total_itens),0) AS total_itens, 
        COALESCE(SUM(m.valor_final),0) AS total_valor
        FROM movimentacoes m 
        JOIN tipos_movimentacao tm ON tm.id=m.tipo_id
        LEFT JOIN (
            SELECT movimentacao_id, SUM(quantidade) AS total_itens
            FROM itens_movimentacao
            GROUP BY movimentacao_id
        ) im ON im.movimentacao_id=m.id
        WHERE m.empresa_id=%s AND m.data BETWEEN %s AND %s AND m.status != 'Cancelado' AND m.arquivado=FALSE
        GROUP BY tm.nome, tm.cor, tm.icone, tm.afeta_financeiro, tm.eh_saida ORDER BY qtd DESC""",
        (eid, inicio, fim),
    )
    por_consultor = q(
        conn,
        """SELECT m.consultor, COUNT(m.id) AS total_movs,
        COALESCE(SUM(im.total_itens),0) AS total_itens
        FROM movimentacoes m 
        LEFT JOIN (
            SELECT movimentacao_id, SUM(quantidade) AS total_itens
            FROM itens_movimentacao
            GROUP BY movimentacao_id
        ) im ON im.movimentacao_id=m.id
        WHERE m.empresa_id=%s AND m.data BETWEEN %s AND %s AND m.status != 'Cancelado' AND m.arquivado=FALSE
        GROUP BY m.consultor ORDER BY total_movs DESC LIMIT 10""",
        (eid, inicio, fim),
    )
    por_status = q(
        conn,
        """SELECT status, COUNT(*) AS qtd FROM movimentacoes
        WHERE empresa_id=%s AND data BETWEEN %s AND %s AND arquivado=FALSE
        GROUP BY status ORDER BY qtd DESC""",
        (eid, inicio, fim),
    )
    close_db(conn)
    return render_template(
        "dashboard.html",
        totais=totais or {},
        por_dia=por_dia,
        por_tipo=[dict(r) for r in por_tipo],
        por_consultor=por_consultor,
        por_status=[dict(r) for r in por_status],
        inicio=inicio,
        fim=fim,
    )


@app.route("/movimentacoes")
@login_required
def listar_movimentacoes():
    eid = get_eid()
    conn = get_db()
    tipos = q(
        conn,
        "SELECT * FROM tipos_movimentacao WHERE empresa_id=%s AND ativo=TRUE ORDER BY ordem",
        (eid,),
    )
    cli = request.args.get("cliente", "")
    st = request.args.get("status", "")
    dt = request.args.get("data", "")
    tp = request.args.get("tipo_id", "")
    arq = request.args.get("arquivado", "0")
    sql = """SELECT m.*, tm.nome AS tipo_nome, tm.icone, tm.cor
        FROM movimentacoes m JOIN tipos_movimentacao tm ON tm.id=m.tipo_id
        WHERE m.arquivado=%s AND m.empresa_id=%s"""
    params = [arq == "1", eid]
    if not session.get("perm_ver_todos") and not session.get("is_admin"):
        sql += " AND m.consultor=%s"
        params.append(session["consultor"])
    if cli:
        sql += " AND m.cliente ILIKE %s"
        params.append(f"%{cli}%")
    if st:
        sql += " AND m.status=%s"
        params.append(st)
    if dt:
        sql += " AND m.data=%s"
        params.append(dt)
    if tp:
        sql += " AND m.tipo_id=%s"
        params.append(tp)
    movs = q(conn, sql + " ORDER BY m.id DESC", params)
    close_db(conn)
    return render_template(
        "movimentacoes.html",
        despachos=movs,
        tipos=tipos,
        cliente_f=cli,
        status_f=st,
        data_f=dt,
        tipo_f=tp,
        arquivado_f=arq,
    )


# Rota antiga — mantida como redirect para compatibilidade
@app.route("/despachos")
@login_required
def listar():
    return redirect(url_for("listar_movimentacoes", **request.args))


@app.route("/nova-movimentacao", methods=["GET", "POST"])
@login_required
def nova_movimentacao():
    eid = get_eid()
    conn = get_db()
    tipos = q(
        conn,
        "SELECT * FROM tipos_movimentacao WHERE empresa_id=%s AND ativo=TRUE ORDER BY ordem",
        (eid,),
    )
    consultores = q(
        conn,
        "SELECT nome FROM consultores WHERE empresa_id=%s AND ativo=TRUE ORDER BY nome",
        (eid,),
    )
    produtos = q(
        conn,
        "SELECT * FROM produtos WHERE empresa_id=%s AND ativo=TRUE ORDER BY descricao",
        (eid,),
    )
    if request.method == "POST":
        import json

        itens = json.loads(request.form.get("itens_json", "[]"))
        desconto = float(request.form.get("desconto", 0) or 0)
        valor_total = sum(
            float(i.get("preco_unitario", 0)) * float(i.get("quantidade", 1))
            for i in itens
        )
        valor_final = max(0, valor_total - desconto)
        tid = request.form.get("tipo_id")
        t_row = q(conn, "SELECT requer_aprovacao FROM tipos_movimentacao WHERE id=%s AND empresa_id=%s", (tid, eid), one=True)
        req_aprov = t_row["requer_aprovacao"] if t_row else False
        status_inicial = "Aguardando Aprovação" if req_aprov else "Aberto"

        row = qret(
            conn,
            """INSERT INTO movimentacoes
            (empresa_id, tipo_id, numero_doc, cliente, consultor, data, destino, observacao,
             valor_total, desconto, valor_final, status)
            VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s) RETURNING id, qr_token""",
            (
                eid,
                tid,
                request.form.get("numero_doc") or None,
                request.form.get("cliente") or None,
                request.form.get("consultor", session["consultor"]),
                request.form.get("data", date.today().isoformat()),
                request.form.get("destino") or None,
                request.form.get("observacao") or None,
                valor_total,
                desconto,
                valor_final,
                status_inicial,
            ),
        )
        mid = row["id"]
        for item in itens:
            q(
                conn,
                """INSERT INTO itens_movimentacao
                (movimentacao_id, produto_id, codigo_barras, codigo_produto, descricao, quantidade, preco_unitario)
                VALUES (%s,%s,%s,%s,%s,%s,%s)""",
                (
                    mid,
                    item.get("produto_id") or None,
                    item.get("codigo_barras", ""),
                    item.get("codigo_produto", ""),
                    item.get("descricao", ""),
                    float(item.get("quantidade", 1)),
                    float(item.get("preco_unitario", 0)),
                ),
            )
        criar_notif(
            conn,
            eid,
            "criado",
            f'📦 Mov. #{mid} criada — {request.form.get("cliente") or "sem cliente"}',
        )
        conn.commit()
        gerar_qrcode(mid, row["qr_token"], request.host_url)
        close_db(conn)
        flash("Movimentação criada com sucesso!", "success")
        return redirect(url_for("ver_qrcode", id=mid))
    close_db(conn)
    return render_template(
        "nova_movimentacao.html", tipos=tipos, consultores=consultores, produtos=produtos
    )


# Rota antiga — mantida como redirect para compatibilidade
@app.route("/cadastrar", methods=["GET", "POST"])
@login_required
def cadastrar():
    return redirect(url_for("nova_movimentacao"))


@app.route("/editar/<int:id>", methods=["GET", "POST"])
@login_required
def editar_movimentacao(id):
    eid = get_eid()
    conn = get_db()
    mov = q(
        conn,
        """SELECT m.*, tm.nome AS tipo_nome FROM movimentacoes m
        JOIN tipos_movimentacao tm ON tm.id=m.tipo_id WHERE m.id=%s AND m.empresa_id=%s""",
        (id, eid),
        one=True,
    )
    if not mov:
        close_db(conn)
        flash("Não encontrado.", "danger")
        return redirect(url_for("listar_movimentacoes"))
    if not session.get("perm_ver_todos") and not session.get("is_admin") and mov["consultor"] != session["consultor"]:
        close_db(conn)
        flash("Acesso negado: Você só pode acessar suas próprias movimentações.", "danger")
        return redirect(url_for("listar_movimentacoes"))
    if mov.get("finalizado_em"):
        mov["data_confirmacao"] = mov["finalizado_em"].strftime("%d/%m/%Y %H:%M:%S")
    tipos = q(
        conn,
        "SELECT * FROM tipos_movimentacao WHERE empresa_id=%s AND ativo=TRUE ORDER BY ordem",
        (eid,),
    )
    consultores = q(
        conn,
        "SELECT nome FROM consultores WHERE empresa_id=%s AND ativo=TRUE ORDER BY nome",
        (eid,),
    )
    if request.method == "POST":
        novo_st = request.form.get("status", "")
        desc = float(request.form.get("desconto", 0) or 0)
        q(
            conn,
            """UPDATE movimentacoes SET tipo_id=%s, numero_doc=%s, cliente=%s, consultor=%s,
            data=%s, destino=%s, observacao=%s, desconto=%s, valor_final=GREATEST(0, COALESCE(valor_total,0)-%s), status=%s
            WHERE id=%s AND empresa_id=%s""",
            (
                request.form.get("tipo_id"),
                request.form.get("numero_doc") or None,
                request.form.get("cliente") or None,
                request.form.get("consultor"),
                request.form.get("data"),
                request.form.get("destino") or None,
                request.form.get("observacao") or None,
                desc,
                desc,
                novo_st,
                id,
                eid,
            ),
        )
        if novo_st != mov["status"]:
            notificar_status(conn, mov, novo_st)
            if novo_st in ("Finalizado", "Finalizado com Divergência"):
                q(
                    conn,
                    "UPDATE movimentacoes SET finalizado_em=NOW() WHERE id=%s",
                    (id,),
                )
                baixar_estoque(conn, id, eid, session["consultor"])
        conn.commit()
        close_db(conn)
        flash("Movimentação atualizada!", "success")
        return redirect(url_for("listar_movimentacoes"))
    close_db(conn)
    return render_template(
        "editar_movimentacao.html", despacho=mov, tipos=tipos, consultores=consultores
    )


# Alias de compatibilidade — a função editar() redireciona para editar_movimentacao()
def editar(id):
    return redirect(url_for("editar_movimentacao", id=id))


@app.route("/aprovar/<int:id>", methods=["POST"])
@admin_required
def aprovar_movimentacao(id):
    eid = get_eid()
    conn = get_db()
    q(
        conn,
        "UPDATE movimentacoes SET status='Aberto' WHERE id=%s AND empresa_id=%s AND status='Aguardando Aprovação'",
        (id, eid),
    )
    conn.commit()
    close_db(conn)
    flash("Movimentação aprovada com sucesso!", "success")
    return redirect(url_for("editar_movimentacao", id=id))


@app.route("/arquivar/<int:id>", methods=["POST"])
@login_required
def arquivar(id):
    eid = get_eid()
    conn = get_db()
    q(
        conn,
        "UPDATE movimentacoes SET arquivado=TRUE WHERE id=%s AND empresa_id=%s",
        (id, eid),
    )
    conn.commit()
    close_db(conn)
    flash("Arquivado.", "success")
    return redirect(url_for("listar_movimentacoes"))


@app.route("/desarquivar/<int:id>", methods=["POST"])
@login_required
def desarquivar(id):
    eid = get_eid()
    conn = get_db()
    q(
        conn,
        "UPDATE movimentacoes SET arquivado=FALSE WHERE id=%s AND empresa_id=%s",
        (id, eid),
    )
    conn.commit()
    close_db(conn)
    flash("Restaurado.", "success")
    return redirect(url_for("listar_movimentacoes"))


@app.route("/excluir/<int:id>", methods=["POST"])
@permission_required("perm_excluir")
def excluir_despacho(id):
    eid = get_eid()
    conn = get_db()
    q(conn, "DELETE FROM itens_movimentacao WHERE movimentacao_id=%s", (id,))
    q(conn, "DELETE FROM log_conferencia WHERE movimentacao_id=%s", (id,))
    q(conn, "DELETE FROM movimentacoes WHERE id=%s AND empresa_id=%s", (id, eid))
    conn.commit()
    close_db(conn)
    flash("Excluído permanentemente.", "success")
    return redirect(url_for("listar_movimentacoes"))


@app.route("/finalizar/<int:id>", methods=["POST"])
@login_required
def finalizar(id):
    eid = get_eid()
    conn = get_db()
    mov = q(
        conn,
        """SELECT m.*, tm.nome AS tipo_nome, tm.afeta_estoque FROM movimentacoes m
        JOIN tipos_movimentacao tm ON tm.id=m.tipo_id WHERE m.id=%s AND m.empresa_id=%s""",
        (id, eid),
        one=True,
    )
    if not mov:
        close_db(conn)
        return redirect(url_for("listar_movimentacoes"))
    q(
        conn,
        "UPDATE movimentacoes SET status='Finalizado', finalizado_em=NOW() WHERE id=%s",
        (id,),
    )
    if mov["afeta_estoque"]:
        baixar_estoque(conn, id, eid, session["consultor"])
    notificar_status(conn, mov, "Finalizado")
    conn.commit()
    close_db(conn)
    flash("Movimentação finalizada!", "success")
    return redirect(url_for("listar_movimentacoes"))


@app.route("/cancelar/<int:id>", methods=["POST"])
@login_required
def cancelar(id):
    eid = get_eid()
    conn = get_db()
    mov = q(
        conn,
        "SELECT * FROM movimentacoes WHERE id=%s AND empresa_id=%s",
        (id, eid),
        one=True,
    )
    q(conn, "UPDATE movimentacoes SET status='Cancelado' WHERE id=%s", (id,))
    if mov:
        notificar_status(conn, mov, "Cancelado")
    conn.commit()
    close_db(conn)
    flash("Cancelado.", "warning")
    return redirect(url_for("listar_movimentacoes"))


@app.route("/qrcode/<int:id>")
@login_required
def ver_qrcode(id):
    eid = get_eid()
    conn = get_db()
    mov = q(
        conn,
        """SELECT m.*, tm.nome AS tipo_nome FROM movimentacoes m
        JOIN tipos_movimentacao tm ON tm.id=m.tipo_id WHERE m.id=%s AND m.empresa_id=%s""",
        (id, eid),
        one=True,
    )
    if not mov:
        flash("Não encontrado.", "danger")
        return redirect(url_for("listar_movimentacoes"))
        
    # Regenera o QR Code dinamicamente usando o Host atual que o usuário está acessando
    # (Suporta ngrok / grok / proxies e localhost de forma transparente)
    host = request.headers.get("X-Forwarded-Host") or request.host
    proto = request.headers.get("X-Forwarded-Proto") or "http"
    base_url = f"{proto}://{host}"
    gerar_qrcode(id, mov["qr_token"], base_url)
    
    return render_template(
        "qrcode_modal.html",
        despacho=mov,
        despacho_id=mov["id"],
        nota_fiscal=mov.get("numero_doc", ""),
        cliente=mov.get("cliente", ""),
        qr_b64=qr_b64(id),
    )


@app.route("/qrcode/download/<int:id>")
@login_required
def download_qrcode(id):
    return send_from_directory(QR_DIR, f"qr_{id}.png", as_attachment=True)


@app.route("/confirmar/<token>", methods=["GET", "POST"])
def confirmar_recebimento(token):
    conn = get_db()
    mov = q(conn, "SELECT * FROM movimentacoes WHERE qr_token=%s", (token,), one=True)
    if not mov:
        return render_template("confirmar_erro.html")
    
    if mov.get("status") == "Entregue":
        dh = mov["finalizado_em"].strftime("%d/%m/%Y %H:%M:%S") if mov.get("finalizado_em") else ""
        return render_template(
            "confirmar.html", despacho=mov, sucesso=True, data_hora=dh
        )
        
    if mov.get("finalizado_em"):
        mov["data_confirmacao"] = mov["finalizado_em"].strftime("%d/%m/%Y %H:%M:%S")
    
    if request.method == "POST":
        dh = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
        lat = request.form.get("latitude")
        lng = request.form.get("longitude")
        ass = request.form.get("assinatura")
        rec = request.form.get("recebedor", "").strip()
        
        lat_val = float(lat) if lat else None
        lng_val = float(lng) if lng else None
        ass_val = ass if ass else None
        rec_val = rec if rec else None
        
        q(
            conn,
            """UPDATE movimentacoes 
            SET status='Entregue', 
                finalizado_em=NOW(),
                entrega_latitude=%s, 
                entrega_longitude=%s, 
                entrega_assinatura=%s, 
                entrega_recebedor=%s
            WHERE qr_token=%s""",
            (lat_val, lng_val, ass_val, rec_val, token),
        )
        conn.commit()
        
        # Recarrega o despacho atualizado para exibição correta
        mov = q(conn, "SELECT * FROM movimentacoes WHERE qr_token=%s", (token,), one=True)
        if mov and mov.get("finalizado_em"):
            mov["data_confirmacao"] = mov["finalizado_em"].strftime("%d/%m/%Y %H:%M:%S")
            
        return render_template(
            "confirmar.html", despacho=mov, sucesso=True, data_hora=dh
        )
        
    return render_template("confirmar.html", despacho=mov, sucesso=False)


@app.route("/conferencia/<int:despacho_id>")
@login_required
def conferencia(despacho_id):
    eid = get_eid()
    conn = get_db()
    mov = q(
        conn,
        """SELECT m.*, tm.nome AS tipo_nome FROM movimentacoes m
        JOIN tipos_movimentacao tm ON tm.id=m.tipo_id WHERE m.id=%s AND m.empresa_id=%s""",
        (despacho_id, eid),
        one=True,
    )
    if not mov:
        close_db(conn)
        flash("Não encontrado.", "danger")
        return redirect(url_for("listar_movimentacoes"))
    if not session.get("perm_ver_todos") and not session.get("is_admin") and mov["consultor"] != session["consultor"]:
        close_db(conn)
        flash("Acesso negado: Você só pode conferir suas próprias movimentações.", "danger")
        return redirect(url_for("listar_movimentacoes"))
    if mov.get("status") == "Aguardando Aprovação":
        close_db(conn)
        flash("Esta movimentação requer aprovação de um administrador antes de ser conferida.", "warning")
        return redirect(url_for("listar_movimentacoes"))
    itens = q(
        conn,
        "SELECT * FROM itens_movimentacao WHERE movimentacao_id=%s ORDER BY id",
        (despacho_id,),
    )
    logs = q(
        conn,
        "SELECT * FROM log_conferencia WHERE movimentacao_id=%s ORDER BY id DESC LIMIT 50",
        (despacho_id,),
    )
    close_db(conn)
    return render_template("conferencia_v2.html", despacho=mov, itens=itens, logs=logs)


@app.route("/api/scan_v2", methods=["POST"])
@login_required
def scan_v2():
    data = request.json
    did = data.get("despacho_id")
    cod = str(data.get("codigo_barras", "")).strip()
    qtd = float(data.get("quantidade", 1))
    tipo = data.get("tipo", "Scanner")
    eid = get_eid()
    conn = get_db()
    item = q(
        conn,
        "SELECT * FROM itens_movimentacao WHERE movimentacao_id=%s AND codigo_barras=%s",
        (did, cod),
        one=True,
    )
    if not item:
        item = q(
            conn,
            "SELECT * FROM itens_movimentacao WHERE movimentacao_id=%s AND codigo_produto=%s",
            (did, cod),
            one=True,
        )
    if not item:
        close_db(conn)
        return (
            jsonify({"success": False, "message": "Peça não encontrada neste pedido."}),
            404,
        )
    nova = float(item["qtd_conferida"]) + qtd
    exp = float(item["quantidade"])
    st = "Excedente" if nova > exp else ("Conferido" if nova == exp else "Parcial")
    q(
        conn,
        "UPDATE itens_movimentacao SET qtd_conferida=%s, status_item=%s WHERE id=%s",
        (nova, st, item["id"]),
    )
    q(
        conn,
        """INSERT INTO log_conferencia (movimentacao_id, item_id, codigo_barras, descricao, quantidade, tipo_lancamento, consultor)
        VALUES (%s,%s,%s,%s,%s,%s,%s)""",
        (did, item["id"], cod, item["descricao"], qtd, tipo, session["consultor"]),
    )
    pend = q(
        conn,
        "SELECT COUNT(*) AS c FROM itens_movimentacao WHERE movimentacao_id=%s AND status_item IN ('Pendente','Parcial')",
        (did,),
        one=True,
    )["c"]
    ns = "Conferido" if pend == 0 else "Em Conferência"
    q(conn, "UPDATE movimentacoes SET status=%s WHERE id=%s", (ns, did))
    itens_at = [
        dict(r)
        for r in q(
            conn, "SELECT * FROM itens_movimentacao WHERE movimentacao_id=%s", (did,)
        )
    ]
    conn.commit()
    close_db(conn)
    return jsonify(
        {
            "success": True,
            "message": f'✓ {item["codigo_produto"]} — {item["descricao"]}',
            "conferidos": nova,
            "faltam": max(0, exp - nova),
            "status_despacho": ns,
            "itens": itens_at,
        }
    )


@app.route("/api/desfazer_item/<int:item_id>", methods=["POST"])
@login_required
def desfazer_item(item_id):
    conn = get_db()
    item = q(conn, "SELECT * FROM itens_movimentacao WHERE id=%s", (item_id,), one=True)
    if not item:
        close_db(conn)
        return jsonify({"success": False}), 404
    nova = max(0, float(item["qtd_conferida"]) - 1)
    exp = float(item["quantidade"])
    st = "Pendente" if nova == 0 else ("Conferido" if nova == exp else "Parcial")
    q(
        conn,
        "UPDATE itens_movimentacao SET qtd_conferida=%s, status_item=%s WHERE id=%s",
        (nova, st, item_id),
    )
    conn.commit()
    close_db(conn)
    return jsonify({"success": True})


@app.route("/finalizar_conferencia/<int:id>", methods=["POST"])
@login_required
def finalizar_conferencia(id):
    eid = get_eid()
    conn = get_db()
    div = q(
        conn,
        "SELECT COUNT(*) AS c FROM itens_movimentacao WHERE movimentacao_id=%s AND status_item NOT IN ('Conferido','Excedente')",
        (id,),
        one=True,
    )["c"]
    force_div = request.form.get("force_div") == "1"
    if div > 0:
        if (not session.get("perm_forcar_divergencia") and not session.get("is_admin")) or not force_div:
            close_db(conn)
            flash("Existem itens ainda pendentes ou com divergência. Apenas usuários com permissão podem forçar a finalização.", "danger")
            return redirect(url_for("conferencia", despacho_id=id))
            
    novo_status = "Finalizado com Divergência" if div > 0 else "Finalizado"
    mov = q(conn, "SELECT * FROM movimentacoes WHERE id=%s", (id,), one=True)
    q(
        conn,
        "UPDATE movimentacoes SET status=%s, finalizado_em=NOW() WHERE id=%s",
        (novo_status, id),
    )
    baixar_estoque(conn, id, eid, session["consultor"])
    notificar_status(conn, mov, novo_status)
    conn.commit()
    close_db(conn)
    flash(f"Despacho finalizado ({novo_status})!", "success")
    return redirect(url_for("listar_movimentacoes"))


@app.route("/importar", methods=["GET", "POST"])
@permission_required("perm_configuracoes")
def importar():
    eid = get_eid()
    conn = get_db()
    tipos = q(
        conn,
        "SELECT * FROM tipos_movimentacao WHERE empresa_id=%s AND ativo=TRUE ORDER BY ordem",
        (eid,),
    )
    close_db(conn)
    if request.method == "POST":
        f = request.files.get("file")
        if not f or not f.filename.endswith(".xlsx"):
            flash("Selecione um arquivo .xlsx válido.", "warning")
            return redirect(request.url)
        try:
            wb = openpyxl.load_workbook(f)
            conn = get_db()
            ok = 0
            erros = []

            # Detecta se é planilha de controle de envio (aba SISTEMA) ou planilha genérica
            if "SISTEMA" in wb.sheetnames:
                sheet = wb["SISTEMA"]
                # Lê cabeçalho para mapear colunas
                headers = [
                    str(c).strip() if c else ""
                    for c in next(
                        sheet.iter_rows(min_row=1, max_row=1, values_only=True)
                    )
                ]
                col = {h: i for i, h in enumerate(headers)}

                for row in sheet.iter_rows(min_row=2, values_only=True):
                    if not any(row):
                        continue
                    try:
                        nro_nota = str(row[col.get("Nro. Nota", 0)] or "").strip()
                        cliente = str(
                            row[col.get("Nome Parceiro (Parceiro)", 1)] or ""
                        ).strip()
                        consultor = str(
                            row[col.get("Apelido (Vendedor)", 2)] or ""
                        ).strip()
                        dt_raw = row[col.get("Dt. Neg.", 3)]
                        tipo_nome = str(
                            row[col.get("Status conferência", 9)] or ""
                        ).strip()
                        valor = float(row[col.get("Vlr. Nota", 6)] or 0) / 100.0
                        volume = int(row[col.get("Volume", 13)] or 1)
                        destino = str(
                            row[col.get("Destino Despacho", 20)] or ""
                        ).strip()
                        transporte = str(row[col.get("Transporte", 15)] or "").strip()
                        nro_os = str(
                            row[col.get("Nro da O.S. Oficina", 10)] or ""
                        ).strip()

                        if not nro_nota:
                            continue

                        # Converte data
                        try:
                            if hasattr(dt_raw, "date"):
                                data_mov = dt_raw.date().isoformat()
                            elif isinstance(dt_raw, (int, float)) and dt_raw:
                                from datetime import timedelta

                                data_mov = (
                                    date(1899, 12, 30) + timedelta(days=int(dt_raw))
                                ).isoformat()
                            elif isinstance(dt_raw, str) and dt_raw:
                                data_mov = dt_raw[:10]
                            else:
                                data_mov = date.today().isoformat()
                        except:
                            data_mov = date.today().isoformat()

                        # Busca tipo de movimentação pelo nome
                        tipo = q(
                            conn,
                            """SELECT id FROM tipos_movimentacao
                            WHERE empresa_id=%s AND (nome ILIKE %s OR codigo ILIKE %s) AND ativo=TRUE LIMIT 1""",
                            (
                                eid,
                                f"%{tipo_nome}%",
                                f'%{tipo_nome.upper().replace(" ","_")}%',
                            ),
                            one=True,
                        )
                        if not tipo:
                            # Cria o tipo se não existir
                            q(
                                conn,
                                """INSERT INTO tipos_movimentacao
                                (empresa_id,nome,codigo,afeta_estoque,afeta_financeiro,eh_saida,ordem)
                                VALUES (%s,%s,%s,TRUE,TRUE,TRUE,
                                (SELECT COALESCE(MAX(ordem),0)+1 FROM tipos_movimentacao WHERE empresa_id=%s))""",
                                (
                                    eid,
                                    tipo_nome,
                                    tipo_nome.upper().replace(" ", "_"),
                                    eid,
                                ),
                            )
                            tipo = q(
                                conn,
                                "SELECT id FROM tipos_movimentacao WHERE empresa_id=%s AND nome=%s LIMIT 1",
                                (eid, tipo_nome),
                                one=True,
                            )
                        tipo_id = tipo["id"]

                        # Verifica se nota já existe
                        mov = q(
                            conn,
                            "SELECT id FROM movimentacoes WHERE numero_doc=%s AND empresa_id=%s LIMIT 1",
                            (nro_nota, eid),
                            one=True,
                        )
                        if not mov:
                            obs = f"OS: {nro_os}" if nro_os else None
                            r = qret(
                                conn,
                                """INSERT INTO movimentacoes
                                (empresa_id,tipo_id,numero_doc,cliente,consultor,data,destino,observacao,valor_total,valor_final,status)
                                VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,'Aberto') RETURNING id, qr_token""",
                                (
                                    eid,
                                    tipo_id,
                                    nro_nota,
                                    cliente,
                                    consultor,
                                    data_mov,
                                    (
                                        f"{destino} / {transporte}"
                                        if transporte and transporte != "Cliente"
                                        else destino
                                    ),
                                    obs,
                                    valor,
                                    valor,
                                ),
                            )
                            mid = r["id"]
                            gerar_qrcode(mid, r["qr_token"], request.host_url)
                            # Adiciona item genérico com valor da nota
                            q(
                                conn,
                                """INSERT INTO itens_movimentacao
                                (movimentacao_id,codigo_produto,descricao,quantidade,preco_unitario)
                                VALUES (%s,%s,%s,%s,%s)""",
                                (
                                    mid,
                                    nro_nota,
                                    f"NF {nro_nota} — {cliente}",
                                    volume,
                                    valor / volume if volume > 0 else valor,
                                ),
                            )
                            ok += 1
                    except Exception as e2:
                        erros.append(str(e2))
                        continue
            else:
                # Planilha genérica (formato antigo: num_doc, cliente, ean, sku, desc, qtd, preco)
                sheet = wb.active
                tipo_id = request.form.get("tipo_id")
                if not tipo_id:
                    flash("Selecione o tipo de movimentação.", "warning")
                    close_db(conn)
                    return redirect(request.url)
                for row in sheet.iter_rows(min_row=2, values_only=True):
                    if not any(row):
                        continue
                    num_doc, cli, ean, sku, desc, qtd, preco = (
                        row[i] if i < len(row) else None for i in range(7)
                    )
                    if not sku:
                        continue
                    prod = q(
                        conn,
                        "SELECT id, preco_venda FROM produtos WHERE empresa_id=%s AND codigo_produto=%s",
                        (eid, str(sku)),
                        one=True,
                    )
                    preco_val = float(preco or (prod["preco_venda"] if prod else 0))
                    mov = q(
                        conn,
                        "SELECT id FROM movimentacoes WHERE numero_doc=%s AND empresa_id=%s AND tipo_id=%s",
                        (str(num_doc or ""), eid, tipo_id),
                        one=True,
                    )
                    if mov:
                        mid = mov["id"]
                    else:
                        r = qret(
                            conn,
                            """INSERT INTO movimentacoes (empresa_id,tipo_id,numero_doc,cliente,consultor,data,status)
                            VALUES (%s,%s,%s,%s,%s,%s,'Aberto') RETURNING id, qr_token""",
                            (
                                eid,
                                tipo_id,
                                str(num_doc or ""),
                                str(cli or ""),
                                session["consultor"],
                                date.today().isoformat(),
                            ),
                        )
                        mid = r["id"]
                        gerar_qrcode(mid, r["qr_token"], request.host_url)
                    q(
                        conn,
                        """INSERT INTO itens_movimentacao (movimentacao_id,produto_id,codigo_barras,codigo_produto,descricao,quantidade,preco_unitario)
                        VALUES (%s,%s,%s,%s,%s,%s,%s)""",
                        (
                            mid,
                            prod["id"] if prod else None,
                            str(ean or ""),
                            str(sku),
                            str(desc or ""),
                            float(qtd or 1),
                            preco_val,
                        ),
                    )
                    ok += 1

            print(f"[IMPORTACAO] OK={ok} ERROS={erros}")
            criar_notif(
                conn,
                eid,
                "importacao",
                f"📥 {ok} nota(s) importada(s) da planilha de controle",
            )
            conn.commit()
            close_db(conn)
            msg = f"{ok} nota(s) importada(s) com sucesso!"
            if erros:
                msg += f" ({len(erros)} erro(s) ignorados)"
            flash(msg, "success")
            return redirect(url_for("configuracoes", tab="excel"))
        except Exception as e:
            import traceback

            print(f"[IMPORTACAO ERRO] {traceback.format_exc()}")
            flash(f"Erro na importação: {e}", "danger")
    return redirect(url_for("configuracoes", tab="excel"))


@app.route("/modelo_excel")
@login_required
def modelo_excel():
    return send_from_directory(
        os.path.join(BASE_DIR, "static"), "modelo_importacao.xlsx", as_attachment=True
    )


@app.route("/produtos", methods=["GET", "POST"])
@login_required
def listar_produtos():
    eid = get_eid()
    conn = get_db()
    if request.method == "POST":
        try:
            q(
                conn,
                """INSERT INTO produtos (empresa_id,codigo_barras,codigo_produto,descricao,unidade,
                preco_venda,preco_custo,estoque_atual,estoque_minimo,categoria)
                VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)""",
                (
                    eid,
                    request.form.get("codigo_barras") or None,
                    request.form.get("codigo_produto"),
                    request.form.get("descricao"),
                    request.form.get("unidade", "UN"),
                    float(request.form.get("preco_venda", 0) or 0),
                    float(request.form.get("preco_custo", 0) or 0),
                    int(request.form.get("quantidade", 0) or 0),
                    int(request.form.get("estoque_minimo", 0) or 0),
                    request.form.get("categoria") or None,
                ),
            )
            conn.commit()
            flash("Produto cadastrado!", "success")
        except Exception as e:
            flash(f"Erro: {e}", "danger")
    busca = request.args.get("busca", "")
    if busca:
        produtos = q(
            conn,
            """SELECT * FROM produtos WHERE empresa_id=%s AND ativo=TRUE
            AND (descricao ILIKE %s OR codigo_produto ILIKE %s OR codigo_barras ILIKE %s) ORDER BY descricao""",
            (eid, f"%{busca}%", f"%{busca}%", f"%{busca}%"),
        )
    else:
        produtos = q(
            conn,
            "SELECT * FROM produtos WHERE empresa_id=%s AND ativo=TRUE ORDER BY descricao",
            (eid,),
        )
    close_db(conn)
    return render_template("produtos.html", produtos=produtos, busca=busca)


@app.route("/cadastrar_produto", methods=["GET", "POST"])
@login_required
def cadastrar_produto():
    if request.method == "POST":
        eid = get_eid()
        conn = get_db()
        try:
            q(
                conn,
                """INSERT INTO produtos (empresa_id,codigo_barras,codigo_produto,descricao,unidade,
                preco_venda,preco_custo,estoque_atual,estoque_minimo)
                VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s)""",
                (
                    eid,
                    request.form.get("codigo_barras") or None,
                    request.form.get("codigo_produto"),
                    request.form.get("descricao"),
                    request.form.get("unidade", "UN"),
                    float(request.form.get("preco_venda", 0) or 0),
                    float(request.form.get("preco_custo", 0) or 0),
                    int(request.form.get("quantidade", 0) or 0),
                    int(request.form.get("estoque_minimo", 0) or 0),
                ),
            )
            conn.commit()
            flash("Produto cadastrado!", "success")
            return redirect(url_for("listar_produtos"))
        except Exception as e:
            flash(f"Erro: {e}", "danger")
        finally:
            close_db(conn)
    return render_template("cadastrar_produto.html")


@app.route("/produtos/editar/<int:id>", methods=["POST"])
@login_required
def editar_produto(id):
    eid = get_eid()
    conn = get_db()
    q(
        conn,
        """UPDATE produtos SET codigo_barras=%s,codigo_produto=%s,descricao=%s,unidade=%s,
        preco_venda=%s,preco_custo=%s,estoque_atual=%s,estoque_minimo=%s,categoria=%s,atualizado_em=NOW()
        WHERE id=%s AND empresa_id=%s""",
        (
            request.form.get("codigo_barras") or None,
            request.form.get("codigo_produto"),
            request.form.get("descricao"),
            request.form.get("unidade", "UN"),
            float(request.form.get("preco_venda", 0) or 0),
            float(request.form.get("preco_custo", 0) or 0),
            int(request.form.get("quantidade", 0) or 0),
            int(request.form.get("estoque_minimo", 0) or 0),
            request.form.get("categoria") or None,
            id,
            eid,
        ),
    )
    conn.commit()
    close_db(conn)
    flash("Produto atualizado!", "success")
    return redirect(url_for("listar_produtos"))


@app.route("/excluir_produto/<int:id>", methods=["POST"])
@permission_required("perm_configuracoes")
def excluir_produto(id):
    eid = get_eid()
    conn = get_db()
    q(conn, "UPDATE produtos SET ativo=FALSE WHERE id=%s AND empresa_id=%s", (id, eid))
    conn.commit()
    close_db(conn)
    flash("Produto removido.", "success")
    return redirect(url_for("listar_produtos"))


@app.route("/api/produto/busca")
@login_required
def api_produto_busca():
    eid = get_eid()
    conn = get_db()
    cod = request.args.get("q", "").strip()
    prod = q(
        conn,
        "SELECT * FROM produtos WHERE empresa_id=%s AND ativo=TRUE AND (codigo_barras=%s OR codigo_produto=%s) LIMIT 1",
        (eid, cod, cod),
        one=True,
    )
    close_db(conn)
    if prod:
        return jsonify({"found": True, "produto": dict(prod)})
    return jsonify({"found": False})


@app.route("/configuracoes")
@permission_required("perm_configuracoes")
def configuracoes():
    eid = get_eid()
    conn = get_db()
    tipos = q(
        conn,
        "SELECT * FROM tipos_movimentacao WHERE empresa_id=%s ORDER BY ordem",
        (eid,),
    )
    consultores = q(
        conn,
        "SELECT id,nome,email,is_admin,ativo,perm_financeiro,perm_configuracoes,perm_excluir,perm_forcar_divergencia,perm_ver_todos FROM consultores WHERE empresa_id=%s ORDER BY nome",
        (eid,),
    )
    empresa = q(
        conn,
        "SELECT * FROM empresas WHERE id=%s",
        (eid,),
        one=True,
    )
    close_db(conn)
    tab = request.args.get("tab", "geral")
    return render_template("configuracoes.html", tipos=tipos, consultores=consultores, empresa=empresa, tab=tab)


@app.route("/tipos")
@permission_required("perm_configuracoes")
def listar_tipos():
    return redirect(url_for("configuracoes", tab="tipos"))


@app.route("/tipos/novo", methods=["POST"])
@permission_required("perm_configuracoes")
def novo_tipo():
    eid = get_eid()
    conn = get_db()
    nome = request.form.get("nome", "").strip()
    codigo = request.form.get("codigo", "").strip().upper().replace(" ", "_")
    try:
        q(
            conn,
            """INSERT INTO tipos_movimentacao
            (empresa_id,nome,codigo,descricao,icone,cor,afeta_estoque,afeta_financeiro,eh_saida,requer_aprovacao,ordem)
            VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,
            (SELECT COALESCE(MAX(ordem),0)+1 FROM tipos_movimentacao WHERE empresa_id=%s))""",
            (
                eid,
                nome,
                codigo,
                request.form.get("descricao") or None,
                request.form.get("icone", "fa-arrow-right-arrow-left"),
                request.form.get("cor", "#2563eb"),
                "afeta_estoque" in request.form,
                "afeta_financeiro" in request.form,
                "eh_saida" in request.form,
                "requer_aprovacao" in request.form,
                eid,
            ),
        )
        conn.commit()
        flash(f'Tipo "{nome}" criado!', "success")
    except Exception as e:
        flash(f"Erro: {e}", "danger")
    close_db(conn)
    return redirect(url_for("configuracoes", tab="tipos"))


@app.route("/tipos/editar/<int:id>", methods=["POST"])
@permission_required("perm_configuracoes")
def editar_tipo(id):
    eid = get_eid()
    conn = get_db()
    q(
        conn,
        """UPDATE tipos_movimentacao SET nome=%s,descricao=%s,icone=%s,cor=%s,
        afeta_estoque=%s,afeta_financeiro=%s,eh_saida=%s,requer_aprovacao=%s,ativo=%s
        WHERE id=%s AND empresa_id=%s""",
        (
            request.form.get("nome"),
            request.form.get("descricao") or None,
            request.form.get("icone", "fa-arrow-right-arrow-left"),
            request.form.get("cor", "#2563eb"),
            "afeta_estoque" in request.form,
            "afeta_financeiro" in request.form,
            "eh_saida" in request.form,
            "requer_aprovacao" in request.form,
            "ativo" in request.form,
            id,
            eid,
        ),
    )
    conn.commit()
    close_db(conn)
    flash("Tipo atualizado!", "success")
    return redirect(url_for("configuracoes", tab="tipos"))


@app.route("/relatorio")
@permission_required("perm_financeiro")
def relatorio():
    eid = get_eid()
    conn = get_db()
    data_rel = request.args.get("data", date.today().isoformat())
    tp = request.args.get("tipo_id", "")
    sql = """SELECT m.*, tm.nome AS tipo_nome, tm.cor, tm.icone FROM movimentacoes m
        JOIN tipos_movimentacao tm ON tm.id=m.tipo_id
        WHERE m.data=%s AND m.empresa_id=%s AND m.arquivado=FALSE"""
    params = [data_rel, eid]
    if tp:
        sql += " AND m.tipo_id=%s"
        params.append(tp)
    movs = q(conn, sql + " ORDER BY m.id DESC", params)
    tipos = q(
        conn,
        "SELECT * FROM tipos_movimentacao WHERE empresa_id=%s AND ativo=TRUE ORDER BY ordem",
        (eid,),
    )
    close_db(conn)
    return render_template(
        "relatorio.html", despachos=movs, data_rel=data_rel, tipos=tipos, tipo_f=tp
    )


@app.route("/relatorio/pdf")
@permission_required("perm_financeiro")
def relatorio_pdf():
    eid = get_eid()
    conn = get_db()
    data_rel = request.args.get("data", date.today().isoformat())
    movs = q(
        conn,
        """SELECT m.*, tm.nome AS tipo_nome FROM movimentacoes m
        JOIN tipos_movimentacao tm ON tm.id=m.tipo_id
        WHERE m.data=%s AND m.empresa_id=%s AND m.arquivado=FALSE ORDER BY m.id""",
        (data_rel, eid),
    )
    empresa = q(conn, "SELECT * FROM empresas WHERE id=%s", (eid,), one=True)
    close_db(conn)
    buf = io.BytesIO()
    c = canvas.Canvas(buf, pagesize=A4)
    w, h = A4
    c.setFillColor(colors.HexColor("#1a3a5c"))
    c.rect(0, h - 70, w, 70, fill=1, stroke=0)
    c.setFillColor(colors.white)
    c.setFont("Helvetica-Bold", 20)
    c.drawString(2 * cm, h - 38, empresa["nome"] if empresa else "OperaControl")
    c.setFont("Helvetica", 11)
    c.drawString(2 * cm, h - 56, f"Relatório — {data_rel}")
    c.setFont("Helvetica", 10)
    c.drawRightString(w - 2 * cm, h - 38, f"Total: {len(movs)} movimentações")
    c.drawRightString(
        w - 2 * cm, h - 54, f'Gerado em: {datetime.now().strftime("%d/%m/%Y %H:%M")}'
    )
    y = h - 100
    c.setFillColor(colors.HexColor("#e2e8f0"))
    c.rect(1.5 * cm, y - 6, w - 3 * cm, 22, fill=1, stroke=0)
    c.setFillColor(colors.HexColor("#1a3a5c"))
    c.setFont("Helvetica-Bold", 9)
    for label, x in [
        ("Doc", 1.6 * cm),
        ("Tipo", 4.2 * cm),
        ("Cliente", 7.5 * cm),
        ("Consultor", 12.5 * cm),
        ("Valor", 16.5 * cm),
        ("Status", 19 * cm),
    ]:
        c.drawString(x, y + 2, label)
    y -= 6
    c.setFont("Helvetica", 8)
    for i, d in enumerate(movs):
        if y < 3 * cm:
            c.showPage()
            y = h - 3 * cm
        if i % 2 == 0:
            c.setFillColor(colors.HexColor("#f8fafc"))
            c.rect(1.5 * cm, y - 4, w - 3 * cm, 16, fill=1, stroke=0)
        c.setFillColor(colors.black)
        c.drawString(1.6 * cm, y + 2, str(d.get("numero_doc") or "—")[:14])
        c.drawString(4.2 * cm, y + 2, str(d.get("tipo_nome", ""))[:14])
        c.drawString(7.5 * cm, y + 2, str(d.get("cliente") or "—")[:22])
        c.drawString(12.5 * cm, y + 2, str(d.get("consultor", ""))[:14])
        c.drawString(16.5 * cm, y + 2, f"R$ {float(d.get('valor_final',0)):.2f}")
        c.drawString(19 * cm, y + 2, str(d.get("status", ""))[:10])
        y -= 16
    c.save()
    buf.seek(0)
    return send_file(
        buf,
        mimetype="application/pdf",
        as_attachment=True,
        download_name=f"relatorio_{data_rel}.pdf",
    )


@app.route("/consultores")
@permission_required("perm_configuracoes")
def listar_consultores():
    return redirect(url_for("configuracoes", tab="consultores"))


@app.route("/consultores/novo", methods=["POST"])
@permission_required("perm_configuracoes")
def novo_consultor():
    eid = get_eid()
    nome = request.form.get("nome", "").strip()
    senha = request.form.get("senha", "").strip()
    if not nome or not senha:
        flash("Preencha nome e senha.", "warning")
        return redirect(url_for("configuracoes", tab="consultores"))
    
    is_admin = "is_admin" in request.form
    perm_financeiro = "perm_financeiro" in request.form or is_admin
    perm_configuracoes = "perm_configuracoes" in request.form or is_admin
    perm_excluir = "perm_excluir" in request.form or is_admin
    perm_forcar_divergencia = "perm_forcar_divergencia" in request.form or is_admin
    perm_ver_todos = "perm_ver_todos" in request.form or is_admin
    
    try:
        conn = get_db()
        q(
            conn,
            """INSERT INTO consultores 
            (empresa_id,nome,senha,email,is_admin,perm_financeiro,perm_configuracoes,perm_excluir,perm_forcar_divergencia,perm_ver_todos) 
            VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)""",
            (
                eid,
                nome,
                generate_password_hash(senha),
                request.form.get("email") or None,
                is_admin,
                perm_financeiro,
                perm_configuracoes,
                perm_excluir,
                perm_forcar_divergencia,
                perm_ver_todos,
            ),
        )
        conn.commit()
        close_db(conn)
        flash(f'Consultor "{nome}" criado!', "success")
    except Exception as e:
        flash(f"Erro: {e}", "danger")
    return redirect(url_for("configuracoes", tab="consultores"))


@app.route("/consultores/editar/<int:id>", methods=["POST"])
@permission_required("perm_configuracoes")
def editar_consultor(id):
    nome = request.form.get("nome", "").strip()
    email = request.form.get("email", "").strip()
    is_admin = "is_admin" in request.form
    perm_financeiro = "perm_financeiro" in request.form or is_admin
    perm_configuracoes = "perm_configuracoes" in request.form or is_admin
    perm_excluir = "perm_excluir" in request.form or is_admin
    perm_forcar_divergencia = "perm_forcar_divergencia" in request.form or is_admin
    perm_ver_todos = "perm_ver_todos" in request.form or is_admin
    
    if not nome:
        flash("Nome é obrigatório.", "warning")
        return redirect(url_for("configuracoes", tab="consultores"))
        
    try:
        conn = get_db()
        q(
            conn,
            """UPDATE consultores SET nome=%s, email=%s, is_admin=%s,
               perm_financeiro=%s, perm_configuracoes=%s, perm_excluir=%s,
               perm_forcar_divergencia=%s, perm_ver_todos=%s
               WHERE id=%s AND empresa_id=%s""",
            (
                nome,
                email or None,
                is_admin,
                perm_financeiro,
                perm_configuracoes,
                perm_excluir,
                perm_forcar_divergencia,
                perm_ver_todos,
                id,
                get_eid()
            )
        )
        conn.commit()
        close_db(conn)
        flash("Membro da equipe atualizado com sucesso!", "success")
    except Exception as e:
        flash(f"Erro: {e}", "danger")
    return redirect(url_for("configuracoes", tab="consultores"))


@app.route("/consultores/trocar_senha/<int:id>", methods=["POST"])
@permission_required("perm_configuracoes")
def trocar_senha_consultor(id):
    nova = (request.form.get("senha") or request.form.get("nova_senha") or "").strip()
    if len(nova) < 6:
        flash("Mínimo 6 caracteres.", "warning")
        return redirect(url_for("configuracoes", tab="consultores"))
    conn = get_db()
    q(
        conn,
        "UPDATE consultores SET senha=%s WHERE id=%s",
        (generate_password_hash(nova), id),
    )
    conn.commit()
    close_db(conn)
    flash("Senha atualizada!", "success")
    return redirect(url_for("configuracoes", tab="consultores"))


@app.route("/consultores/excluir/<int:id>", methods=["POST"])
@permission_required("perm_configuracoes")
def excluir_consultor(id):
    conn = get_db()
    q(conn, "UPDATE consultores SET ativo=FALSE WHERE id=%s", (id,))
    conn.commit()
    close_db(conn)
    flash("Consultor desativado.", "success")
    return redirect(url_for("configuracoes", tab="consultores"))


@app.route("/minha_senha", methods=["GET", "POST"])
@login_required
def minha_senha():
    if request.method == "POST":
        atual = request.form.get("senha_atual", "").strip()
        nova = request.form.get("nova_senha", "").strip()
        conf = request.form.get("confirma", "").strip()
        eid = get_eid()
        conn = get_db()
        user = q(
            conn,
            "SELECT * FROM consultores WHERE nome=%s AND empresa_id=%s",
            (session["consultor"], eid),
            one=True,
        )
        if not check_password_hash(user["senha"], atual):
            flash("Senha atual incorreta.", "danger")
        elif nova != conf:
            flash("As senhas não coincidem.", "danger")
        elif len(nova) < 6:
            flash("Mínimo 6 caracteres.", "warning")
        else:
            q(
                conn,
                "UPDATE consultores SET senha=%s WHERE nome=%s AND empresa_id=%s",
                (generate_password_hash(nova), session["consultor"], eid),
            )
            conn.commit()
            flash("Senha alterada com sucesso!", "success")
        close_db(conn)
    return render_template("minha_senha.html")


@app.route("/notificacoes")
@login_required
def notificacoes():
    eid = get_eid()
    conn = get_db()
    notifs = q(
        conn,
        "SELECT * FROM notificacoes WHERE empresa_id=%s ORDER BY id DESC LIMIT 60",
        (eid,),
    )
    q(conn, "UPDATE notificacoes SET lida=TRUE WHERE empresa_id=%s", (eid,))
    conn.commit()
    close_db(conn)
    return render_template("notificacoes.html", notifs=notifs)


@app.route("/api/status/<int:id>", methods=["POST"])
@login_required
def api_status(id):
    novo = request.json.get("status") or request.form.get("status", "")
    eid = get_eid()
    conn = get_db()
    q(
        conn,
        "UPDATE movimentacoes SET status=%s WHERE id=%s AND empresa_id=%s",
        (novo, id, eid),
    )
    conn.commit()
    close_db(conn)
    return jsonify({"success": True, "status": novo})


@app.route("/superadmin/empresas")
@admin_required
def listar_empresas():
    if session.get("empresa_id") != 1:
        flash("Acesso restrito.", "danger")
        return redirect(url_for("index"))
    conn = get_db()
    emps = q(conn, "SELECT * FROM empresas ORDER BY id")
    close_db(conn)
    return render_template("empresas.html", empresas=emps)


@app.route("/superadmin/empresas/nova", methods=["POST"])
@admin_required
def nova_empresa():
    if session.get("empresa_id") != 1:
        flash("Acesso restrito.", "danger")
        return redirect(url_for("index"))
    nome = request.form.get("nome", "").strip()
    slug = request.form.get("slug", "").strip().lower().replace(" ", "-")
    senha_a = request.form.get("senha_admin", "admin123").strip()
    try:
        conn = get_db()
        row = qret(
            conn,
            "INSERT INTO empresas (nome,slug,plano,email_contato) VALUES (%s,%s,%s,%s) RETURNING id",
            (
                nome,
                slug,
                request.form.get("plano", "basico"),
                request.form.get("email_contato") or None,
            ),
        )
        neid = row["id"]
        q(
            conn,
            """INSERT INTO consultores 
            (empresa_id,nome,senha,is_admin,perm_financeiro,perm_configuracoes,perm_excluir,perm_forcar_divergencia,perm_ver_todos) 
            VALUES (%s,%s,%s,TRUE,TRUE,TRUE,TRUE,TRUE,TRUE)""",
            (neid, "Admin", generate_password_hash(senha_a)),
        )
        for t in q(conn, "SELECT * FROM tipos_movimentacao WHERE empresa_id=1"):
            q(
                conn,
                """INSERT INTO tipos_movimentacao
                (empresa_id,nome,codigo,descricao,icone,cor,afeta_estoque,afeta_financeiro,eh_saida,requer_aprovacao,ordem)
                VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)""",
                (
                    neid,
                    t["nome"],
                    t["codigo"],
                    t["descricao"],
                    t["icone"],
                    t["cor"],
                    t["afeta_estoque"],
                    t["afeta_financeiro"],
                    t["eh_saida"],
                    t["requer_aprovacao"],
                    t["ordem"],
                ),
            )
        conn.commit()
        close_db(conn)
        flash(f'Empresa "{nome}" criada! Login: Admin / {senha_a}', "success")
    except Exception as e:
        flash(f"Erro: {e}", "danger")
    return redirect(url_for("listar_empresas"))


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
