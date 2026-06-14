import sys
import os
import json
import UnityPy

def is_japanese(c):
    return ('\u3040' <= c <= '\u30FF') or ('\u4E00' <= c <= '\u9FFF')

def extract_unitypy(env, strings):
    for obj in env.objects:
        if obj.type.name in ["Text", "TextMeshPro", "TextMeshProUGUI"]:
            try:
                data = obj.read()
                text = getattr(data, 'm_Text', getattr(data, 'text', ''))
                if any(is_japanese(c) for c in text):
                    strings.add(text)
            except:
                pass
        elif obj.type.name == "GameObject":
            try:
                data = obj.read()
                name = data.name
                if any(is_japanese(c) for c in name):
                    strings.add(name)
            except:
                pass
        elif obj.type.name == "MonoBehaviour":
            try:
                data = obj.read()
                if obj.serialized_type and obj.serialized_type.nodes:
                    tree = data.read_typetree()
                    def search_tree(t):
                        if isinstance(t, dict):
                            for k, v in t.items():
                                search_tree(v)
                        elif isinstance(t, list):
                            for item in t:
                                search_tree(item)
                        elif isinstance(t, str):
                            if any(is_japanese(c) for c in t):
                                strings.add(t)
                    search_tree(tree)
            except:
                pass

def extract_raw(filepath, strings):
    with open(filepath, "rb") as f:
        data = f.read()
    
    idx = 0
    while idx < len(data):
        if data[idx] > 127:
            start = idx
            while idx < len(data) and data[idx] >= 32:
                idx += 1
            if idx - start > 2:
                try:
                    s = data[start:idx].decode('utf-8')
                    if any(is_japanese(c) for c in s) and len(s) < 500:
                        if not any(c in s for c in ['\x00', '\x01', '\x02']):
                            strings.add(s)
                except:
                    pass
        idx += 1

def process_path(target_path, out_json):
    print(f"Buscando en: {target_path}")
    
    files_to_process = []
    for root, _, files in os.walk(target_path):
        for f in files:
            if f.startswith('level') or f.startswith('sharedassets') or f.endswith('.assets'):
                files_to_process.append(os.path.join(root, f))
    
    if not files_to_process:
        print("No se encontraron archivos .assets o level en la carpeta Input.")
        return

    strings = set()
    for idx, filepath in enumerate(files_to_process):
        print(f"[{idx+1}/{len(files_to_process)}] Analizando {os.path.basename(filepath)}...")
        try:
            env = UnityPy.load(filepath)
            extract_unitypy(env, strings)
        except Exception as e:
            print(f"  Error UnityPy: {e}")
        extract_raw(filepath, strings)
        
    print(f"\nSe encontraron {len(strings)} lineas de texto de interfaz.")
    
    output_dict = {s: "" for s in sorted(strings, key=len, reverse=True)}
    if os.path.exists(out_json):
        try:
            with open(out_json, "r", encoding="utf-8") as f:
                old_dict = json.load(f)
                for k in old_dict:
                    if k in output_dict and old_dict[k].strip() != "":
                        output_dict[k] = old_dict[k]
        except:
            pass
            
    with open(out_json, "w", encoding="utf-8") as f:
        json.dump(output_dict, f, ensure_ascii=False, indent=4)
    print(f"Archivo generado: {out_json}")

if __name__ == "__main__":
    if len(sys.argv) < 3:
        sys.exit(1)
    target = sys.argv[1]
    out_json = sys.argv[2]
    process_path(target, out_json)
