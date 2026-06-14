import sys
import os
import json
import UnityPy

def pad_to_length(text, byte_len):
    encoded = text.encode('utf-8')
    if len(encoded) > byte_len:
        while len(text.encode('utf-8')) > byte_len:
            text = text[:-1]
        encoded = text.encode('utf-8')
    pad_len = byte_len - len(encoded)
    return encoded + (b' ' * pad_len)

def inject_unitypy(env, translations):
    modified = False
    for obj in env.objects:
        if obj.type.name in ["Text", "TextMeshPro", "TextMeshProUGUI"]:
            try:
                data = obj.read()
                text = getattr(data, 'm_Text', getattr(data, 'text', ''))
                if text in translations and translations[text]:
                    if hasattr(data, 'm_Text'):
                        data.m_Text = translations[text]
                    else:
                        data.text = translations[text]
                    data.save()
                    modified = True
            except:
                pass
        elif obj.type.name == "GameObject":
            try:
                data = obj.read()
                name = data.name
                if name in translations and translations[name]:
                    data.name = translations[name]
                    data.save()
                    modified = True
            except:
                pass
    return modified

def inject_raw(filepath, translations):
    with open(filepath, 'rb') as f:
        data = bytearray(f.read())
    
    modified = False
    sorted_keys = sorted(translations.keys(), key=lambda x: len(x.encode('utf-8')), reverse=True)
    
    for ja in sorted_keys:
        es = translations[ja]
        if not es or not ja: continue
        
        ja_b = ja.encode('utf-8')
        idx = 0
        while True:
            idx = data.find(ja_b, idx)
            if idx == -1:
                break
            es_b_padded = pad_to_length(es, len(ja_b))
            data[idx:idx+len(ja_b)] = es_b_padded
            modified = True
            idx += len(ja_b)
            
    if modified:
        with open(filepath, 'wb') as f:
            f.write(data)
    return modified

def process_path(target_path, json_path):
    if not os.path.exists(json_path):
        print(f"Error: No se encontro {json_path}")
        return
        
    with open(json_path, "r", encoding="utf-8") as f:
        translations = json.load(f)
        
    translations = {k: v for k, v in translations.items() if v.strip() != ""}
    if not translations:
        print("No hay traducciones validas en el JSON para inyectar.")
        return

    print(f"Iniciando inyeccion de Assets en: {target_path}")
    files_to_process = []
    for root, _, files in os.walk(target_path):
        for f in files:
            if f.startswith('level') or f.startswith('sharedassets') or f.endswith('.assets'):
                files_to_process.append(os.path.join(root, f))
    
    for idx, filepath in enumerate(files_to_process):
        print(f"[{idx+1}/{len(files_to_process)}] Parcheando {os.path.basename(filepath)}...")
        inject_raw(filepath, translations)
        try:
            env = UnityPy.load(filepath)
            if inject_unitypy(env, translations):
                with open(filepath, "wb") as f:
                    f.write(env.file.save())
        except Exception as e:
            print(f"  Error UnityPy: {e}")

    print("\nInyeccion de Assets finalizada con exito!")

if __name__ == "__main__":
    if len(sys.argv) < 3:
        sys.exit(1)
    target = sys.argv[1]
    json_path = sys.argv[2]
    process_path(target, json_path)
