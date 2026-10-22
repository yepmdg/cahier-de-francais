import os, subprocess, sys
src = os.path.expanduser('~/Desktop/fr')
out = sys.argv[1]
os.makedirs(out, exist_ok=True)
try:
    import pypdf
except ImportError:
    pypdf = None
for root, _, files in os.walk(src):
    for f in files:
        p = os.path.join(root, f)
        name = os.path.relpath(p, src).replace('/', '__').replace(' ', '_') + '.txt'
        txt = ''
        if f.endswith('.docx'):
            txt = subprocess.run(['textutil', '-convert', 'txt', '-stdout', p], capture_output=True, text=True).stdout
        elif f.endswith('.pdf'):
            if pypdf:
                try:
                    txt = '\n'.join((pg.extract_text() or '') for pg in pypdf.PdfReader(p).pages)
                except Exception as e:
                    txt = f'ERR {e}'
            else:
                txt = 'NO PYPDF'
        else:
            continue
        open(os.path.join(out, name), 'w').write(txt)
        print(len(txt), name)
