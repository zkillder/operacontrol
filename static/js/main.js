/* ─── SIDEBAR ─── */
const sidebar  = document.getElementById('sidebar');
const overlay  = document.getElementById('sidebarOverlay');
const hamburger= document.getElementById('hamburger');
const sideClose= document.getElementById('sidebarClose');

function openSidebar()  { sidebar?.classList.add('open'); overlay?.classList.add('open'); }
function closeSidebar() { sidebar?.classList.remove('open'); overlay?.classList.remove('open'); }

hamburger?.addEventListener('click', () => sidebar?.classList.contains('open') ? closeSidebar() : openSidebar());
sideClose?.addEventListener('click', closeSidebar);
overlay?.addEventListener('click', closeSidebar);

/* ─── FLASH AUTO-DISMISS ─── */
document.querySelectorAll('.alert').forEach(el => {
  setTimeout(() => { el.style.transition='opacity .4s'; el.style.opacity='0'; setTimeout(()=>el.remove(),400); }, 5000);
});

/* ─── CONFIRM DIALOGS ─── */
document.querySelectorAll('[data-confirm]').forEach(btn =>
  btn.addEventListener('click', e => { if (!confirm(btn.dataset.confirm)) e.preventDefault(); })
);

/* ─── DRAG & DROP UPLOAD ─── */
const uploadArea = document.querySelector('.upload-area');
const fileInput  = document.getElementById('arquivo');
if (uploadArea && fileInput) {
  uploadArea.addEventListener('click', () => fileInput.click());
  ['dragover','dragenter'].forEach(ev => uploadArea.addEventListener(ev, e => { e.preventDefault(); uploadArea.classList.add('dragover'); }));
  ['dragleave','dragend'].forEach(ev => uploadArea.addEventListener(ev, () => uploadArea.classList.remove('dragover')));
  uploadArea.addEventListener('drop', e => {
    e.preventDefault(); uploadArea.classList.remove('dragover');
    if (e.dataTransfer.files.length) { fileInput.files = e.dataTransfer.files; updateLabel(e.dataTransfer.files[0].name); }
  });
  fileInput.addEventListener('change', () => { if (fileInput.files.length) updateLabel(fileInput.files[0].name); });
}
function updateLabel(name) {
  const p = uploadArea?.querySelector('p');
  if (p) p.innerHTML = `<i class="fas fa-file-excel" style="color:var(--success);"></i> <strong>${name}</strong> selecionado`;
}

/* ─── PRINT QR ─── */
function printQR() {
  const img  = document.getElementById('qrImg');
  const info = document.getElementById('qrInfo');
  if (!img) return;
  const w = window.open('', '_blank');
  w.document.write(`<html><head><title>QR Code</title>
  <style>body{font-family:sans-serif;text-align:center;padding:32px;} img{max-width:240px;border:2px solid #ddd;padding:10px;border-radius:10px;} h2{color:#1e3a8a;margin-bottom:8px;} p{color:#555;font-size:13px;}</style>
  </head><body><h2>QR Code — Confirmação de Entrega</h2>${info?info.innerHTML:''}<br><img src="${img.src}"><p style="margin-top:14px;font-size:11px;color:#aaa;">Escaneie para confirmar o recebimento</p></body></html>`);
  w.document.close(); w.focus(); setTimeout(()=>w.print(),300);
}

/* ─── STATUS INLINE ─── */
document.querySelectorAll('.status-select').forEach(sel => {
  sel.addEventListener('change', async function() {
    const res  = await fetch(`/api/status/${this.dataset.id}`, { method:'POST', headers:{'Content-Type':'application/json'}, body: JSON.stringify({status:this.value}) });
    const data = await res.json();
    if (data.success) {
      const badge = this.closest('tr')?.querySelector('.badge');
      if (badge) { badge.textContent = this.value; badge.className = 'badge badge-' + this.value.toLowerCase().replace(/ /g,'-'); }
    }
  });
});

/* ─── TABLE DATA-LABEL (mobile) ─── */
document.querySelectorAll('table').forEach(t => {
  const heads = [...t.querySelectorAll('thead th')].map(th => th.textContent.trim());
  t.querySelectorAll('tbody td').forEach((td, i) => {
    const label = heads[i % heads.length];
    if (label && label !== 'Ações') td.setAttribute('data-label', label);
  });
});

document.addEventListener('DOMContentLoaded', () => {
  const themeToggleBtn = document.getElementById('themeToggleBtn');
  if (themeToggleBtn) {
    const getTheme = () => document.documentElement.getAttribute('data-theme') || 'light';
    const updateIcon = (theme) => {
      const icon = themeToggleBtn.querySelector('i');
      if (!icon) return;
      if (theme === 'dark') {
        icon.className = 'fas fa-sun';
        themeToggleBtn.title = 'Mudar para Tema Claro';
      } else {
        icon.className = 'fas fa-moon';
        themeToggleBtn.title = 'Mudar para Tema Escuro';
      }
    };
    updateIcon(getTheme());
    themeToggleBtn.addEventListener('click', () => {
      const nextTheme = getTheme() === 'dark' ? 'light' : 'dark';
      document.documentElement.setAttribute('data-theme', nextTheme);
      try {
        localStorage.setItem('theme', nextTheme);
      } catch (e) {}
      updateIcon(nextTheme);
    });
  }

  // ═══════ SANKHYA STYLE SEARCH SYSTEM ═══════
  const searchInput = document.getElementById('globalActionSearch');
  const searchResults = document.getElementById('searchDropdownResults');
  
  if (searchInput && searchResults) {
    const actions = [
      { title: "Dashboard", path: "Principal > Painel", keywords: ["dashboard", "inicio", "painel", "graficos", "vendas"], url: "/" },
      { title: "Listar Movimentações", path: "Principal > Movimentações", keywords: ["movimentações", "despachos", "pedidos", "listar", "ver"], url: "/despachos" },
      { title: "Nova Movimentação", path: "Principal > Criar", keywords: ["cadastrar", "novo despacho", "nova movimentacao", "criar despacho"], url: "/cadastrar" },
      { title: "Produtos & Estoque", path: "Estoque > Catálogo", keywords: ["produtos", "catalogo", "ver estoque", "grade", "itens"], url: "/produtos" },
      { title: "Novo Produto", path: "Estoque > Cadastro", keywords: ["cadastrar produto", "novo produto", "adicionar produto", "criar produto"], url: "/cadastrar_produto" },
      { title: "Configurações Gerais", path: "Admin > Painel", keywords: ["configuracoes", "ajustes", "sistema", "config"], url: "/configuracoes", admin: true },
      { title: "Tipos de Movimentação", path: "Admin > Configurações", keywords: ["tipos", "movimentos", "operacoes", "configurar tipos"], url: "/configuracoes?tab=tipos", admin: true },
      { title: "Importar Planilha (Excel)", path: "Admin > Configurações", keywords: ["importar", "excel", "planilha", "carga", "lote"], url: "/configuracoes?tab=excel", admin: true },
      { title: "Gerenciar Consultores", path: "Admin > Configurações", keywords: ["consultores", "usuarios", "equipe", "vendedores"], url: "/configuracoes?tab=consultores", admin: true },
      { title: "Dados da Empresa", path: "Admin > Configurações", keywords: ["empresa", "cnpj", "slug", "dados"], url: "/configuracoes?tab=empresa", admin: true },
      { title: "Relatório Diário", path: "Relatórios > PDF", keywords: ["relatorio", "pdf", "imprimir", "fechamento"], url: "/relatorio", admin: true },
      { title: "Alterar Minha Senha", path: "Perfil > Senha", keywords: ["senha", "minha senha", "alterar senha", "seguranca"], url: "/minha_senha" },
      { title: "Empresas (Super Admin)", path: "Admin > Multi-tenant", keywords: ["empresas", "tenants", "saas", "nova empresa", "superadmin"], url: "/superadmin/empresas", superadmin: true }
    ];

    const isAdmin = document.body.dataset.isAdmin === 'true';
    const isSuperAdmin = document.body.dataset.isSuperAdmin === 'true';

    // Ctrl+K to focus search
    document.addEventListener('keydown', (e) => {
      if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === 'k') {
        e.preventDefault();
        searchInput.focus();
      }
    });

    searchInput.addEventListener('input', () => {
      const q = searchInput.value.toLowerCase().trim();
      if (!q) {
        searchResults.style.display = 'none';
        return;
      }

      const filtered = actions.filter(act => {
        if (act.admin && !isAdmin) return false;
        if (act.superadmin && !isSuperAdmin) return false;
        return act.title.toLowerCase().includes(q) || 
               act.path.toLowerCase().includes(q) || 
               act.keywords.some(k => k.includes(q));
      });

      searchResults.innerHTML = '';
      if (filtered.length === 0) {
        searchResults.innerHTML = '<div class="search-no-results">Nenhum atalho encontrado</div>';
      } else {
        searchResults.innerHTML = '<div class="search-dropdown-header">Atalhos do Sistema</div>';
        filtered.forEach((act, idx) => {
          const item = document.createElement('a');
          item.href = act.url;
          item.className = 'search-item';
          if (idx === 0) item.classList.add('active');
          item.innerHTML = `
            <div class="search-item-info">
              <div class="search-item-title">${act.title}</div>
              <div class="search-item-path">${act.path}</div>
            </div>
            <span class="search-item-badge">${act.keywords[0]}</span>
          `;
          searchResults.appendChild(item);
        });
      }
      searchResults.style.display = 'block';
    });

    // Fechar ao clicar fora
    document.addEventListener('click', (e) => {
      if (!searchInput.contains(e.target) && !searchResults.contains(e.target)) {
        searchResults.style.display = 'none';
      }
    });

    // Navegar com setas e Enter
    searchInput.addEventListener('keydown', (e) => {
      const items = searchResults.querySelectorAll('.search-item');
      if (items.length === 0) return;

      let activeIdx = -1;
      items.forEach((item, idx) => {
        if (item.classList.contains('active')) activeIdx = idx;
      });

      if (e.key === 'ArrowDown') {
        e.preventDefault();
        if (activeIdx !== -1) items[activeIdx].classList.remove('active');
        const nextIdx = (activeIdx + 1) % items.length;
        items[nextIdx].classList.add('active');
        items[nextIdx].scrollIntoView({ block: 'nearest' });
      } else if (e.key === 'ArrowUp') {
        e.preventDefault();
        if (activeIdx !== -1) items[activeIdx].classList.remove('active');
        const prevIdx = (activeIdx - 1 + items.length) % items.length;
        items[prevIdx].classList.add('active');
        items[prevIdx].scrollIntoView({ block: 'nearest' });
      } else if (e.key === 'Enter') {
        if (activeIdx !== -1) {
          e.preventDefault();
          window.location.href = items[activeIdx].href;
        }
      }
    });
  }
});

function openModal(id) {
  const m = document.getElementById(id);
  if (m) m.style.display = 'flex';
}

function closeModal(id) {
  const m = document.getElementById(id);
  if (m) m.style.display = 'none';
}
