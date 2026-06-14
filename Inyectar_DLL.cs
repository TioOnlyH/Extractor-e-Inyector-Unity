using System;
using System.IO;
using Mono.Cecil;
using Mono.Cecil.Cil;
using System.Collections.Generic;

class DLL_Injector {
    static void Main(string[] args) {
        if (args.Length < 2) {
            return;
        }

        string inputFolder = args[0];
        string dictPath = args[1];

        if (!File.Exists(dictPath)) {
            Console.WriteLine("Error: No se encontro " + dictPath);
            return;
        }

        string dllPath = "";
        foreach (string file in Directory.GetFiles(inputFolder, "Assembly-CSharp.dll", SearchOption.AllDirectories)) {
            dllPath = file;
            break;
        }

        if (string.IsNullOrEmpty(dllPath)) {
            Console.WriteLine("No se encontro Assembly-CSharp.dll en la carpeta Input.");
            return;
        }

        string outPath = dllPath.Replace(".dll", "-patched.dll");
        string searchDir = Path.GetDirectoryName(dllPath);

        Dictionary<string, string> dict = new Dictionary<string, string>();
        string[] lines = File.ReadAllLines(dictPath);
        foreach (string line in lines) {
            string[] parts = line.Split(new[] { '\t' }, 2);
            if (parts.Length == 2 && !string.IsNullOrWhiteSpace(parts[1])) {
                string key = parts[0].Replace("\\n", "\n").Replace("\\r", "\r");
                string val = parts[1].Replace("\\n", "\n").Replace("\\r", "\r");
                dict[key] = val;
            }
        }

        var resolver = new DefaultAssemblyResolver();
        resolver.AddSearchDirectory(searchDir);
        
        var parameters = new ReaderParameters { AssemblyResolver = resolver, ReadWrite = false };
        var assembly = AssemblyDefinition.ReadAssembly(dllPath, parameters);

        int count = 0;
        foreach (var module in assembly.Modules) {
            foreach (var type in module.Types) {
                count += InjectType(type, dict);
            }
        }

        assembly.Write(outPath);
        assembly.Dispose();
        
        // Backup original
        string origPath = dllPath.Replace(".dll", ".orig.dll");
        if (!File.Exists(origPath)) {
            File.Copy(dllPath, origPath);
        }
        
        File.Copy(outPath, dllPath, true);
        File.Delete(outPath);

        Console.WriteLine(string.Format("Inyectadas {0} lineas de texto. DLL modificado con exito.", count));
    }

    static int InjectType(TypeDefinition type, Dictionary<string, string> dict) {
        int count = 0;
        foreach (var method in type.Methods) {
            if (method.HasBody) {
                foreach (var instr in method.Body.Instructions) {
                    if (instr.OpCode == OpCodes.Ldstr && instr.Operand is string) {
                        string s = (string)instr.Operand;
                        if (dict.ContainsKey(s)) {
                            instr.Operand = dict[s];
                            count++;
                        }
                    }
                }
            }
        }
        foreach (var nestedType in type.NestedTypes) {
            count += InjectType(nestedType, dict);
        }
        return count;
    }
}
