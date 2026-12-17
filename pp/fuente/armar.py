# Une el banco de consignas (banco.json) con la plantilla y genera ../armador.html
# Uso: python3 armar.py
import json, pathlib
f = pathlib.Path(__file__).resolve().parent
banco = json.dumps(json.load(open(f/'banco.json', encoding='utf8')), ensure_ascii=False).replace('</', '<\\/')
s = (f/'plantilla.html').read_text(encoding='utf8')
assert s.count('/*BANCO*/') == 1
(f.parent/'armador.html').write_text(s.replace('/*BANCO*/', banco), encoding='utf8')
