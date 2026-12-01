"""Build one installer per mod: patches against the user's own original files + manifest + config, compiled with the
C# compiler that ships with Windows.  Reads the backup folders, writes only inside repo_tools/out and the repo folder."""
import gzip, hashlib, json, os, struct, subprocess, sys

import numpy as np

MK = r"D:\SteamLibrary\steamapps\common\MK10"
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")
CSC = r"C:\Windows\Microsoft.NET\Framework64\v4.0.30319\csc.exe"
os.makedirs(OUT, exist_ok=True)


def back(mod, folder):
    return os.path.join(MK, "_Respaldo_mod_" + mod, folder)


MODS = [
    dict(slug="01-Raiden-Rayos-Rojos", exe="Instalar Raiden Rayos Rojos.exe", mod="Raiden",
         titulo='MOD RAIDEN "RAYOS ROJOS"  -  Mortal Kombat X (PC)',
         subtitulo="Rayos y efectos eléctricos de Raiden en rojo (pensado para Raiden Oscuro).",
         original=back("Raiden", "original"),
         files={"Char_Raiden_C_ScriptAssets.xxx": "Efectos de Raiden Oscuro",
                "TRAIT_Raiden1_ScriptAssets.xxx": "Efectos de las variaciones (1)",
                "TRAIT_Raiden2_ScriptAssets.xxx": "Efectos de las variaciones (2)",
                "TRAIT_Raiden3_ScriptAssets.xxx": "Efectos de las variaciones (3)"},
         variantes=[("1", "Rayos rojos", back("Raiden", "modificado"))]),
    dict(slug="02-Leatherface-The-Void", exe="Instalar Leatherface The Void.exe", mod="Leatherface",
         titulo='MOD LEATHERFACE "THE VOID"  -  Mortal Kombat X (PC)',
         subtitulo="Killer, Butcher y Pretty Lady en negro, con motosierra y martillo.",
         original=back("Leatherface", "original"),
         files={"CHAR_LeatherFace_A.xxx": "Traje Killer",
                "CHAR_LeatherFace_C.xxx": "Traje Butcher",
                "Char_LeatherFace_A_ScriptAssets.xxx": "Motosierra y martillo (Killer)",
                "Char_LeatherFace_C_ScriptAssets.xxx": "Motosierra y martillo (Butcher)",
                "CHAR_LeatherFace_B.xxx": "Traje Pretty Lady",
                "Char_LeatherFace_B_ScriptAssets.xxx": "Motosierra y martillo (Pretty Lady)",
                "TRAIT_LeatherFace3_ScriptAssets.xxx": "Sierra de la variación Pretty Lady"},
         variantes=[("1", "The Void", back("Leatherface", "modificado"))]),
    dict(slug="03-Liu-Kang-Dios-del-Fuego-y-Tatuajes", exe="Instalar Liu Kang.exe", mod="LiuKang",
         titulo="MOD LIU KANG (traje clásico)  -  Mortal Kombat X (PC)",
         subtitulo="Dos versiones del traje clásico: Dios del Fuego y la de ropa roja con tatuajes de color.",
         original=back("LiuKang", "original"),
         files={"CHAR_LiuKang_T.xxx": "Traje clásico de Liu Kang"},
         variantes=[("1", "Dios del Fuego", back("LiuKang", "modificado")),
                    ("2", "Ropa roja y negra con tatuajes de color", back("LiuKang", "modificado_tatuajes"))]),
    dict(slug="04-Jax-MK3-Tatuajes-y-Tenis", exe="Instalar Jax MK3.exe", mod="Jax",
         titulo="MOD JAX (traje MK3)  -  Mortal Kombat X (PC)",
         subtitulo="Brazos humanos con tatuajes, gorro, vaqueros, reloj y cadena. Con o sin tenis.",
         original=back("Jax", "original"),
         files={"CHAR_Jax_Y.xxx": "Traje MK3 de Jax"},
         variantes=[("1", "Sin bolsillos y con tenis (recomendada)", back("Jax", "modificado_tenis")),
                    ("2", "Con bolsillos y botas", back("Jax", "modificado"))]),
]


def sha(data):
    return hashlib.sha256(data).hexdigest()


def segments(a, b):
    """changed ranges between two equally long files; changes closer than 48 bytes are merged"""
    assert len(a) == len(b)
    idx = np.flatnonzero(np.frombuffer(a, np.uint8) != np.frombuffer(b, np.uint8))
    if len(idx) == 0:
        return []
    cut = np.flatnonzero(np.diff(idx) > 48)
    starts = idx[np.concatenate([[0], cut + 1])]
    ends = idx[np.concatenate([cut, [len(idx) - 1]])] + 1
    return list(zip(starts.tolist(), ends.tolist()))


def build(mod):
    work = os.path.join(OUT, mod["slug"])
    os.makedirs(work, exist_ok=True)
    manifest, resources, config = [], [], []
    config += ["titulo|" + mod["titulo"], "subtitulo|" + mod["subtitulo"], "respaldo|_Respaldo_mod_" + mod["mod"]]
    for vid, vname, vdir in mod["variantes"]:
        config.append("variante|%s|%s" % (vid, vname))
    for name, label in mod["files"].items():
        original = open(os.path.join(mod["original"], name), "rb").read()
        for vid, vname, vdir in mod["variantes"]:
            modded = open(os.path.join(vdir, name), "rb").read()
            seg = segments(original, modded)
            blob = bytearray()
            for start, end in seg:
                data = modded[start:end]
                zeros = not any(data) if len(data) < 64 else data.count(0) == len(data)
                blob += struct.pack("<qiB", start, len(data), 0 if zeros else 1) + (b"" if zeros else data)
            packed = gzip.compress(struct.pack("<i", len(seg)) + bytes(blob), 6)
            path = os.path.join(work, "%s__%s.parche" % (vid, name))
            open(path, "wb").write(packed)
            resources.append("/resource:%s,%s__%s.parche" % (path, vid, name))
            manifest.append("|".join([name, vid, sha(original), sha(modded), label]))
            print("  %-40s variante %s: %d tramos, parche %.2f MB" % (name, vid, len(seg), len(packed) / 1e6))
    mpath, cpath = os.path.join(work, "manifiesto.txt"), os.path.join(work, "config.txt")
    open(mpath, "w", encoding="utf-8", newline="\n").write("\n".join(manifest) + "\n")
    open(cpath, "w", encoding="utf-8", newline="\n").write("\n".join(config) + "\n")
    resources += ["/resource:%s,manifiesto" % mpath, "/resource:%s,config" % cpath]
    exe = os.path.join(work, mod["exe"])
    run = subprocess.run([CSC, "/nologo", "/codepage:65001", "/target:exe", "/platform:anycpu", "/optimize+",
                          "/out:" + exe, *resources, os.path.join(HERE, "Instalador.cs")],
                         capture_output=True, text=True, errors="replace")
    print("  compiler exit", run.returncode, run.stdout.strip(), run.stderr.strip())
    assert run.returncode == 0
    print("  %s: %.2f MB" % (mod["exe"], os.path.getsize(exe) / 1e6))


if __name__ == "__main__":
    only = sys.argv[1:]
    for m in MODS:
        if only and m["slug"] not in only:
            continue
        print(m["slug"])
        build(m)
    json.dump([{k: v for k, v in m.items() if k in ("slug", "exe", "mod", "files", "original")} |
               {"variantes": [(a, b, c) for a, b, c in m["variantes"]]} for m in MODS],
              open(os.path.join(OUT, "mods.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
