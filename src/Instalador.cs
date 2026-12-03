// Instalador de mods visuales para Mortal Kombat X (PC, Steam).
// No trae archivos completos del juego: aplica parches sobre los originales del usuario,
// solo si coinciden exactamente (SHA-256), y guarda una copia antes de tocar nada.
// Cada ejecutable lleva su propia configuracion, su lista de archivos y sus parches como recursos.
// Compilado con el compilador de C# que incluye Windows (C# 5), sin dependencias.
using System;
using System.Collections.Generic;
using System.Diagnostics;
using System.IO;
using System.IO.Compression;
using System.Reflection;
using System.Security.Cryptography;
using System.Text;
using System.Text.RegularExpressions;

internal static class Instalador
{
    private sealed class Archivo
    {
        public string Nombre;
        public string Descripcion;
        public string HashOriginal;
        public Dictionary<string, string> HashPorVariante = new Dictionary<string, string>();
        // versiones de OTROS mods que usan este mismo archivo: huella -> nombre del otro mod
        public Dictionary<string, string> Otros = new Dictionary<string, string>();
    }

    private sealed class Variante
    {
        public string Id;
        public string Nombre;
    }

    private enum Estado { Original, ConMod, OtroMod, Desconocido, NoExiste }

    private static List<Archivo> archivos;
    private static List<Variante> variantes;
    private static Dictionary<string, string> config;
    private static bool interactivoGlobal;
    private static bool reemplazar;

    private static int Main(string[] args)
    {
        try { Console.OutputEncoding = Encoding.UTF8; } catch (IOException) { }
        string juego = null, accion = null, variante = null;
        for (int i = 0; i < args.Length; i++)
        {
            if (args[i] == "--juego" && i + 1 < args.Length) juego = args[++i];
            else if (args[i] == "--accion" && i + 1 < args.Length) accion = args[++i];
            else if (args[i] == "--variante" && i + 1 < args.Length) variante = args[++i];
            else if (args[i] == "--reemplazar") reemplazar = true;
        }
        bool interactivo = accion == null;
        interactivoGlobal = interactivo;
        int codigo = 0;
        try
        {
            LeerDatos();
            Console.WriteLine();
            Console.WriteLine("  " + config["titulo"]);
            Console.WriteLine("  " + config["subtitulo"]);
            Console.WriteLine();

            if (juego == null) juego = BuscarJuego();
            if (juego == null && interactivo) juego = PedirCarpeta();
            if (juego == null || !EsCarpetaDelJuego(juego))
                throw new InvalidOperationException("No encontré la carpeta del juego (la que contiene Asset y Binaries).");
            Console.WriteLine("  Juego: " + juego);

            if (!interactivo)
            {
                if (variante == null) variante = variantes[0].Id;
                codigo = Ejecutar(juego, accion, variante);
            }
            else
            {
                while (true)
                {
                    Console.WriteLine();
                    for (int i = 0; i < variantes.Count; i++)
                        Console.WriteLine("  " + (i + 1) + ") " + (variantes.Count == 1 ? "Instalar el mod" : "Instalar: " + variantes[i].Nombre));
                    int quitar = variantes.Count + 1;
                    Console.WriteLine("  " + quitar + ") Quitar el mod (volver a los originales)");
                    Console.WriteLine("  " + (quitar + 1) + ") Ver el estado");
                    Console.WriteLine("  0) Salir");
                    Console.Write("  Elige una opción y pulsa Enter: ");
                    string opcion = (Console.ReadLine() ?? "0").Trim();
                    if (opcion == "0") break;
                    int n;
                    if (!int.TryParse(opcion, out n)) continue;
                    try
                    {
                        if (n >= 1 && n <= variantes.Count) Ejecutar(juego, "instalar", variantes[n - 1].Id);
                        else if (n == quitar) Ejecutar(juego, "quitar", null);
                        else if (n == quitar + 1) Ejecutar(juego, "estado", null);
                    }
                    catch (Exception ex) { MostrarError(ex); }
                }
            }
        }
        catch (Exception ex)
        {
            MostrarError(ex);
            codigo = 1;
            if (interactivo)
            {
                Console.WriteLine("  Pulsa Enter para cerrar.");
                Console.ReadLine();
            }
        }
        return codigo;
    }

    private static void MostrarError(Exception ex)
    {
        Console.WriteLine();
        Console.WriteLine("  ERROR: " + ex.Message);
        if (ex is UnauthorizedAccessException)
            Console.WriteLine("  Prueba con clic derecho > Ejecutar como administrador.");
    }

    private static int Ejecutar(string juego, string accion, string variante)
    {
        Console.WriteLine();
        if (accion == "estado")
        {
            foreach (Archivo a in archivos)
            {
                string v;
                Estado e = Revisar(juego, a, out v);
                Console.WriteLine("  " + Texto(e, v).PadRight(30) + a.Descripcion);
            }
            return 0;
        }
        if (accion != "instalar" && accion != "quitar")
            throw new InvalidOperationException("Acción desconocida: " + accion);
        ExigirJuegoCerrado();
        if (accion == "quitar") return Quitar(juego);
        if (!variantes.Exists(delegate (Variante x) { return x.Id == variante; }))
            throw new InvalidOperationException("Variante desconocida: " + variante);
        return Instalar(juego, variante);
    }

    private static string CarpetaOriginales(string juego)
    {
        return Path.Combine(juego, config["respaldo"], "original");
    }

    private static int Instalar(string juego, string variante)
    {
        string originales = CarpetaOriginales(juego);
        var pendientes = new List<Archivo>();
        bool confirmado = false;   // se pregunta una sola vez aunque el otro mod ocupe varios archivos

        // 1) comprobar todo antes de cambiar nada
        foreach (Archivo a in archivos)
        {
            if (!a.HashPorVariante.ContainsKey(variante)) continue;
            string v;
            Estado e = Revisar(juego, a, out v);
            if (e == Estado.ConMod && v == variante) continue;
            if (e == Estado.OtroMod)
            {
                if (!confirmado) ConfirmarReemplazo(v);
                confirmado = true;
            }
            else if (e != Estado.Original && e != Estado.ConMod)
                throw new InvalidOperationException(a.Nombre + " no es la versión esperada (¿actualización del juego u otro mod?). No se cambió nada.");
            pendientes.Add(a);
        }
        if (pendientes.Count == 0)
        {
            Console.WriteLine("  Esa versión del mod ya estaba instalada. No hay nada que hacer.");
            return 0;
        }

        // 2) respaldos y archivos nuevos preparados en memoria y verificados (siempre sobre el original respaldado)
        Directory.CreateDirectory(originales);
        var nuevos = new Dictionary<string, byte[]>();
        foreach (Archivo a in pendientes)
        {
            string actual = RutaJuego(juego, a);
            string respaldo = Path.Combine(originales, a.Nombre);
            string v;
            if (!File.Exists(respaldo) && Revisar(juego, a, out v) == Estado.Original) File.Copy(actual, respaldo);
            if (!File.Exists(respaldo) || Hash(File.ReadAllBytes(respaldo)) != a.HashOriginal)
                throw new InvalidOperationException("No hay un respaldo válido de " + a.Nombre + ". Usa Steam > Verificar integridad y vuelve a intentarlo. No se cambió nada.");
            byte[] datos = AplicarParche(File.ReadAllBytes(respaldo), variante + "__" + a.Nombre + ".parche");
            if (Hash(datos) != a.HashPorVariante[variante])
                throw new InvalidOperationException("El parche de " + a.Nombre + " no dio el resultado esperado. No se cambió nada.");
            nuevos[a.Nombre] = datos;
            Console.WriteLine("  Preparado: " + a.Descripcion);
        }

        // 3) escribir; si algo falla, volver a dejar los originales
        var escritos = new List<Archivo>();
        try
        {
            foreach (Archivo a in pendientes)
            {
                escritos.Add(a);
                File.WriteAllBytes(RutaJuego(juego, a), nuevos[a.Nombre]);
                string v;
                Estado e = Revisar(juego, a, out v);
                if (e != Estado.ConMod || v != variante)
                    throw new IOException("No se pudo verificar " + a.Nombre + ".");
            }
        }
        catch
        {
            foreach (Archivo a in escritos)
                File.Copy(Path.Combine(originales, a.Nombre), RutaJuego(juego, a), true);
            Console.WriteLine("  Algo falló: se restauraron los originales.");
            throw;
        }
        Console.WriteLine();
        Console.WriteLine("  LISTO: mod instalado y verificado.");
        return 0;
    }

    // Dos mods pueden usar el mismo archivo (por ejemplo, dos versiones del mismo traje). Solo uno puede estar activo.
    private static void ConfirmarReemplazo(string otro)
    {
        if (reemplazar) return;
        if (!interactivoGlobal)
            throw new InvalidOperationException("Está instalado otro mod sobre este mismo traje (" + otro + "). Usa --reemplazar para cambiarlo. No se cambió nada.");
        Console.WriteLine("  Ya hay otro mod sobre este mismo traje: " + otro + ".");
        Console.Write("  Solo puede haber uno a la vez. ¿Reemplazarlo por este? (s/n): ");
        string r = (Console.ReadLine() ?? "").Trim().ToLowerInvariant();
        if (r != "s" && r != "si" && r != "sí")
            throw new InvalidOperationException("Cancelado. No se cambió nada.");
    }

    private static int Quitar(string juego)
    {
        string originales = CarpetaOriginales(juego);
        int restaurados = 0, problemas = 0, deOtro = 0;
        string otroPuesto = null;   // nombre de otro mod que esta puesto sobre alguno de estos archivos
        foreach (Archivo a in archivos)
        {
            string v;
            if (Revisar(juego, a, out v) == Estado.OtroMod) otroPuesto = v;
        }
        foreach (Archivo a in archivos)
        {
            string v;
            Estado e = Revisar(juego, a, out v);
            if (e == Estado.Original) continue;
            string duenno;
            // un archivo identico en los dos mods (por ejemplo, las armas) se queda mientras el otro este puesto
            if (e == Estado.ConMod && otroPuesto != null && a.Otros.TryGetValue(a.HashPorVariante[v], out duenno) && duenno == otroPuesto)
            {
                Console.WriteLine("  Sin tocar: " + a.Nombre + " lo usa tambien " + otroPuesto + ", que está puesto.");
                deOtro++;
                continue;
            }
            if (e == Estado.OtroMod)
            {
                // este mod no está instalado: el archivo es de otro mod, que se quita con su propio instalador
                Console.WriteLine("  Sin tocar: " + a.Nombre + " tiene otro mod (" + v + "). Quítalo con su instalador.");
                deOtro++;
                continue;
            }
            if (e != Estado.ConMod)
            {
                // un archivo distinto (por ejemplo, de una actualización) no se pisa con una copia antigua
                Console.WriteLine("  Sin tocar (no es el del mod): " + a.Nombre);
                problemas++;
                continue;
            }
            string respaldo = Path.Combine(originales, a.Nombre);
            if (!File.Exists(respaldo) || Hash(File.ReadAllBytes(respaldo)) != a.HashOriginal)
            {
                Console.WriteLine("  Sin respaldo válido: " + a.Nombre + " (usa Steam > Verificar integridad).");
                problemas++;
                continue;
            }
            File.Copy(respaldo, RutaJuego(juego, a), true);
            if (Revisar(juego, a, out v) != Estado.Original) throw new IOException("No se pudo restaurar " + a.Nombre + ".");
            Console.WriteLine("  Restaurado: " + a.Descripcion);
            restaurados++;
        }
        Console.WriteLine();
        if (problemas > 0)
        {
            Console.WriteLine("  ATENCIÓN: hay archivos que no se pudieron restaurar (revisa arriba).");
            return 2;
        }
        if (restaurados == 0 && deOtro > 0)
            Console.WriteLine("  Este mod no estaba instalado. No se cambió nada.");
        else
            Console.WriteLine(restaurados == 0 ? "  Ya estaban los originales." : "  LISTO: originales restaurados.");
        return 0;
    }

    private static void ExigirJuegoCerrado()
    {
        foreach (string nombre in new[] { "MK10", "MK10Game", "MKXLauncher" })
            if (Process.GetProcessesByName(nombre).Length > 0)
                throw new InvalidOperationException("Cierra Mortal Kombat X antes de continuar.");
    }

    private static string RutaJuego(string juego, Archivo a)
    {
        // casi todo está en Asset; los guiones de combate (.mko) están en MKScript
        string carpeta = a.Nombre.EndsWith(".mko", StringComparison.OrdinalIgnoreCase) ? "MKScript" : "Asset";
        return Path.Combine(juego, carpeta, a.Nombre);
    }

    private static Estado Revisar(string juego, Archivo a, out string variante)
    {
        variante = null;
        string ruta = RutaJuego(juego, a);
        if (!File.Exists(ruta)) return Estado.NoExiste;
        string h = Hash(File.ReadAllBytes(ruta));
        if (h == a.HashOriginal) return Estado.Original;
        foreach (KeyValuePair<string, string> par in a.HashPorVariante)
            if (par.Value == h) { variante = par.Key; return Estado.ConMod; }
        string otro;
        if (a.Otros.TryGetValue(h, out otro)) { variante = otro; return Estado.OtroMod; }
        return Estado.Desconocido;
    }

    private static string Texto(Estado e, string variante)
    {
        if (e == Estado.OtroMod) return "OTRO MOD (" + variante + ")";
        if (e == Estado.ConMod)
        {
            if (variantes.Count == 1) return "CON MOD";
            return "CON MOD (" + variantes.Find(delegate (Variante x) { return x.Id == variante; }).Nombre + ")";
        }
        return e == Estado.Original ? "original" : e == Estado.NoExiste ? "falta" : "distinto";
    }

    private static string Hash(byte[] datos)
    {
        using (SHA256 sha = SHA256.Create())
            return BitConverter.ToString(sha.ComputeHash(datos)).Replace("-", "").ToLowerInvariant();
    }

    private static Stream Recurso(string nombre)
    {
        Stream s = Assembly.GetExecutingAssembly().GetManifestResourceStream(nombre);
        if (s == null) throw new InvalidOperationException("Falta un dato dentro del instalador: " + nombre);
        return s;
    }

    // config: clave|valor.  manifiesto: archivo|variante|hashOriginal|hashMod|descripcion
    private static void LeerDatos()
    {
        config = new Dictionary<string, string>();
        variantes = new List<Variante>();
        archivos = new List<Archivo>();
        using (var lector = new StreamReader(Recurso("config"), Encoding.UTF8))
        {
            string linea;
            while ((linea = lector.ReadLine()) != null)
            {
                string[] p = linea.Split(new[] { '|' }, 3);
                if (p.Length < 2) continue;
                if (p[0] == "variante" && p.Length == 3) variantes.Add(new Variante { Id = p[1], Nombre = p[2] });
                else config[p[0]] = p[1];
            }
        }
        using (var lector = new StreamReader(Recurso("manifiesto"), Encoding.UTF8))
        {
            string linea;
            while ((linea = lector.ReadLine()) != null)
            {
                string[] p = linea.Split('|');
                if (p.Length != 5) continue;
                Archivo a = archivos.Find(delegate (Archivo x) { return x.Nombre == p[0]; });
                if (a == null)
                {
                    a = new Archivo { Nombre = p[0], HashOriginal = p[2], Descripcion = p[4] };
                    archivos.Add(a);
                }
                a.HashPorVariante[p[1]] = p[3];
            }
        }
        // opcional: versiones de otros mods que comparten archivo  (archivo|huella|nombre del otro mod)
        Stream otros = Assembly.GetExecutingAssembly().GetManifestResourceStream("otros");
        if (otros != null)
            using (var lector = new StreamReader(otros, Encoding.UTF8))
            {
                string linea;
                while ((linea = lector.ReadLine()) != null)
                {
                    string[] p = linea.Split(new[] { '|' }, 3);
                    if (p.Length != 3) continue;
                    Archivo a = archivos.Find(delegate (Archivo x) { return x.Nombre == p[0]; });
                    if (a != null) a.Otros[p[1]] = p[2];
                }
            }
        if (variantes.Count == 0) throw new InvalidOperationException("El instalador no tiene variantes.");
    }

    // Formato: int32 cantidad; por tramo: int64 posición, int32 largo, byte tipo (0 = ceros, 1 = datos), [datos]
    private static byte[] AplicarParche(byte[] original, string recurso)
    {
        byte[] salida = (byte[])original.Clone();
        using (var zip = new GZipStream(Recurso(recurso), CompressionMode.Decompress))
        using (var lector = new BinaryReader(zip))
        {
            int tramos = lector.ReadInt32();
            for (int i = 0; i < tramos; i++)
            {
                int posicion = checked((int)lector.ReadInt64());
                int largo = lector.ReadInt32();
                if (lector.ReadByte() == 0)
                    Array.Clear(salida, posicion, largo);
                else
                {
                    byte[] datos = lector.ReadBytes(largo);
                    if (datos.Length != largo) throw new InvalidDataException("Parche incompleto.");
                    Buffer.BlockCopy(datos, 0, salida, posicion, largo);
                }
            }
        }
        return salida;
    }

    private static bool EsCarpetaDelJuego(string ruta)
    {
        return Directory.Exists(Path.Combine(ruta, "Asset")) && Directory.Exists(Path.Combine(ruta, "Binaries"));
    }

    private static string BuscarJuego()
    {
        var bibliotecas = new List<string>();
        object steam = Microsoft.Win32.Registry.GetValue(@"HKEY_CURRENT_USER\Software\Valve\Steam", "SteamPath", null);
        if (steam != null)
        {
            string raiz = steam.ToString().Replace('/', '\\');
            bibliotecas.Add(raiz);
            string vdf = Path.Combine(raiz, "steamapps", "libraryfolders.vdf");
            if (File.Exists(vdf))
                foreach (Match m in Regex.Matches(File.ReadAllText(vdf), "\"path\"\\s+\"([^\"]+)\""))
                    bibliotecas.Add(m.Groups[1].Value.Replace(@"\\", @"\"));
        }
        foreach (string b in bibliotecas)
        {
            string candidato = Path.Combine(b, "steamapps", "common", "MK10");
            if (EsCarpetaDelJuego(candidato)) return candidato;
        }
        return null;
    }

    private static string PedirCarpeta()
    {
        Console.WriteLine("  No encontré el juego automáticamente.");
        Console.Write("  Pega la ruta de la carpeta MK10 y pulsa Enter: ");
        string ruta = (Console.ReadLine() ?? "").Trim().Trim('"');
        return ruta.Length == 0 ? null : ruta;
    }
}
