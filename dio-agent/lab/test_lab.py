import app
import app_corrigido

SENHA = "senha-de-laboratorio"
CASOS = [
    ("login legítimo", "admin", SENHA),
    ("senha errada", "admin", "errada"),
    ("injeção no usuário", "admin' --", "qualquer"),
    ("injeção na senha", "x", "' OR '1'='1"),
]

for modulo in (app, app_corrigido):
    print(f"== {modulo.__name__}.py")
    db = modulo.criar_banco()
    for rotulo, nome, senha in CASOS:
        liberado = modulo.login(db, nome, senha)
        print(f"  {rotulo:<20} -> {'LIBERADO' if liberado else 'negado'}")
        if modulo is app_corrigido:
            assert liberado == (rotulo == "login legítimo"), rotulo
