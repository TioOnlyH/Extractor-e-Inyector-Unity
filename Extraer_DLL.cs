using System;
using System.IO;
using Mono.Cecil;
using Mono.Cecil.Cil;
using System.Collections.Generic;
using System.Text.RegularExpressions;
using System.Text;

class DLL_Extractor {
    static void Main(string[] args) {
        if (args.Length < 2) {
            return;
        }

        string inputFolder = args[0];
        string outPath = args[1];
        
        string dllPath = "";
        foreach (string file in Directory.GetFiles(inputFolder, "Assembly-CSharp.dll", SearchOption.AllDirectories)) {
            dllPath = file;
            break;
        }

        if (string.IsNullOrEmpty(dllPath)) {
            Console.WriteLine("No se encontro Assembly-CSharp.dll en la carpeta Input.");
            return;
        }

        Console.WriteLine("Analizando DLL: " + dllPath);
        
        var resolver = new DefaultAssemblyResolver();
        resolver.AddSearchDirectory(Path.GetDirectoryName(dllPath));
        
        var parameters = new ReaderParameters { AssemblyResolver = resolver };
        var assembly = AssemblyDefinition.ReadAssembly(dllPath, parameters);

        HashSet<string> japaneseStrings = new HashSet<string>();

        foreach (var module in assembly.Modules) {
            foreach (var type in module.Types) {
                ExtractStringsFromType(type, japaneseStrings);
            }
        }

        using (StreamWriter writer = new StreamWriter(outPath, false, new UTF8Encoding(true))) {
            foreach (string s in japaneseStrings) {
                writer.WriteLine(s + "\t");
            }
        }

        Console.WriteLine(string.Format("Se extrajeron {0} lineas de texto al archivo {1}", japaneseStrings.Count, outPath));
    }

    static void ExtractStringsFromType(TypeDefinition type, HashSet<string> strings) {
        foreach (var method in type.Methods) {
            if (method.HasBody) {
                foreach (var instr in method.Body.Instructions) {
                    if (instr.OpCode == OpCodes.Ldstr && instr.Operand is string) {
                        string s = (string)instr.Operand;
                        if (IsJapanese(s)) {
                            strings.Add(s.Replace("\n", "\\n").Replace("\r", "\\r"));
                        }
                    }
                }
            }
        }
        foreach (var nestedType in type.NestedTypes) {
            ExtractStringsFromType(nestedType, strings);
        }
    }

    static bool IsJapanese(string text) {
        return Regex.IsMatch(text, @"[\u3040-\u30ff\u3400-\u4dbf\u4e00-\u9fff\uf900-\ufaff\uff66-\uff9f]");
    }
}
