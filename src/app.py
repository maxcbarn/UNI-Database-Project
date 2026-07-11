#!/usr/bin/env python3
import tkinter as tk
from tkinter import ttk, messagebox
import psycopg2

DB = {
    'host':     'localhost',
    'dbname':   'pbd',
    'options':  '-c search_path=MiniMundo'
}

SESSION = {'user': None, 'password': None}

ROLE_LABELS = {
    'employee': 'Funcionário',
    'auditor':  'Auditor',
}

BG     = '#0d1117'
PANEL  = '#161b22'
CARD   = '#21262d'
HOVER  = '#2d333b'
BORDER = '#30363d'
GREEN  = '#238636'
BLUE   = '#1f6feb'
RED    = '#da3633'
YELLOW = '#9e6a03'
TEXT   = '#e6edf3'
MUTED  = '#8b949e'
WHITE  = '#ffffff'

OCC_TYPES = ['found', 'lost', 'maintenance', 'return maintenance', 'permission to travel', 'return from travel']


def get_conn():
    return psycopg2.connect(user=SESSION['user'], password=SESSION['password'], **DB)


def db_exec(sql, params=()):
    conn = get_conn()
    cur  = conn.cursor()
    cur.execute(sql, params)
    conn.commit()
    conn.close()


def db_query(sql, params=()):
    conn = get_conn()
    cur  = conn.cursor()
    cur.execute(sql, params)
    cols = [d[0] for d in cur.description]
    rows = cur.fetchall()
    conn.close()
    return cols, rows


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title('Patrimônio UFPel')
        self.geometry('1140x700')
        self.minsize(900, 600)
        self.configure(bg=BG)
        self._style()
        self.show_login()

    def _style(self):
        s = ttk.Style(self)
        s.theme_use('clam')
        s.configure('Treeview',
            background=CARD, foreground=TEXT,
            fieldbackground=CARD, rowheight=26,
            font=('Segoe UI', 9), borderwidth=0)
        s.configure('Treeview.Heading',
            background=PANEL, foreground=MUTED,
            font=('Segoe UI', 9, 'bold'), relief='flat', padding=(6, 5))
        s.map('Treeview',
            background=[('selected', HOVER)],
            foreground=[('selected', TEXT)])
        s.configure('TScrollbar',
            background=PANEL, troughcolor=BG,
            borderwidth=0, arrowcolor=BORDER, width=10)
        s.configure('TCombobox',
            fieldbackground=CARD, background=CARD,
            foreground=TEXT, selectbackground=HOVER,
            arrowcolor=MUTED)
        s.map('TCombobox', fieldbackground=[('readonly', CARD)])

    def show_login(self):
        for w in self.winfo_children():
            w.destroy()
        LoginFrame(self)

    def show_main(self, role, label):
        for w in self.winfo_children():
            w.destroy()
        MainFrame(self, role, label)


class LoginFrame(tk.Frame):
    def __init__(self, root):
        super().__init__(root, bg=BG)
        self.pack(fill='both', expand=True)
        self._build()

    def _build(self):
        card = tk.Frame(self, bg=CARD, padx=44, pady=44)
        card.place(relx=.5, rely=.5, anchor='center')

        tk.Label(card, text='🏛️', bg=CARD, fg=TEXT, font=('Segoe UI', 36)).pack()
        tk.Label(card, text='Patrimônio UFPel', bg=CARD, fg=TEXT,
                 font=('Segoe UI', 17, 'bold')).pack(pady=(6, 2))
        tk.Label(card, text='Sistema de Gerenciamento de Bens Patrimoniais',
                 bg=CARD, fg=MUTED, font=('Segoe UI', 9)).pack(pady=(0, 28))

        self.u = self._entry(card, 'Usuário')
        self.p = self._entry(card, 'Senha', show='●')
        self.p.bind('<Return>', lambda _: self._login())

        self.err = tk.Label(card, text='', bg=CARD, fg=RED, font=('Segoe UI', 9))
        self.err.pack(pady=(0, 6))

        tk.Button(card, text='Entrar', bg=BLUE, fg=WHITE, relief='flat',
                  cursor='hand2', font=('Segoe UI', 11, 'bold'),
                  pady=9, command=self._login).pack(fill='x')

        tk.Label(card, text='Usuário: employee ou auditor',
                 bg=CARD, fg=BORDER, font=('Segoe UI', 8)).pack(pady=(18, 0))

    def _entry(self, parent, label, show=None):
        tk.Label(parent, text=label, bg=CARD, fg=MUTED,
                 font=('Segoe UI', 9)).pack(anchor='w')
        e = tk.Entry(parent, bg=PANEL, fg=TEXT, insertbackground=TEXT,
                     relief='flat', font=('Segoe UI', 11), width=30,
                     highlightthickness=1, highlightbackground=BORDER,
                     highlightcolor=BLUE, show=show or '')
        e.pack(fill='x', ipady=6, pady=(2, 14))
        return e

    def _login(self):
        role, password = self.u.get().strip().lower(), self.p.get().strip()
        if role not in ROLE_LABELS:
            self.err.config(text='Usuário deve ser "employee" ou "auditor".')
            return
        try:
            # The actual authentication IS this connection attempt: it
            # succeeds only if Postgres accepts this role/password pair.
            conn = psycopg2.connect(user=role, password=password, **DB)
            conn.close()
        except psycopg2.Error:
            self.err.config(text='Usuário ou senha incorretos.')
            return
        SESSION['user'], SESSION['password'] = role, password
        self.master.show_main(role, ROLE_LABELS[role])


class MainFrame(tk.Frame):
    def __init__(self, root, role, label):
        super().__init__(root, bg=BG)
        self.pack(fill='both', expand=True)
        self.role  = role
        self.label = label
        self.pages = {}
        self.active_btn = None
        self._build(root)

    def _build(self, root):
        top = tk.Frame(self, bg=PANEL, height=48)
        top.pack(fill='x')
        top.pack_propagate(False)
        tk.Label(top, text='  🏛️  Patrimônio UFPel', bg=PANEL, fg=TEXT,
                 font=('Segoe UI', 11, 'bold')).pack(side='left', pady=13)
        tk.Button(top, text='Sair  ⎋', bg=PANEL, fg=MUTED, relief='flat',
                  cursor='hand2', font=('Segoe UI', 9),
                  command=lambda: (SESSION.update(user=None, password=None),
                                    root.show_login())).pack(side='right', padx=12, pady=10)
        tk.Label(top, text=self.label + '  |  ', bg=PANEL, fg=MUTED,
                 font=('Segoe UI', 9)).pack(side='right', pady=14)

        body = tk.Frame(self, bg=BG)
        body.pack(fill='both', expand=True)

        side = tk.Frame(body, bg=PANEL, width=196)
        side.pack(side='left', fill='y')
        side.pack_propagate(False)

        tk.Label(side, text=self.label, bg=PANEL, fg=TEXT,
                 font=('Segoe UI', 10, 'bold')).pack(pady=(18, 2))
        tk.Frame(side, bg=BORDER, height=1).pack(fill='x', padx=14, pady=8)

        self.content = tk.Frame(body, bg=BG)
        self.content.pack(side='left', fill='both', expand=True)

        if self.role == 'employee':
            nav = [
                ('📋  Itens',                'items'),
                ('✅  Auditar Item',         'scan'),
                ('📝  Registrar Ocorrência',  'occurrence'),
                ('📍  Localização',           'location'),
                ('🕒  Histórico',             'history'),
                ('🏢  Inventário por Sala',   'rooms'),
            ]
            builders = {
                'items':      self._pg_items,
                'scan':     self._pg_scan,
                'occurrence': self._pg_occurrence,
                'location':   self._pg_location,
                'history':    self._pg_history,
                'rooms':      self._pg_rooms,
            }
        else:
            nav = [
                ('🔍  Auditoria Ativa',     'active'),
                ('▶️   Iniciar Auditoria',   'start'),
                ('✅  Auditar Item',         'scan'),
                ('🏁  Finalizar Auditoria',  'finalize'),
                ('📊  Resumo',              'summary'),
                ('📋  Visão Geral',         'overview'),
                ('📋  Itens',                'items'),
                ('➕  Cadastrar Item',        'create'),
                ('✏️   Atualizar Item',        'update'),
                ('🗑️   Remover Item',          'delete'),
                ('📝  Registrar Ocorrência',  'occurrence'),
                ('📍  Localização',           'location'),
                ('🕒  Histórico',             'history'),
                ('🏢  Inventário por Sala',   'rooms'),
            ]
            builders = {
                'active':   self._pg_active,
                'start':    self._pg_start,
                'scan':     self._pg_scan,
                'finalize': self._pg_finalize,
                'summary':  self._pg_summary,
                'overview': self._pg_overview,
                'items':      self._pg_items,
                'create':     self._pg_create,
                'update':     self._pg_update,
                'delete':     self._pg_delete,
                'occurrence': self._pg_occurrence,
                'location':   self._pg_location,
                'history':    self._pg_history,
                'rooms':      self._pg_rooms,
            }

        self.nav_btns = {}
        for lbl, key in nav:
            b = tk.Button(side, text=lbl, bg=PANEL, fg=MUTED, relief='flat',
                          cursor='hand2', font=('Segoe UI', 9), anchor='w',
                          padx=16, pady=9, command=lambda k=key: self._go(k))
            b.pack(fill='x')
            self.nav_btns[key] = b

        for key, fn in builders.items():
            pg = tk.Frame(self.content, bg=BG)
            fn(pg)
            self.pages[key] = pg

        self._go(nav[0][1])

    def _go(self, key):
        for pg in self.pages.values():
            pg.pack_forget()
        self.pages[key].pack(fill='both', expand=True)
        if self.active_btn:
            self.active_btn.config(bg=PANEL, fg=MUTED)
        self.active_btn = self.nav_btns[key]
        self.active_btn.config(bg=HOVER, fg=TEXT)
        fn = getattr(self, f'_refresh_{key}', None)
        if fn: fn()

    # ── UI HELPERS ────────────────────────────────────────────────────────────

    def _head(self, parent, title):
        tk.Label(parent, text=title, bg=BG, fg=TEXT,
                 font=('Segoe UI', 14, 'bold')).pack(anchor='w', padx=20, pady=(18, 4))
        tk.Frame(parent, bg=BORDER, height=1).pack(fill='x', padx=20, pady=(0, 10))

    def _banner(self, parent, text, color, fg='#86efac'):
        f = tk.Frame(parent, bg=color, padx=14, pady=10)
        f.pack(fill='x', padx=20, pady=(0, 12))
        tk.Label(f, text=text, bg=color, fg=fg,
                 font=('Segoe UI', 9), justify='left', wraplength=680).pack(anchor='w')

    def _tree(self, parent):
        wrap = tk.Frame(parent, bg=BG)
        wrap.pack(fill='both', expand=True, padx=20, pady=(0, 12))
        tv   = ttk.Treeview(wrap, show='headings', selectmode='browse')
        vsb  = ttk.Scrollbar(wrap, orient='vertical',   command=tv.yview)
        hsb  = ttk.Scrollbar(wrap, orient='horizontal', command=tv.xview)
        tv.configure(yscrollcommand=vsb.set, xscrollcommand=hsb.set)
        hsb.pack(side='bottom', fill='x')
        vsb.pack(side='right',  fill='y')
        tv.pack(fill='both', expand=True)
        return tv

    def _lbl(self, parent, text, row, col=0):
        tk.Label(parent, text=text, bg=BG, fg=MUTED,
                 font=('Segoe UI', 9)).grid(row=row*2, column=col, sticky='w',
                                            padx=(0, 24), pady=(8, 2))

    def _ent(self, parent, row, col=0, w=30):
        e = tk.Entry(parent, bg=CARD, fg=TEXT, insertbackground=TEXT, relief='flat',
                     font=('Segoe UI', 10), width=w, highlightthickness=1,
                     highlightbackground=BORDER, highlightcolor=BLUE)
        e.grid(row=row*2+1, column=col, sticky='ew', padx=(0, 24), ipady=5)
        return e

    def _combo(self, parent, row, values=(), col=0, w=28):
        c = ttk.Combobox(parent, state='readonly', width=w,
                         font=('Segoe UI', 10), values=values)
        c.grid(row=row*2+1, column=col, sticky='ew', padx=(0, 24), ipady=4)
        return c

    def _btn(self, parent, text, color, cmd):
        return tk.Button(parent, text=text, bg=color, fg=WHITE, relief='flat',
                         cursor='hand2', font=('Segoe UI', 10, 'bold'),
                         padx=14, pady=6, command=cmd)

    def _load(self, tv, sql, params=()):
        for r in tv.get_children():
            tv.delete(r)
        try:
            cols, rows = db_query(sql, params)
            tv.configure(columns=cols)
            for c in cols:
                tv.heading(c, text=c.replace('_', ' ').title())
                tv.column(c, width=max(90, len(c) * 11), minwidth=60)
            for row in rows:
                tv.insert('', 'end', values=[str(v) if v is not None else '' for v in row])
        except Exception as e:
            messagebox.showerror('Erro de Banco', str(e))

    def _cats(self):
        try:
            _, rows = db_query('SELECT id, category FROM Category ORDER BY category')
            return rows
        except:
            return []

    def _active_audit(self):
        try:
            _, rows = db_query(
                'SELECT id, startDate FROM Audition WHERE endDate IS NULL ORDER BY id DESC LIMIT 1')
            return rows[0] if rows else None
        except:
            return None

    def _pg_items(self, pg):
        self._head(pg, '📋 Itens Cadastrados')
        self._tv_items = self._tree(pg)

    def _refresh_items(self):
        self._load(self._tv_items,
            'SELECT tag, name, status, category, "dateofacquisition", description '
            'FROM ItemWithCategory ORDER BY tag')

    def _pg_create(self, pg):
        self._head(pg, '➕ Cadastrar Novo Item')
        form = tk.Frame(pg, bg=BG)
        form.pack(anchor='w', padx=20)
        self._lbl(form, 'Nome', 0)
        self._ci_name = self._ent(form, 0, w=36)
        self._lbl(form, 'Descrição', 1)
        self._ci_desc = self._ent(form, 1, w=52)
        self._lbl(form, 'Categoria', 2)
        self._ci_cat  = self._combo(form, 2, w=30)
        self._ci_cats = []

        def load_cats():
            self._ci_cats = self._cats()
            self._ci_cat['values'] = [c[1] for c in self._ci_cats]
            if self._ci_cats:
                self._ci_cat.current(0)

        def do_create():
            name = self._ci_name.get().strip()
            desc = self._ci_desc.get().strip()
            idx  = self._ci_cat.current()
            if not name or not desc or idx < 0:
                messagebox.showwarning('Atenção', 'Preencha todos os campos.')
                return
            type_id = self._ci_cats[idx][0]
            try:
                db_exec('CALL CreateItem(%s, %s, %s)', (name, desc, type_id))
                messagebox.showinfo('Sucesso', f'Item "{name}" cadastrado.')
                self._ci_name.delete(0, 'end')
                self._ci_desc.delete(0, 'end')
            except Exception as e:
                messagebox.showerror('Erro', str(e))

        row = tk.Frame(pg, bg=BG)
        row.pack(anchor='w', padx=20, pady=14)
        self._btn(row, '↺  Carregar Categorias', YELLOW, load_cats).pack(side='left', padx=(0, 8))
        self._btn(row, '✔  Cadastrar', GREEN, do_create).pack(side='left')

        self._refresh_create = load_cats

    def _pg_update(self, pg):
        self._head(pg, '✏️ Atualizar Item')
        top = tk.Frame(pg, bg=BG)
        top.pack(anchor='w', padx=20)
        self._lbl(top, 'Tag do Item', 0)
        self._ui_tag = self._ent(top, 0, w=12)

        form = tk.Frame(pg, bg=BG)
        form.pack(anchor='w', padx=20)
        self._lbl(form, 'Nome', 0)
        self._ui_name = self._ent(form, 0, w=36)
        self._lbl(form, 'Descrição', 1)
        self._ui_desc = self._ent(form, 1, w=52)
        self._lbl(form, 'Categoria', 2)
        self._ui_cat  = self._combo(form, 2, w=30)
        self._ui_cats = []

        def load():
            tag = self._ui_tag.get().strip()
            if not tag.isdigit():
                messagebox.showwarning('Atenção', 'Tag inválida.')
                return
            try:
                _, rows = db_query('SELECT name, description, type FROM Items WHERE tag = %s', (int(tag),))
                if not rows:
                    messagebox.showwarning('Atenção', f'Item {tag} não encontrado.')
                    return
                self._ui_name.delete(0, 'end'); self._ui_name.insert(0, rows[0][0])
                self._ui_desc.delete(0, 'end'); self._ui_desc.insert(0, rows[0][1])
                self._ui_cats = self._cats()
                self._ui_cat['values'] = [c[1] for c in self._ui_cats]
                ids = [c[0] for c in self._ui_cats]
                if rows[0][2] in ids:
                    self._ui_cat.current(ids.index(rows[0][2]))
            except Exception as e:
                messagebox.showerror('Erro', str(e))

        def do_update():
            tag  = self._ui_tag.get().strip()
            name = self._ui_name.get().strip()
            desc = self._ui_desc.get().strip()
            idx  = self._ui_cat.current()
            if not tag.isdigit() or not name or not desc or idx < 0:
                messagebox.showwarning('Atenção', 'Preencha todos os campos.')
                return
            try:
                db_exec('CALL UpdateItem(%s, %s, %s, %s)',
                        (int(tag), name, desc, self._ui_cats[idx][0]))
                messagebox.showinfo('Sucesso', f'Item #{tag} atualizado.')
            except Exception as e:
                messagebox.showerror('Erro', str(e))

        row = tk.Frame(pg, bg=BG)
        row.pack(anchor='w', padx=20, pady=14)
        self._btn(row, '🔍  Carregar', YELLOW, load).pack(side='left', padx=(0, 8))
        self._btn(row, '✔  Salvar',   GREEN,  do_update).pack(side='left')

    def _pg_delete(self, pg):
        self._head(pg, '🗑️ Remover Item')
        self._banner(pg,
            '⚠  Ação irreversível. Remove o item e todos os seus registros vinculados '
            '(ocorrências, localização e vínculos com auditorias).',
            '#2d1416', '#fca5a5')
        form = tk.Frame(pg, bg=BG)
        form.pack(anchor='w', padx=20)
        self._lbl(form, 'Tag do Item', 0)
        self._di_tag = self._ent(form, 0, w=12)

        self._di_info = tk.StringVar()
        tk.Label(pg, textvariable=self._di_info, bg=BG, fg=MUTED,
                 font=('Segoe UI', 9)).pack(anchor='w', padx=20, pady=6)

        def load():
            tag = self._di_tag.get().strip()
            if not tag.isdigit(): return
            try:
                _, rows = db_query('SELECT name, status FROM Items WHERE tag = %s', (int(tag),))
                self._di_info.set(f'  {rows[0][0]} — {rows[0][1]}' if rows else '  Não encontrado.')
            except Exception as e:
                messagebox.showerror('Erro', str(e))

        def do_delete():
            tag = self._di_tag.get().strip()
            if not tag.isdigit():
                messagebox.showwarning('Atenção', 'Tag inválida.')
                return
            if not messagebox.askyesno('Confirmar', f'Remover permanentemente o item #{tag}?'):
                return
            try:
                db_exec('CALL DeleteItem(%s)', (int(tag),))
                messagebox.showinfo('Sucesso', f'Item #{tag} removido.')
                self._di_tag.delete(0, 'end')
                self._di_info.set('')
            except Exception as e:
                messagebox.showerror('Erro', str(e))

        row = tk.Frame(pg, bg=BG)
        row.pack(anchor='w', padx=20, pady=14)
        self._btn(row, '🔍  Carregar', YELLOW, load).pack(side='left', padx=(0, 8))
        self._btn(row, '🗑  Remover',  RED,    do_delete).pack(side='left')

    def _pg_occurrence(self, pg):
        self._head(pg, '📝 Registrar Ocorrência')
        form = tk.Frame(pg, bg=BG)
        form.pack(anchor='w', padx=20)
        self._lbl(form, 'Tag do Item', 0)
        self._oc_tag  = self._ent(form, 0, w=12)
        self._lbl(form, 'Tipo', 1)
        self._oc_type = self._combo(form, 1, values=OCC_TYPES, w=28)
        self._oc_type.current(0)
        self._lbl(form, 'Descrição', 2)
        self._oc_desc = self._ent(form, 2, w=52)

        def do_register():
            tag  = self._oc_tag.get().strip()
            typ  = self._oc_type.get()
            desc = self._oc_desc.get().strip()
            if not tag.isdigit() or not desc:
                messagebox.showwarning('Atenção', 'Preencha todos os campos.')
                return
            try:
                db_exec('CALL OccurrencesProcedure(%s, %s, %s)', (int(tag), typ, desc))
                messagebox.showinfo('Sucesso', f'Ocorrência registrada para item #{tag}.')
                self._oc_tag.delete(0, 'end')
                self._oc_desc.delete(0, 'end')
            except Exception as e:
                messagebox.showerror('Erro', str(e))

        row = tk.Frame(pg, bg=BG)
        row.pack(anchor='w', padx=20, pady=14)
        self._btn(row, '✔  Registrar', GREEN, do_register).pack(side='left')

    def _pg_location(self, pg):
        self._head(pg, '📍 Localização dos Itens')
        self._tv_loc = self._tree(pg)

    def _refresh_location(self):
        self._load(self._tv_loc,
            'SELECT tag, name, status, building, room FROM ItemLocation ORDER BY building, room, tag')

    def _pg_history(self, pg):
        self._head(pg, '🕒 Histórico de Ocorrências')
        bar = tk.Frame(pg, bg=BG)
        bar.pack(fill='x', padx=20, pady=(0, 8))
        tk.Label(bar, text='Tag:', bg=BG, fg=MUTED, font=('Segoe UI', 9)).pack(side='left')
        self._hs_tag = tk.Entry(bar, bg=CARD, fg=TEXT, insertbackground=TEXT, relief='flat',
                                font=('Segoe UI', 10), width=10, highlightthickness=1,
                                highlightbackground=BORDER, highlightcolor=BLUE)
        self._hs_tag.pack(side='left', padx=8, ipady=4)
        self._tv_hist = self._tree(pg)

        def search():
            tag = self._hs_tag.get().strip()
            if tag and tag.isdigit():
                self._load(self._tv_hist,
                    'SELECT * FROM ItemOcurrenceHistory WHERE tag = %s ORDER BY date DESC, time DESC',
                    (int(tag),))
            else:
                self._refresh_history()

        self._btn(bar, '🔍 Buscar', BLUE, search).pack(side='left')
        self._btn(bar, 'Todos',     CARD, lambda: [self._hs_tag.delete(0,'end'), self._refresh_history()]
                  ).pack(side='left', padx=6)

    def _refresh_history(self):
        self._load(self._tv_hist,
            'SELECT * FROM ItemOcurrenceHistory ORDER BY date DESC, time DESC')

    def _pg_rooms(self, pg):
        self._head(pg, '🏢 Inventário por Sala')
        self._tv_rooms = self._tree(pg)

    def _refresh_rooms(self):
        self._load(self._tv_rooms,
            'SELECT * FROM RoomInventory ORDER BY building, room')

    def _pg_active(self, pg):
        self._head(pg, '🔍 Auditoria em Andamento')
        self._act_lbl = tk.StringVar()
        tk.Label(pg, textvariable=self._act_lbl, bg=BG, fg=MUTED,
                 font=('Segoe UI', 9)).pack(anchor='w', padx=20, pady=(0, 8))
        self._tv_active = self._tree(pg)

    def _refresh_active(self):
        a = self._active_audit()
        self._act_lbl.set(f'  Auditoria #{a[0]} — Iniciada em {a[1]}' if a
                          else '  Nenhuma auditoria em andamento.')
        self._load(self._tv_active, 'SELECT * FROM AuditionOcurring')

    def _pg_start(self, pg):
        self._head(pg, '▶️ Iniciar Nova Auditoria')
        self._banner(pg,
            'ℹ  Cria uma nova auditoria com a data atual e vincula automaticamente '
            'todos os itens com status "active" como itens a verificar.',
            '#0d1f12', '#86efac')
        self._st_result = tk.StringVar()
        tk.Label(pg, textvariable=self._st_result, bg=BG, fg=GREEN,
                 font=('Segoe UI', 9)).pack(anchor='w', padx=20, pady=4)

        def do_start():
            existing = self._active_audit()
            if existing:
                messagebox.showwarning('Atenção',
                    f'Já existe a auditoria #{existing[0]} em andamento.\nFinalize-a antes de iniciar uma nova.')
                return
            if not messagebox.askyesno('Confirmar', 'Iniciar nova auditoria com todos os itens ativos?'):
                return
            try:
                conn = get_conn()
                cur  = conn.cursor()
                cur.execute('CALL InitateAudition()')
                conn.commit()
                cur.execute(
                    'SELECT id, COUNT(*) FROM Audition JOIN ItemsToAudited '
                    'ON ItemsToAudited.audition = Audition.id '
                    'WHERE Audition.endDate IS NULL GROUP BY id')
                aid, count = cur.fetchone()
                conn.close()
                self._st_result.set(f'  ✔ Auditoria #{aid} iniciada com {count} itens vinculados.')
            except Exception as e:
                messagebox.showerror('Erro', str(e))

        row = tk.Frame(pg, bg=BG)
        row.pack(anchor='w', padx=20, pady=14)
        self._btn(row, '▶  Iniciar Auditoria', GREEN, do_start).pack(side='left')

    def _pg_scan(self, pg):
        self._head(pg, '✅ Auditar Item')
        self._sc_lbl = tk.StringVar()
        tk.Label(pg, textvariable=self._sc_lbl, bg=BG, fg=MUTED,
                 font=('Segoe UI', 9)).pack(anchor='w', padx=20, pady=(0, 10))

        form = tk.Frame(pg, bg=BG)
        form.pack(anchor='w', padx=20)
        self._lbl(form, 'Tag do Item', 0)
        self._sc_tag = self._ent(form, 0, w=12)

        self._sc_fb    = tk.StringVar()
        self._sc_fblbl = tk.Label(pg, textvariable=self._sc_fb, bg=BG,
                                  font=('Segoe UI', 9))
        self._sc_fblbl.pack(anchor='w', padx=20, pady=6)

        def do_scan():
            audit = self._active_audit()
            if not audit:
                messagebox.showwarning('Atenção', 'Nenhuma auditoria em andamento.')
                return
            tag = self._sc_tag.get().strip()
            if not tag.isdigit():
                messagebox.showwarning('Atenção', 'Tag inválida.')
                return
            tag = int(tag)
            try:
                conn = get_conn()
                cur  = conn.cursor()
                """ cur.execute('SELECT 1 FROM ItemsToAudited WHERE audition=%s AND item=%s', (audit[0], tag))
                if not cur.fetchone():
                    self._sc_fblbl.config(fg=RED)
                    self._sc_fb.set(f'  ✘  Item #{tag} não faz parte desta auditoria.')
                    conn.close(); return """
                cur.execute('SELECT 1 FROM AuditedItems WHERE audition=%s AND item=%s', (audit[0], tag))
                if cur.fetchone():
                    self._sc_fblbl.config(fg=MUTED)
                    self._sc_fb.set(f'  ℹ  Item #{tag} já foi auditado.')
                    conn.close(); return
                cur.execute('CALL AuditItem(%s)', (tag,))
                conn.commit()
                conn.close()
                self._sc_fblbl.config(fg=GREEN)
                self._sc_fb.set(f'  ✔  Item #{tag} marcado como encontrado.')
                self._sc_tag.delete(0, 'end')
            except Exception as e:
                messagebox.showerror('Erro', str(e))

        self._sc_tag.bind('<Return>', lambda _: do_scan())

        row = tk.Frame(pg, bg=BG)
        row.pack(anchor='w', padx=20, pady=14)
        self._btn(row, '✔  Confirmar', GREEN, do_scan).pack(side='left')

    def _refresh_scan(self):
        a = self._active_audit()
        self._sc_lbl.set(f'  Auditoria #{a[0]} — Iniciada em {a[1]}' if a
                         else '  Nenhuma auditoria em andamento.')
        self._sc_fb.set('')

    def _pg_finalize(self, pg):
        self._head(pg, '🏁 Finalizar Auditoria')
        self._banner(pg,
            '⚠  Preenche a data de encerramento, registra itens não encontrados como perdidos '
            'e gera ocorrências de "found" e "lost" para todos os itens da auditoria.',
            '#2d1416', '#fca5a5')
        self._fn_lbl    = tk.StringVar()
        self._fn_result = tk.StringVar()
        tk.Label(pg, textvariable=self._fn_lbl, bg=BG, fg=MUTED,
                 font=('Segoe UI', 9)).pack(anchor='w', padx=20, pady=(0, 6))
        tk.Label(pg, textvariable=self._fn_result, bg=BG, fg=GREEN,
                 font=('Segoe UI', 9)).pack(anchor='w', padx=20, pady=4)

        def do_finalize():
            audit = self._active_audit()
            if not audit:
                messagebox.showwarning('Atenção', 'Nenhuma auditoria em andamento.')
                return
            if not messagebox.askyesno('Confirmar', f'Finalizar auditoria #{audit[0]}?'):
                return
            try:
                conn = get_conn()
                cur  = conn.cursor()
                aid  = audit[0]
                cur.execute('CALL FinalizeAudition()')
                cur.execute('SELECT COUNT(*) FROM AuditedItems WHERE audition = %s', (aid,))
                found = cur.fetchone()[0]
                cur.execute('SELECT COUNT(*) FROM LostItems WHERE audition = %s', (aid,))
                lost = cur.fetchone()[0]
                conn.commit()
                conn.close()
                self._fn_result.set(
                    f'  ✔ Auditoria #{aid} finalizada — {found} encontrados, {lost} perdidos.')
            except Exception as e:
                messagebox.showerror('Erro', str(e))

        row = tk.Frame(pg, bg=BG)
        row.pack(anchor='w', padx=20, pady=14)
        self._btn(row, '🏁  Finalizar', RED, do_finalize).pack(side='left')

    def _refresh_finalize(self):
        a = self._active_audit()
        self._fn_lbl.set(f'  Auditoria #{a[0]} — Iniciada em {a[1]}' if a
                         else '  Nenhuma auditoria em andamento.')
        self._fn_result.set('')

    def _pg_summary(self, pg):
        self._head(pg, '📊 Resumo de Auditorias')
        self._tv_summary = self._tree(pg)

    def _refresh_summary(self):
        self._load(self._tv_summary,
            'SELECT * FROM AuditSummary ORDER BY id DESC')

    def _pg_overview(self, pg):
        self._head(pg, '📋 Visão Geral de Auditorias Concluídas')
        self._tv_overview = self._tree(pg)

    def _refresh_overview(self):
        self._load(self._tv_overview,
            'SELECT * FROM AuditionOverview ORDER BY "startdate" DESC')


if __name__ == '__main__':
    App().mainloop()