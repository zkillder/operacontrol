"""
Execute UMA VEZ se você já tinha um banco com senhas em texto puro.
"""
import sqlite3, os
from werkzeug.security import generate_password_hash

DB = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'despacho.db')
conn = sqlite3.connect(DB); conn.row_factory = sqlite3.Row
ok = 0
for u in conn.execute('SELECT id,nome,senha FROM consultores').fetchall():
    if not (u['senha'].startswith('pbkdf2:') or u['senha'].startswith('scrypt:')):
        conn.execute('UPDATE consultores SET senha=? WHERE id=?', (generate_password_hash(u['senha']), u['id']))
        print(f'  ✔ {u["nome"]} migrado'); ok += 1
    else:
        print(f'  ✓ {u["nome"]} já com hash')
conn.commit(); conn.close()
print(f'\n{ok} senha(s) convertida(s).')
