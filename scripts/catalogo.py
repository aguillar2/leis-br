#!/usr/bin/env python3
"""Gera os catalogos dos acervos de origem, sem copiar os acervos:

  catalogo/federal.csv       cada norma federal, com o caminho em cada acervo
  catalogo/estadual-mg.csv   normas de Minas Gerais (ctresb + minutei)
  catalogo/estadual-mt.csv   normas de Mato Grosso (ctresb)
  catalogo/commits.txt       commit de cada acervo usado

Le so a lista de arquivos (git ls-tree), entao serve clone sem checkout:
    git clone --filter=blob:none --no-checkout --depth 1 https://github.com/minutei-ai/leis minutei
    git clone --filter=blob:none --no-checkout --depth 1 https://github.com/ctresb/leis ctresb
    python3 scripts/catalogo.py minutei ctresb

Link de um arquivo: https://github.com/<acervo>/blob/<commit>/<caminho>
"""
import csv, os, re, subprocess, sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

TIPOS_CTR = {
    'leis-ordinarias': 'lei', 'leis-complementares': 'lei-complementar',
    'decretos': 'decreto', 'decretos-lei': 'decreto-lei',
    'decretos-legislativos': 'decreto-legislativo', 'medidas-provisorias': 'medida-provisoria',
    'emendas-constitucionais': 'emenda-constitucional', 'leis-delegadas': 'lei-delegada',
    'resolucoes-senado': 'resolucao-senado-federal', 'resolucoes-camara': 'resolucao-camara-deputados',
    'resolucoes-congresso': 'resolucao-congresso-nacional',
    # estaduais
    'constituicao': 'constituicao', 'constituicoes-historicas': 'constituicao-historica',
    'leis-constitucionais': 'lei-constitucional', 'decretos-nao-numerados': 'decreto-nao-numerado',
    'resolucoes': 'resolucao', 'deliberacoes': 'deliberacao', 'portarias': 'portaria',
}
RE_MIN = re.compile(r'^br-federal-([a-z-]+?)-(\d{4}-\d{2}-\d{2})-(\d+[a-z]?)\.md$')
RE_CTR = re.compile(r'^[a-z]+-(\d+[a-z]?)-(\d{4}-\d{2}-\d{2})\.md$')
# estaduais do ctresb: lei-26054-2026.md (MG) ou lei-3922-1977-09-20.md (MT)
RE_CTR_UF = re.compile(r'^[a-z]+-(\d+[A-Za-z]?)-(\d{4})(?:-(\d{2})-(\d{2}))?\.md$')
TIPOS_MIN_UF = ['lei-complementar', 'lei-delegada', 'emenda-constitucional', 'decreto-lei', 'decreto', 'lei', 'constituicao']


def arquivos(repo):
    return subprocess.run(['git', '-C', repo, 'ls-tree', '-r', '--name-only', 'HEAD'],
                          capture_output=True, text=True, check=True).stdout.split('\n')


def sha(repo):
    return subprocess.run(['git', '-C', repo, 'rev-parse', 'HEAD'], capture_output=True, text=True).stdout.strip()


def num(n):
    return n.lstrip('0') or '0'


def gravar(nome, cab, linhas):
    with open(os.path.join(RAIZ, 'catalogo', nome), 'w', newline='', encoding='utf-8') as fh:
        w = csv.writer(fh)
        w.writerow(cab)
        w.writerows(linhas)


def federal(lm, lc):
    cat = {}
    for p in lm:
        if not p.startswith('federal/') or p.count('/') != 1:
            continue
        m = RE_MIN.match(p.split('/')[1])
        if m:
            tipo, data, n = m.groups()
            cat.setdefault((tipo, num(n), data), {})['minutei'] = p
    for p in lc:
        partes = p.split('/')
        if len(partes) != 4 or partes[0] != 'federal' or partes[1] not in TIPOS_CTR:
            continue
        m = RE_CTR.match(partes[3])
        if m:
            n, data = m.groups()
            cat.setdefault((TIPOS_CTR[partes[1]], num(n), data), {})['ctresb'] = p
    linhas = [[t, n, d, v.get('minutei', ''), v.get('ctresb', '')]
              for (t, n, d), v in sorted(cat.items(), key=lambda kv: (kv[0][0], kv[0][2], kv[0][1]))]
    gravar('federal.csv', ['tipo', 'numero', 'data', 'minutei', 'ctresb'], linhas)
    return linhas


def estadual(uf, lm, lc):
    """Chave (tipo, numero, ano): o ctresb de MG so traz o ano no nome do arquivo."""
    cat = {}
    pre = f'estaduais/{uf}/'
    for p in lc:
        partes = p.split('/')
        if not p.startswith(pre) or len(partes) != 5 or partes[2] not in TIPOS_CTR:
            continue
        m = RE_CTR_UF.match(partes[4])
        if not m:
            if partes[2] == 'constituicao' and p.endswith('.md'):
                cat.setdefault(('constituicao', '', partes[3]), {})['ctresb'] = p
            continue
        n, ano, mes, dia = m.groups()
        data = f'{ano}-{mes}-{dia}' if mes else ''
        v = cat.setdefault((TIPOS_CTR[partes[2]], num(n), ano), {})
        v['ctresb'] = p
        v['data'] = v.get('data') or data
    rmin = re.compile(rf'^br-{uf.lower()}-({"|".join(TIPOS_MIN_UF)})-(\d{{4}})-(\d{{2}}-\d{{2}})-(\d+[A-Za-z]?)\.md$')
    for p in lm:
        if not p.startswith(pre) or p.count('/') != 2:
            continue
        m = rmin.match(p.split('/')[2])
        if m:
            tipo, ano, md, n = m.groups()
            v = cat.setdefault((tipo, num(n), ano), {})
            v['minutei'] = p
            v['data'] = v.get('data') or f'{ano}-{md}'
    linhas = [[t, n, v.get('data') or a, v.get('ctresb', ''), v.get('minutei', '')]
              for (t, n, a), v in sorted(cat.items(), key=lambda kv: (kv[0][0], kv[0][2], kv[0][1].zfill(8)))]
    gravar(f'estadual-{uf.lower()}.csv', ['tipo', 'numero', 'data_ou_ano', 'ctresb', 'minutei'], linhas)
    return linhas


def main():
    mi, ct = sys.argv[1], sys.argv[2]
    lm, lc = arquivos(mi), arquivos(ct)
    os.makedirs(os.path.join(RAIZ, 'catalogo'), exist_ok=True)
    for rotulo, linhas, a, b in [('federal', federal(lm, lc), 3, 4),
                                 ('MG', estadual('MG', lm, lc), 3, 4),
                                 ('MT', estadual('MT', lm, lc), 3, 4)]:
        ambos = sum(1 for l in linhas if l[a] and l[b])
        print(f'{rotulo}: {len(linhas)} normas | nos dois acervos: {ambos}')
    with open(os.path.join(RAIZ, 'catalogo', 'commits.txt'), 'w') as fh:
        fh.write(f'minutei-ai/leis {sha(mi)}\nctresb/leis {sha(ct)}\n')


if __name__ == '__main__':
    main()
