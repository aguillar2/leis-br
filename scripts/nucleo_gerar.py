#!/usr/bin/env python3
"""Gera nucleo.json: as normas do dia a dia e o caminho de cada uma nos acervos de origem."""
import os, json, sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MIN = sys.argv[1] if len(sys.argv) > 1 else os.path.expanduser('~/leis/minutei-ai_leis')
CTR = sys.argv[2] if len(sys.argv) > 2 else os.path.expanduser('~/leis/ctresb_leis')
P = 'https://www.planalto.gov.br/ccivil_03/'

# id, apelido, titulo, tipo (minutei), pasta (ctresb), prefixo (ctresb), data, numero, planalto
L = [
 ('cf', 'CF/88', 'Constituição da República Federativa do Brasil de 1988', None, None, None, '1988-10-05', None, P + 'constituicao/constituicao.htm'),
 ('cc', 'Código Civil', 'Lei nº 10.406, de 10 de janeiro de 2002', 'lei', 'leis-ordinarias', 'lei', '2002-01-10', '10406', P + 'leis/2002/l10406compilada.htm'),
 ('cpc', 'CPC', 'Lei nº 13.105, de 16 de março de 2015', 'lei', 'leis-ordinarias', 'lei', '2015-03-16', '13105', P + '_ato2015-2018/2015/lei/l13105.htm'),
 ('cp', 'Código Penal', 'Decreto-Lei nº 2.848, de 7 de dezembro de 1940', 'decreto-lei', 'decretos-lei', 'del', '1940-12-07', '2848', P + 'decreto-lei/del2848compilado.htm'),
 ('cpp', 'CPP', 'Decreto-Lei nº 3.689, de 3 de outubro de 1941', 'decreto-lei', 'decretos-lei', 'del', '1941-10-03', '3689', P + 'decreto-lei/del3689compilado.htm'),
 ('lep', 'LEP', 'Lei nº 7.210, de 11 de julho de 1984', 'lei', 'leis-ordinarias', 'lei', '1984-07-11', '7210', P + 'leis/l7210.htm'),
 ('cdc', 'CDC', 'Lei nº 8.078, de 11 de setembro de 1990', 'lei', 'leis-ordinarias', 'lei', '1990-09-11', '8078', P + 'leis/l8078compilado.htm'),
 ('eca', 'ECA', 'Lei nº 8.069, de 13 de julho de 1990', 'lei', 'leis-ordinarias', 'lei', '1990-07-13', '8069', P + 'leis/l8069.htm'),
 ('lmp', 'Lei Maria da Penha', 'Lei nº 11.340, de 7 de agosto de 2006', 'lei', 'leis-ordinarias', 'lei', '2006-08-07', '11340', P + '_ato2004-2006/2006/lei/l11340.htm'),
 ('alimentos', 'Lei de Alimentos', 'Lei nº 5.478, de 25 de julho de 1968', 'lei', 'leis-ordinarias', 'lei', '1968-07-25', '5478', P + 'leis/l5478.htm'),
 ('alimentos-gravidicos', 'Alimentos gravídicos', 'Lei nº 11.804, de 5 de novembro de 2008', 'lei', 'leis-ordinarias', 'lei', '2008-11-05', '11804', P + '_ato2007-2010/2008/lei/l11804.htm'),
 ('alienacao-parental', 'Alienação parental', 'Lei nº 12.318, de 26 de agosto de 2010', 'lei', 'leis-ordinarias', 'lei', '2010-08-26', '12318', P + '_ato2007-2010/2010/lei/l12318.htm'),
 ('paternidade', 'Investigação de paternidade', 'Lei nº 8.560, de 29 de dezembro de 1992', 'lei', 'leis-ordinarias', 'lei', '1992-12-29', '8560', P + 'leis/l8560.htm'),
 ('jec', 'Juizados Especiais', 'Lei nº 9.099, de 26 de setembro de 1995', 'lei', 'leis-ordinarias', 'lei', '1995-09-26', '9099', P + 'leis/l9099.htm'),
 ('bem-de-familia', 'Bem de família', 'Lei nº 8.009, de 29 de março de 1990', 'lei', 'leis-ordinarias', 'lei', '1990-03-29', '8009', P + 'leis/l8009.htm'),
 ('lindb', 'LINDB', 'Decreto-Lei nº 4.657, de 4 de setembro de 1942', 'decreto-lei', 'decretos-lei', 'del', '1942-09-04', '4657', P + 'decreto-lei/del4657compilado.htm'),
 ('clt', 'CLT', 'Decreto-Lei nº 5.452, de 1º de maio de 1943', 'decreto-lei', 'decretos-lei', 'del', '1943-05-01', '5452', P + 'decreto-lei/del5452compilado.htm'),
 ('drogas', 'Lei de Drogas', 'Lei nº 11.343, de 23 de agosto de 2006', 'lei', 'leis-ordinarias', 'lei', '2006-08-23', '11343', P + '_ato2004-2006/2006/lei/l11343.htm'),
 ('desarmamento', 'Estatuto do Desarmamento', 'Lei nº 10.826, de 22 de dezembro de 2003', 'lei', 'leis-ordinarias', 'lei', '2003-12-22', '10826', P + 'leis/2003/l10.826.htm'),
 ('hediondos', 'Crimes hediondos', 'Lei nº 8.072, de 25 de julho de 1990', 'lei', 'leis-ordinarias', 'lei', '1990-07-25', '8072', P + 'leis/l8072.htm'),
 ('abuso-autoridade', 'Abuso de autoridade', 'Lei nº 13.869, de 5 de setembro de 2019', 'lei', 'leis-ordinarias', 'lei', '2019-09-05', '13869', P + '_ato2019-2022/2019/lei/l13869.htm'),
 ('oab', 'Estatuto da Advocacia', 'Lei nº 8.906, de 4 de julho de 1994', 'lei', 'leis-ordinarias', 'lei', '1994-07-04', '8906', P + 'leis/l8906.htm'),
 ('lgpd', 'LGPD', 'Lei nº 13.709, de 14 de agosto de 2018', 'lei', 'leis-ordinarias', 'lei', '2018-08-14', '13709', P + '_ato2015-2018/2018/lei/l13709.htm'),
 ('marco-civil', 'Marco Civil da Internet', 'Lei nº 12.965, de 23 de abril de 2014', 'lei', 'leis-ordinarias', 'lei', '2014-04-23', '12965', P + '_ato2011-2014/2014/lei/l12965.htm'),
 ('planos-saude', 'Planos de saúde', 'Lei nº 9.656, de 3 de junho de 1998', 'lei', 'leis-ordinarias', 'lei', '1998-06-03', '9656', P + 'leis/l9656.htm'),
 ('idoso', 'Estatuto da Pessoa Idosa', 'Lei nº 10.741, de 1º de outubro de 2003', 'lei', 'leis-ordinarias', 'lei', '2003-10-01', '10741', P + 'leis/2003/l10.741.htm'),
 ('pcd', 'Estatuto da Pessoa com Deficiência', 'Lei nº 13.146, de 6 de julho de 2015', 'lei', 'leis-ordinarias', 'lei', '2015-07-06', '13146', P + '_ato2015-2018/2015/lei/l13146.htm'),
 ('locacao', 'Lei do Inquilinato', 'Lei nº 8.245, de 18 de outubro de 1991', 'lei', 'leis-ordinarias', 'lei', '1991-10-18', '8245', P + 'leis/l8245.htm'),
 ('registros-publicos', 'Registros Públicos', 'Lei nº 6.015, de 31 de dezembro de 1973', 'lei', 'leis-ordinarias', 'lei', '1973-12-31', '6015', P + 'leis/l6015compilada.htm'),
 ('pacote-anticrime', 'Pacote Anticrime', 'Lei nº 13.964, de 24 de dezembro de 2019', 'lei', 'leis-ordinarias', 'lei', '2019-12-24', '13964', P + '_ato2019-2022/2019/lei/l13964.htm'),
]

out, falta = [], []
for i, ap, t, tm, pc, pp, d, n, of in L:
    a = {}
    if i == 'cf':
        a['minutei-ai/leis'] = 'federal/br-federal-constituicao-1988-10-05.md'
        a['ctresb/leis'] = 'constituicao.md'
    else:
        fm = f'federal/br-federal-{tm}-{d}-{n}.md'
        # O minutei guarda em federal/edicoes/ a edicao consolidada quando o arquivo
        # principal e uma edicao antiga (caso da LGPD, sem a Lei 15.352/2026). Prefira-a.
        fe = f'federal/edicoes/br-federal-{tm}-{d}-{n}-consolidada.md'
        if os.path.exists(os.path.join(MIN, fe)):
            a['minutei-ai/leis'] = fe
        elif os.path.exists(os.path.join(MIN, fm)):
            a['minutei-ai/leis'] = fm
        fc = f'federal/{pc}/{d[:4]}/{pp}-{n}-{d}.md'
        if os.path.exists(os.path.join(CTR, fc)):
            a['ctresb/leis'] = fc
    if len(a) < 2:
        falta.append((i, sorted(a)))
    out.append({'id': i, 'apelido': ap, 'titulo': t, 'oficial': of, 'arquivos': a})

json.dump(out, open(os.path.join(RAIZ, 'nucleo.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(out), 'normas; presentes em so uma fonte:', falta)
