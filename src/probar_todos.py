"""Run every installer against throw-away fake game folders made of copies. The real game is never passed to them."""
import filecmp, json, os, shutil, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")
mods = json.load(open(os.path.join(OUT, "mods.json"), encoding="utf-8"))
made, failures = [], []


def en_juego(game, name):
    """where the installer expects that file: combat scripts (.mko) in MKScript, everything else in Asset"""
    return os.path.join(game, "MKScript" if name.endswith(".mko") else "Asset", name)


def check(label, ok, out=""):
    print(("   OK    " if ok else "   FALLO ") + label)
    if not ok:
        failures.append(label)
        print(out)


ONLY = sys.argv[1:]  # optional: slugs to test (default: all)
for mod in mods:
    if ONLY and mod["slug"] not in ONLY:
        continue
    exe = os.path.join(OUT, mod["slug"], mod["exe"])
    names = list(mod["files"])
    folder = {v[0]: v[2] for v in mod["variantes"]}
    backup_name = "_Respaldo_mod_" + mod["mod"]
    print(mod["slug"], "| archivos:", len(names), "| variantes:", len(folder))

    def reset():
        game = tempfile.mkdtemp(prefix="juego_falso_", dir=HERE)
        made.append(game)
        for part in ("Asset", "MKScript", "Binaries"):
            os.makedirs(os.path.join(game, part))
        for n in names:
            shutil.copy(os.path.join(mod["original"], n), en_juego(game, n))
        return game

    def run(game, action, variant=None):
        cmd = [exe, "--juego", game, "--accion", action] + (["--variante", variant] if variant else [])
        r = subprocess.run(cmd, capture_output=True, timeout=600)
        return r.returncode, r.stdout.decode("utf-8", "replace")

    def same(game, where):
        return all(filecmp.cmp(en_juego(game, n), os.path.join(where, n), shallow=False) for n in names)

    first = list(folder)[0]
    game = reset()
    code, out = run(game, "instalar", first)
    check("instala la variante %s y deja los archivos idénticos a las copias verificadas" % first,
          code == 0 and same(game, folder[first]), out)
    backups = os.path.join(game, backup_name, "original")
    check("crea respaldos idénticos a los originales",
          all(filecmp.cmp(os.path.join(backups, n), os.path.join(mod["original"], n), shallow=False) for n in names))
    code, out = run(game, "instalar", first)
    check("instalar dos veces no cambia nada", code == 0 and "ya estaba" in out and same(game, folder[first]), out)
    code, out = run(game, "estado")
    check("el estado muestra todos los archivos con mod", code == 0 and out.count("CON MOD") == len(names), out)
    for other in list(folder)[1:]:
        code, out = run(game, "instalar", other)
        check("cambiar a la variante %s deja las copias de esa variante" % other, code == 0 and same(game, folder[other]), out)
        code, out = run(game, "instalar", first)
        check("y volver a la variante %s" % first, code == 0 and same(game, folder[first]), out)
    code, out = run(game, "quitar")
    check("quitar devuelve los originales exactos", code == 0 and same(game, mod["original"]), out)
    code, out = run(game, "quitar")
    check("quitar otra vez avisa que ya están los originales", code == 0 and "Ya estaban" in out, out)

    game = reset()
    victim = en_juego(game, names[-1])
    with open(victim, "r+b") as fh:
        fh.seek(1000)
        fh.write(b"otra version")
    tampered = open(victim, "rb").read()
    code, out = run(game, "instalar", first)
    others = all(filecmp.cmp(en_juego(game, n), os.path.join(mod["original"], n), shallow=False) for n in names[:-1])
    check("con un archivo desconocido se niega y no cambia ninguno", code == 1 and others and open(victim, "rb").read() == tampered, out)

    game = reset()
    run(game, "instalar", first)
    victim = en_juego(game, names[-1])
    with open(victim, "r+b") as fh:
        fh.seek(1000)
        fh.write(b"actualizacion")
    updated = open(victim, "rb").read()
    code, out = run(game, "quitar")
    check("al quitar no pisa un archivo que cambió después", code == 2 and open(victim, "rb").read() == updated, out)

    game = reset()
    run(game, "instalar", first)
    os.remove(os.path.join(game, backup_name, "original", names[0]))
    code, out = run(game, "quitar")
    check("sin respaldo avisa en lugar de dar por hecho que quedó bien", code == 2 and "Sin respaldo" in out, out)

    game = reset()
    locked = en_juego(game, names[-1])
    os.chmod(locked, 0o444)
    code, out = run(game, "instalar", first)
    os.chmod(locked, 0o666)
    check("si no puede escribir un archivo, deja todo como estaba", code == 1 and same(game, mod["original"]), out)

    game = reset()
    menu = "%d\r\n0\r\n" % (len(folder) + 2)
    r = subprocess.run([exe, "--juego", game], input=menu.encode(), capture_output=True, timeout=600)
    text = r.stdout.decode("utf-8", "replace")
    check("el menú abre, muestra el estado y sale",
          r.returncode == 0 and text.count("original") >= len(names) and "Elige una opción" in text, text)
    game = reset()
    r = subprocess.run([exe, "--juego", game], input=b"1\r\n0\r\n", capture_output=True, timeout=600)
    check("desde el menú, la opción 1 instala", r.returncode == 0 and same(game, folder[first]), r.stdout.decode("utf-8", "replace"))
    if len(folder) > 1:
        print(text)

# two different mods on the same file: only one at a time, never replaced silently
for a in mods:
    for b in mods:
        if a is b or a["mod"] != b["mod"] or (ONLY and a["slug"] not in ONLY):
            continue
        print("%s  <->  %s (mismo archivo)" % (a["slug"], b["slug"]))
        exe_a, exe_b = (os.path.join(OUT, m["slug"], m["exe"]) for m in (a, b))
        name = list(a["files"])[0]
        file_a, file_b = a["variantes"][0][2], b["variantes"][0][2]
        backup_name = "_Respaldo_mod_" + a["mod"]

        def fresh():
            g = tempfile.mkdtemp(prefix="juego_falso_", dir=HERE)
            made.append(g)
            for part in ("Asset", "MKScript", "Binaries"):
                os.makedirs(os.path.join(g, part))
            for extra in sorted(set(a["files"]) | set(b["files"])):          # every file either mod touches
                shutil.copy(os.path.join(a["original"], extra), en_juego(g, extra))
            return g

        def go(g, exe_, *extra, stdin=None):
            cmd = [exe_] + (["--juego", g] + list(extra) if stdin is None else ["--juego", g])
            r = subprocess.run(cmd, input=stdin, capture_output=True, timeout=600)
            return r.returncode, r.stdout.decode("utf-8", "replace")

        def is_(g, src):
            return filecmp.cmp(en_juego(g, name), os.path.join(src, name), shallow=False)

        g = fresh()
        go(g, exe_a, "--accion", "instalar")
        code, out = go(g, exe_b, "--accion", "instalar")
        check("sin confirmar, el otro mod no reemplaza al instalado", code == 1 and is_(g, file_a), out)
        code, out = go(g, exe_b, "--accion", "instalar", "--reemplazar")
        check("con --reemplazar cambia de un mod al otro", code == 0 and is_(g, file_b), out)
        code, out = go(g, exe_a, "--accion", "estado")
        check("el estado reconoce al otro mod", "OTRO MOD" in out and b["corto"] in out, out)
        code, out = go(g, exe_a, "--accion", "quitar")
        # the shared suit stays with the other mod; a file only this mod owns (its own fire) may be restored
        shared = [n for n in b["files"] if n in a["files"]]
        check("quitar un mod no quita al otro", code == 0 and is_(g, file_b) and
              all(filecmp.cmp(en_juego(g, n), os.path.join(file_b, n), shallow=False) for n in shared), out)
        code, out = go(g, exe_b, "--accion", "quitar")
        check("el otro mod se quita con su propio instalador", code == 0 and is_(g, a["original"]) and
              all(filecmp.cmp(en_juego(g, n), os.path.join(b["original"], n), shallow=False) for n in b["files"]), out)
        g = fresh()
        go(g, exe_a, "--accion", "instalar")
        code, out = go(g, exe_b, stdin=b"1\r\nn\r\n0\r\n")
        check("en el menú, contestar n conserva el mod instalado", code == 0 and is_(g, file_a), out)
        code, out = go(g, exe_b, stdin=b"1\r\ns\r\n0\r\n")
        check("en el menú, contestar s reemplaza el mod", code == 0 and is_(g, file_b), out)

for game in made:
    shutil.rmtree(game, ignore_errors=True)
print("carpetas de prueba creadas:", len(made), "| quedan sin borrar:", sum(os.path.exists(g) for g in made))
print("RESULTADO:", "todo correcto" if not failures else "%d fallos: %s" % (len(failures), failures))
sys.exit(1 if failures else 0)
