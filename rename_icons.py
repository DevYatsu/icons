import os

BASE_DIR = '/Users/yanis/Programming/icons'
VSCODE_DIR = os.path.join(BASE_DIR, 'vscode')
MATERIAL_DIR = os.path.join(BASE_DIR, 'material')
CATPPUCCIN_DIR = os.path.join(BASE_DIR, 'catppuccin')

ALIASES = {
    'adobe_ai': 'ai', 'adobe_ps': 'photoshop', 'adobe_illustrator': 'ai', 'adobe_photoshop': 'photoshop',
    'ms_word': 'word', 'ms_excel': 'excel', 'ms_powerpoint': 'powerpoint',
    'ts': 'typescript', 'js_official': 'js', 'javascript_official': 'js', 'typescript_official': 'typescript',
}

def normalize(name, set_type):
    name = name.lower()
    if name.endswith('.svg'): name = name[:-4]
    
    is_folder = False
    is_open = False
    
    # 1. Strip existing VSCode-style prefixes (IDEMPOTENCY)
    if name.startswith('file_type_'):
        name = name[len('file_type_'):]
    elif name.startswith('folder_type_'):
        name = name[len('folder_type_'):]
        is_folder = True
    elif name.startswith('default_'):
        if 'folder' in name: is_folder = True
        if 'root' in name: is_folder = True

    # 2. Handle set-specific prefixes
    if set_type == 'material':
        if name.startswith('folder-'):
            name = name[len('folder-'):]
            is_folder = True
        if name.endswith('-open'):
            name = name[:-len('-open')]
            is_open = True
    elif set_type == 'catppuccin':
        if name.startswith('folder_'):
            name = name[len('folder_'):]
            is_folder = True
        elif name.startswith('_folder'):
            name = 'default_folder'
            is_folder = True
        elif name.startswith('_root'):
            name = 'default_root_folder'
            is_folder = True
        if name.endswith('_open'):
            name = name[:-len('_open')]
            is_open = True

    if name.endswith('_opened'):
        name = name[:-len('_opened')]
        is_open = True

    name = name.replace('-', '_').strip('_')
    if name in ALIASES: name = ALIASES[name]
    
    return (name, is_folder, is_open)

def build_vscode_map():
    mapping = {}
    if not os.path.exists(VSCODE_DIR): return mapping
    for filename in os.listdir(VSCODE_DIR):
        if not filename.endswith('.svg'): continue
        key = normalize(filename, 'vscode')
        if key not in mapping or len(filename) < len(mapping[key]):
            mapping[key] = filename
    return mapping

def generate_vscode_name(name, is_folder, is_open):
    if name.startswith('default_'):
        return f"{name}{'_opened' if is_open else ''}.svg"
    if is_folder:
        return f"folder_type_{name}{'_opened' if is_open else ''}.svg"
    return f"file_type_{name}.svg"

def rename_in_dir(directory, set_type, vscode_map, execute=False):
    if not os.path.exists(directory): return
    print(f"Processing {directory}...")
    files = sorted(os.listdir(directory))
    count = 0
    for filename in files:
        if not filename.endswith('.svg'): continue
        key_data = normalize(filename, set_type)
        new_name = vscode_map.get(key_data, generate_vscode_name(*key_data))
        
        if filename != new_name:
            if execute:
                old_path = os.path.join(directory, filename)
                new_path = os.path.join(directory, new_name)
                if os.path.exists(new_path) and filename.lower() != new_name.lower():
                    continue
                os.rename(old_path, new_path)
            count += 1
    print(f"{'Renamed' if execute else 'Would rename'}: {count} files")

def main():
    import sys
    execute = '--execute' in sys.argv
    vscode_map = build_vscode_map()
    rename_in_dir(MATERIAL_DIR, 'material', vscode_map, execute)
    if os.path.exists(CATPPUCCIN_DIR):
        for theme in os.listdir(CATPPUCCIN_DIR):
            theme_path = os.path.join(CATPPUCCIN_DIR, theme)
            if os.path.isdir(theme_path) and not theme.startswith('.'):
                rename_in_dir(theme_path, 'catppuccin', vscode_map, execute)

if __name__ == "__main__":
    main()
