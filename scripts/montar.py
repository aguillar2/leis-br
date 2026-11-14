#!/usr/bin/env python3
"""Monta o compilado leis-br a partir dos acervos de origem.

Uso:
    python3 scripts/montar.py --remoto                 # baixa so os arquivos do nucleo (padrao do robo)
    python3 scripts/montar.py --minutei DIR --ctresb DIR   # usa clones locais

Para cada norma do nucleo (nucleo.json):
  1. le a versao de cada acervo;
  2. gera a versao VIGENTE: tira o texto tachado (revogado), imagens embutidas
     em base64 e links, mantendo as notas "(Redacao dada pela Lei ...)";
  3. roda as provas de atualizacao (provas.json): trechos que TEM de estar no
     texto vigente e trechos revogados que NAO podem estar;
  4. escolhe a fonte com mais provas aprovadas (empate: minutei, que acertou
     onde as duas divergiram - ver RELATORIO);
  5. grava normas/<id>.md com cabecalho padronizado e relatorio-montagem.json.
"""
import argparse, json, os, re, subprocess, sys, datetime

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FRONT = re.compile(r'\A---\n.*?\n---\n', re.S)
IMG = re.compile(r'!\[[^\]]*\]\(data:image/[^)]*\)')
LINK = re.compile(r'\[([^\]]*)\]\((?:https?:|#)[^)]*\)')
TACHADO = re.compile(r'~~[^\n]*?~~')
# nota editorial do acervo minutei ("Edicao historica...", "trechos riscados foram
# preservados..."): descreve o arquivo de origem, nao este texto ja limpo
NOTA_EDICAO = re.compile(r'<!-- nota-edicao:inicio -->.*?<!-- nota-edicao:fim -->\n?', re.S)


import urllib.request, urllib.error


def commit(repo):
    """SHA do HEAD: de um clone local ou, se for 'dono/repo', do GitHub (sem login)."""
    if os.path.isdir(repo):
        return subprocess.run(['git', '-C', repo, 'rev-parse', 'HEAD'],
                              capture_output=True, text=True).stdout.strip()
    out = subprocess.run(['git', 'ls-remote', f'https://github.com/{repo}', 'HEAD'],
                         capture_output=True, text=True).stdout.split()
    return out[0] if out else ''


def ler(base, rel, sha):
    """Le o arquivo de um clone local ou do raw.githubusercontent.com no commit fixado."""
    if os.path.isdir(base):
        p = os.path.join(base, rel)
        if not os.path.exists(p):
            return None
        with open(p, encoding='utf-8', errors='replace') as f:
            return f.read()
    url = f'https://raw.githubusercontent.com/{base}/{sha}/{rel}'
    try:
        with urllib.request.urlopen(url, timeout=120) as r:
            return r.read().decode('utf-8', errors='replace')
    except urllib.error.HTTPError as e:
        if e.code == 404:
            return None
        raise


def vigente(texto):
    t = FRONT.sub('', texto, count=1)
    t = NOTA_EDICAO.sub('', t)
    t = IMG.sub('', t)
    t = TACHADO.sub('', t)
    t = LINK.sub(r'\1', t)
    t = re.sub(r'\[\]\([^)]*\)', '', t)          # ancoras vazias
    t = t.replace('<br>', '\n')
    linhas = []
    for l in t.split('\n'):
        s = l.strip()
        # linha que ficou so com a nota de revogacao/inclusao depois de tirar o tachado
        if re.fullmatch(r'[\s_*()]*', s):
            linhas.append('')
            continue
        # aviso editorial da fonte sobre o texto riscado, que aqui ja foi removido
        if s.startswith('> Texto entre `~~`'):
            continue
        linhas.append(l.rstrip())
    t = '\n'.join(linhas)
    t = re.sub(r'\n{3,}', '\n\n', t)
    return t.strip() + '\n'


def plano(texto):
    p = texto.replace('**', '').replace('__', '').replace('*', '').replace('_', ' ')
    return re.sub(r'\s+', ' ', p)


def avaliar(texto, provas):
    p = plano(texto)
    res = []
    for pr in provas:
        ok = all(plano(t) in p for t in pr.get('contem', [])) and \
             not any(plano(t) in p for t in pr.get('ausente', []))
        res.append({'id': pr['id'], 'ok': ok})
    return res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--remoto', action='store_true', help='baixar do GitHub em vez de usar clones')
    ap.add_argument('--minutei')
    ap.add_argument('--ctresb')
    ap.add_argument('--saida', default=RAIZ)
    a = ap.parse_args()
    if not a.remoto and not (a.minutei and a.ctresb):
        ap.error('use --remoto ou informe --minutei e --ctresb')

    nucleo = json.load(open(os.path.join(RAIZ, 'nucleo.json'), encoding='utf-8'))
    provas = json.load(open(os.path.join(RAIZ, 'provas.json'), encoding='utf-8'))
    if a.remoto:
        fontes = {'minutei-ai/leis': 'minutei-ai/leis', 'ctresb/leis': 'ctresb/leis'}
    else:
        fontes = {'minutei-ai/leis': a.minutei, 'ctresb/leis': a.ctresb}
    shas = {k: commit(v) for k, v in fontes.items()}
    hoje = datetime.date.today().isoformat()
    os.makedirs(os.path.join(a.saida, 'normas'), exist_ok=True)
    relatorio = []

    for n in nucleo:
        pn = [x for x in provas if x['norma'] == n['id']]
        cands = []
        for nome, base in fontes.items():
            rel = n['arquivos'].get(nome)
            if not rel:
                continue
            bruto = ler(base, rel, shas[nome])
            if bruto is None:
                continue
            t = vigente(bruto)
            av = avaliar(t, pn)
            cands.append({'fonte': nome, 'rel': rel, 'texto': t, 'provas': av,
                          'ok': sum(x['ok'] for x in av), 'bruto_kb': len(bruto) // 1024,
                          'vigente_kb': len(t) // 1024})
        if not cands:
            relatorio.append({'norma': n['id'], 'escolhida': None})
            continue
        cands.sort(key=lambda c: (c["ok"], c["fonte"] == "minutei-ai/leis"), reverse=True)
        c = cands[0]
        total = len(pn)
        cab = '\n'.join([
            '---',
            f'titulo: "{n["titulo"]}"',
            f'apelido: "{n["apelido"]}"',
            'versao: "texto vigente (revogados removidos; notas de alteracao mantidas)"',
            f'fonte_acervo: "{c["fonte"]}"',
            f'fonte_arquivo: "https://github.com/{c["fonte"]}/blob/HEAD/{c["rel"]}"',
            f'fonte_oficial: "{n["oficial"]}"',
            'data_e_commit: "ver relatorio-montagem.json"',
            f'provas_de_atualizacao: "{c["ok"]}/{total}"' if total else 'provas_de_atualizacao: "nenhuma definida"',
            'aviso: "Texto informativo. Confira a vigencia na fonte oficial antes de citar em peca."',
            '---', '', ''])
        with open(os.path.join(a.saida, 'normas', n['id'] + '.md'), 'w', encoding='utf-8') as f:
            f.write(cab + c['texto'])
        relatorio.append({'norma': n['id'], 'apelido': n['apelido'], 'escolhida': c['fonte'],
                          'arquivo': f'https://github.com/{c["fonte"]}/blob/{shas[c["fonte"]]}/{c["rel"]}',
                          'ok': c['ok'], 'total': total,
                          'candidatos': [{k: x[k] for k in ('fonte', 'ok', 'provas', 'bruto_kb', 'vigente_kb')}
                                         for x in cands]})

    with open(os.path.join(a.saida, 'relatorio-montagem.json'), 'w', encoding='utf-8') as f:
        json.dump({'montado_em': hoje, 'commits': shas, 'normas': relatorio}, f, ensure_ascii=False, indent=1)
    pend = [r for r in relatorio if r.get('escolhida') and r['ok'] < r['total']]
    print(f'{len(relatorio)} normas montadas; {len(pend)} com prova pendente')
    for r in pend:
        print('  PENDENTE:', r['norma'], f"{r['ok']}/{r['total']}")
    return 1 if pend else 0


if __name__ == '__main__':
    sys.exit(main())
