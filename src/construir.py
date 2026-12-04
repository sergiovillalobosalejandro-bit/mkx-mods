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
         corto="Leatherface negro mate",
         titulo='MOD LEATHERFACE "THE VOID"  -  Mortal Kombat X (PC)',
         subtitulo="Killer, Butcher y Pretty Lady en negro, con motosierra y martillo.",
         original=back("Leatherface", "original"),
         files={"CHAR_LeatherFace_A.xxx": "Traje Killer",
                "CHAR_LeatherFace_C.xxx": "Traje Butcher",
                "Char_LeatherFace_A_ScriptAssets.xxx": "Motosierra y martillo (Killer)",
                "Char_LeatherFace_C_ScriptAssets.xxx": "Motosierra y martillo (Butcher)",
                "CHAR_LeatherFace_B.xxx": "Traje Pretty Lady",
                "Char_LeatherFace_B_ScriptAssets.xxx": "Motosierra y martillo (Pretty Lady)",
                "TRAIT_LeatherFace3_ScriptAssets.xxx": "Sierra de la variación Pretty Lady",
                "UI_PS_LEATHERFACE_SCRIPTASSETS.xxx": "Armas en la pantalla de selección"},
         variantes=[("1", "The Void", back("Leatherface", "modificado"))]),
    dict(slug="03-Liu-Kang-Dios-del-Fuego", exe="Instalar Liu Kang Dios del Fuego.exe", mod="LiuKang",
         corto="Liu Kang Dios del Fuego",
         titulo="MOD LIU KANG DIOS DEL FUEGO (traje clásico)  -  Mortal Kombat X (PC)",
         subtitulo="El traje clásico de Liu Kang con el aspecto de Dios del Fuego, ojos azules y fuego azul.",
         original=back("LiuKang", "original"),
         files={"CHAR_LiuKang_T.xxx": "Traje clásico de Liu Kang",
                "Char_LiuKang_T_ScriptAssets.xxx": "Fuego azul del traje clásico"},
         variantes=[("1", "Dios del Fuego con ojos azules, fuego azul y rayos", back("LiuKang", "modificado_dios_rayos"))]),
    dict(slug="04-Liu-Kang-Tatuajes", exe="Instalar Liu Kang Tatuajes.exe", mod="LiuKang",
         corto="Liu Kang Tatuajes",
         titulo="MOD LIU KANG TATUAJES (traje clásico)  -  Mortal Kombat X (PC)",
         subtitulo="El traje clásico de Liu Kang con ropa roja y negra y tatuajes de color.",
         original=back("LiuKang", "original"),
         files={"CHAR_LiuKang_T.xxx": "Traje clásico de Liu Kang"},
         variantes=[("1", "Ropa roja y negra con tatuajes de color", back("LiuKang", "modificado_tatuajes"))]),
    dict(slug="05-Jax-MK3-Tatuajes-y-Tenis", exe="Instalar Jax MK3.exe", mod="Jax",
         titulo="MOD JAX (traje MK3)  -  Mortal Kombat X (PC)",
         subtitulo="Brazos humanos con tatuajes, gorro, vaqueros, reloj y cadena. Con o sin tenis.",
         original=back("Jax", "original"),
         files={"CHAR_Jax_Y.xxx": "Traje MK3 de Jax"},
         variantes=[("1", "Sin bolsillos y con tenis (recomendada)", back("Jax", "modificado_tenis")),
                    ("2", "Con bolsillos y botas", back("Jax", "modificado"))]),
    dict(slug="06-Liu-Kang-The-Void", exe="Instalar Liu Kang The Void.exe", mod="LiuKang_Void",
         corto="Liu Kang The Void",
         titulo='MOD LIU KANG "THE VOID" (Emperador Oscuro y Retornado)  -  Mortal Kombat X (PC)',
         subtitulo="Los trajes Emperador Oscuro y Retornado de Liu Kang en negro mate.",
         original=back("LiuKang_Void", "original"),
         files={"CHAR_LiuKang_C.xxx": "Traje Emperador Oscuro",
                "CHAR_LiuKang_E.xxx": "Traje Retornado"},
         variantes=[("1", "The Void", back("LiuKang_Void", "modificado_trajes"))]),
    dict(slug="07-Liu-Kang-Traje-Azul-y-Proyectiles", exe="Instalar Liu Kang Azul.exe", mod="LiuKang_Azul",
         corto="Liu Kang Azul",
         titulo="MOD LIU KANG AZUL (traje por defecto y proyectiles azules)  -  Mortal Kombat X (PC)",
         subtitulo="Traje por defecto nuevo, playera negra y pantalón gris, y proyectiles y fuego en azul.",
         original=back("LiuKang_Azul", "original"),
         files={"CHAR_LiuKang_A.xxx": "Traje por defecto de Liu Kang",
                "Char_LiuKang_A_ScriptAssets.xxx": "Efectos de fuego del traje por defecto",
                "TRAIT_LiuKang1_ScriptAssets.xxx": "Fuego azul de Flame Fist",
                "TRAIT_LiuKang2_ScriptAssets.xxx": "Fuego azul de Dragon's Fire",
                "TRAIT_LiuKang3_ScriptAssets.xxx": "Fuego azul de Dualist"},
         variantes=[("1", "Traje y proyectiles azules con rayos", back("LiuKang_Azul", "modificado_todo_rayos"))]),
    dict(slug="08-Shinnok-Corrupto", exe="Instalar Shinnok Corrupto.exe", mod="Shinnok_Corrupto",
         corto="Shinnok Corrupto",
         titulo="MOD SHINNOK CORRUPTO (en lugar del traje por defecto)  -  Mortal Kombat X (PC)",
         subtitulo="El cuerpo del jefe Shinnok corrupto, jugable, en lugar del traje por defecto de Shinnok.",
         original=back("Shinnok_Corrupto", "original"),
         files={"CHAR_Shinnok_A.xxx": "Traje por defecto de Shinnok"},
         variantes=[("1", "Con brillo en las venas, ojos y pecho (recomendada)", back("Shinnok_Corrupto", "injerto_con_brillo")),
                    ("2", "Rojos pintados, sin brillo", back("Shinnok_Corrupto", "injerto_con_rojos"))]),
    dict(slug="09-Reptile-Poderes-Rojos", exe="Instalar Reptile Poderes Rojos.exe", mod="Reptile_Rojo",
         corto="Reptile Poderes Rojos",
         titulo="MOD REPTILE PODERES ROJOS  -  Mortal Kombat X (PC)",
         subtitulo="Ácido y escupitajo rojo-naranja, pantalla Basilisk roja y baba roja en intro y victoria.",
         original=back("Reptile_Rojo", "original"),
         files={"Char_Reptile_H_ScriptAssets.xxx": "Poderes del traje Kraken",
                "TRAIT_Reptile2_ScriptAssets.xxx": "Efectos de la variación Nimble",
                "TRAIT_Reptile2.mko": "Pantalla Basilisk en rojo (Nimble)",
                "Reptile_CharIntro_MapAssets.xxx": "Baba roja de la intro",
                "Reptile_Victory_MapAssets.xxx": "Baba roja de la victoria"},
         variantes=[("1", "Poderes y baba en rojo", back("Reptile_Rojo", "modificado"))]),
    # comparte los 7 archivos con el mod 02: las armas son las mismas, los trajes llevan el modelo nuevo
    dict(slug="10-Leatherface-The-Void-3D", exe="Instalar Leatherface The Void 3D.exe", mod="Leatherface",
         corto="Leatherface The Void 3D",
         titulo='MOD LEATHERFACE "THE VOID" 3D  -  Mortal Kombat X (PC)',
         subtitulo="Modelo nuevo con abrigo largo en los tres trajes, motosierra y martillo negros.",
         original=back("Leatherface", "original"),
         files={"CHAR_LeatherFace_A.xxx": "Traje Killer",
                "CHAR_LeatherFace_C.xxx": "Traje Butcher",
                "Char_LeatherFace_A_ScriptAssets.xxx": "Motosierra y martillo (Killer)",
                "Char_LeatherFace_C_ScriptAssets.xxx": "Motosierra y martillo (Butcher)",
                "CHAR_LeatherFace_B.xxx": "Traje Pretty Lady",
                "Char_LeatherFace_B_ScriptAssets.xxx": "Motosierra y martillo (Pretty Lady)",
                "TRAIT_LeatherFace3_ScriptAssets.xxx": "Sierra de la variación Pretty Lady",
                "UI_PS_LEATHERFACE_SCRIPTASSETS.xxx": "Armas en la pantalla de selección"},
         variantes=[("1", "The Void con modelo 3D", back("Leatherface", "modificado_modelo3d"))]),
    # pintado desde cero sobre las hojas de MKX; no lleva nada de otros juegos
    dict(slug="11-Kung-Lao-Repintado", exe="Instalar Kung Lao Repintado.exe", mod="KungLao_Inspirado",
         corto="Kung Lao Repintado",
         titulo="MOD KUNG LAO REPINTADO (traje Retornado)  -  Mortal Kombat X (PC)",
         subtitulo="El traje Retornado de Kung Lao en azul oscuro, oro y turquesa, con ojos turquesa.",
         original=back("KungLao_Inspirado", "original"),
         files={"CHAR_KungLao_C.xxx": "Traje Retornado de Kung Lao"},
         variantes=[("1", "Kung Lao repintado", back("KungLao_Inspirado", "modificado"))]),
    # malla y pintura propias sobre el traje clásico; el diseño está calcado a ojo del traje de vendas de MK9
    dict(slug="12-Mileena-Vendas", exe="Instalar Mileena Vendas.exe", mod="Mileena_Vendas",
         corto="Mileena Vendas",
         titulo="MOD MILEENA VENDAS (traje clásico)  -  Mortal Kombat X (PC)",
         subtitulo="El traje clásico de Mileena convertido en un traje de vendas como el de MK9, sin máscara.",
         original=back("Mileena_Vendas", "original"),
         files={"CHAR_Mileena_M.xxx": "Traje clásico de Mileena"},
         variantes=[("1", "Traje de vendas", back("Mileena_Vendas", "modificado"))]),
    # solo apariencia: cambia el traje (.xxx); el guion de combate queda original, sin fuego
    dict(slug="13-Scorpion-Calavera", exe="Instalar Scorpion Calavera.exe", mod="Scorpion_Calavera",
         corto="Scorpion Calavera",
         titulo="MOD SCORPION CALAVERA (traje de torneo)  -  Mortal Kombat X (PC)",
         subtitulo="La cabeza de Scorpion convertida en una calavera de hueso claro, sin fuego.",
         original=back("Scorpion_Calavera", "original"),
         files={"CHAR_Scorpion_N.xxx": "Traje de torneo de Scorpion"},
         variantes=[("1", "Calavera de hueso claro", back("Scorpion_Calavera", "modificado_clasico"))]),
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
    otros = []
    for other in MODS:
        if other is mod or other["mod"] != mod["mod"]:
            continue
        for name in mod["files"]:
            if name in other["files"]:
                for vid, vname, vdir in other["variantes"]:
                    otros.append("|".join([name, sha(open(os.path.join(vdir, name), "rb").read()), other["corto"]]))
    mpath, cpath = os.path.join(work, "manifiesto.txt"), os.path.join(work, "config.txt")
    open(mpath, "w", encoding="utf-8", newline="\n").write("\n".join(manifest) + "\n")
    open(cpath, "w", encoding="utf-8", newline="\n").write("\n".join(config) + "\n")
    resources += ["/resource:%s,manifiesto" % mpath, "/resource:%s,config" % cpath]
    if otros:
        opath = os.path.join(work, "otros.txt")
        open(opath, "w", encoding="utf-8", newline="\n").write("\n".join(otros) + "\n")
        resources.append("/resource:%s,otros" % opath)
        print("  reconoce %d versión(es) de otro mod sobre el mismo archivo" % len(otros))
    exe = os.path.join(work, mod["exe"])
    # metadatos normales de un programa (título, producto, versión): aparecen en las propiedades del .exe
    info = os.path.join(work, "AssemblyInfo.cs")
    title = mod.get("corto", mod["slug"].split("-", 1)[1].replace("-", " "))
    open(info, "w", encoding="utf-8", newline="\n").write(
        "using System.Reflection;\n"
        '[assembly: AssemblyTitle("Instalador - %s")]\n' % title
        + '[assembly: AssemblyDescription("%s")]\n' % mod["subtitulo"].replace('"', "'")
        + '[assembly: AssemblyProduct("Mods visuales para Mortal Kombat X")]\n'
        '[assembly: AssemblyCompany("Proyecto de aficionado")]\n'
        '[assembly: AssemblyCopyright("Sin afiliacion con los duenos de Mortal Kombat")]\n'
        '[assembly: AssemblyVersion("1.1.0.0")]\n'
        '[assembly: AssemblyFileVersion("1.1.0.0")]\n')
    run = subprocess.run([CSC, "/nologo", "/codepage:65001", "/target:exe", "/platform:anycpu", "/optimize+",
                          "/out:" + exe, *resources, os.path.join(HERE, "Instalador.cs"), info],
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
    json.dump([{k: v for k, v in m.items() if k in ("slug", "exe", "mod", "files", "original", "corto")} |
               {"variantes": [(a, b, c) for a, b, c in m["variantes"]]} for m in MODS],
              open(os.path.join(OUT, "mods.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
