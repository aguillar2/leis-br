#!/usr/bin/env python3
"""Gera catalogo/federal.csv: cada norma federal encontrada nos dois acervos,
com o caminho do arquivo em cada um (commits em catalogo/commits.txt). Serve para achar qualquer norma sem
copiar os acervos inteiros.

Uso: python3 scripts/catalogo.py MINUTEI CTRESB
"""
import csv, os, re, subprocess, sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MIN, CTR = sys.argv[1], sys.argv[2]

TIPOS_CTR = {
    'leis-ordinarias': 'lei', 'leis-complementares': 'lei-complementar',
    'decretos': 'decreto', 'decretos-lei': 'decreto-lei',
    'decretos-legislativos': 'decreto-legislativo', 'medidas-provisorias': 'medida-provisoria',
    'emendas-constitucionais': 'emenda-constitucional', 'leis-delegadas': 'lei-delegada',
    'resolucoes-senado': 'resolucao-senado-federal', 'resolucoes-camara': 'resolucao-camara-deputados',
    'resolucoes-congresso': 'resolucao-congresso-nacional',
}
RE_MIN = re.compile(r'^br-federal-([a-z-]+?)-(\d{4}-\d{2}-\d{2})-(\d+[a-z]?)\.md$')
RE_CTR = re.compile(r'^[a-z]+-(\d+[a-z]?)-(\d{4}-\d{2}-\d{2})\.md$')


def sha(repo):
    return subprocess.run(['git', '-C', repo, 'rev-parse', 'HEAD'], capture_output=True, text=True).stdout.strip()


def main():
    sm, sc = sha(MIN), sha(CTR)
    cat = {}
    for f in os.listdir(os.path.join(MIN, 'federal')):
        m = RE_MIN.match(f)
        if not m:
            continue
        tipo, data, num = m.groups()
        cat.setdefault((tipo, num.lstrip('0') or '0', data), {})['minutei'] = f'federal/{f}'
    for pasta, tipo in TIPOS_CTR.items():
        base = os.path.join(CTR, 'federal', pasta)
        if not os.path.isdir(base):
            continue
        for ano in os.listdir(base):
            d = os.path.join(base, ano)
            if not os.path.isdir(d):
                continue
            for f in os.listdir(d):
                m = RE_CTR.match(f)
                if not m:
                    continue
                num, data = m.groups()
                cat.setdefault((tipo, num.lstrip('0') or '0', data), {})['ctresb'] = f'federal/{pasta}/{ano}/{f}'

    os.makedirs(os.path.join(RAIZ, 'catalogo'), exist_ok=True)
    saida = os.path.join(RAIZ, 'catalogo', 'federal.csv')
    ambos = so_m = so_c = 0
    with open(saida, 'w', newline='', encoding='utf-8') as fh:
        w = csv.writer(fh)
        w.writerow(['tipo', 'numero', 'data', 'minutei', 'ctresb'])
        # caminho relativo; link = https://github.com/<acervo>/blob/<commit>/<caminho> (commits em catalogo/commits.txt)
        for (tipo, num, data) in sorted(cat, key=lambda k: (k[0], k[2], k[1])):
            v = cat[(tipo, num, data)]
            lm = v.get('minutei', '')
            lc = v.get('ctresb', '')
            ambos += bool(lm and lc); so_m += bool(lm and not lc); so_c += bool(lc and not lm)
            w.writerow([tipo, num, data, lm, lc])
    with open(os.path.join(RAIZ, 'catalogo', 'commits.txt'), 'w') as fh:
        fh.write(f'minutei-ai/leis {sm}\nctresb/leis {sc}\n')
    print(f'{len(cat)} normas federais | nos dois: {ambos} | so minutei: {so_m} | so ctresb: {so_c}')


if __name__ == '__main__':
    main()
