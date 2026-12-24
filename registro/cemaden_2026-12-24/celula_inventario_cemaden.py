# SAB: inventário dos ZIPs do Cemaden que estão no Drive (SAB INMET/CEMADEN). Célula única do Colab, só leitura.
# Diz de cada ZIP: SHA-256, tipo das estações (última letra do código), datas, sensores e estações por UF. Não corrige nem compara valores.
# Grava só o INVENTARIO_CEMADEN_2.txt no Meu Drive. O que já terminou fica no arquivo: se a sessão cair, rode de novo e ele continua.
import collections, glob, hashlib, os, zipfile

PASTA = None                 # None: procura sozinho a pasta CEMADEN no Drive
SAIDA = '/content/drive/MyDrive/INVENTARIO_CEMADEN_2.txt'
JA_FEITO = ('10de049f74d141678b20d19216c56e31',)            # requisição 222822, inventariada em 23/12/2026
CAMPOS = ['codestacao', 'datahora', 'id_sensor', 'uf']


def sha256(cam):
    h = hashlib.sha256()
    with open(cam, 'rb') as f:
        while b := f.read(1 << 24):
            h.update(b)
    return h.hexdigest()


def le_csv(z, nome, soma):
    import pyarrow as pa, pyarrow.compute as pc, pyarrow.csv as pv
    with z.open(nome) as f:
        cab = f.readline().decode('utf-8-sig')
    sep = ';' if cab.count(';') > cab.count(',') else ','
    colunas = [c.strip().strip('"') for c in cab.strip().split(sep)]
    if not set(CAMPOS) <= set(colunas):
        soma['avisos'].append(f'{nome}: outro formato, sem ler ({cab.strip()[:120]})')
        return
    with z.open(nome) as f:
        r = pv.open_csv(f, read_options=pv.ReadOptions(block_size=1 << 26, column_names=colunas, skip_rows=1), parse_options=pv.ParseOptions(delimiter=sep),
                        convert_options=pv.ConvertOptions(include_columns=CAMPOS, column_types={c: pa.string() for c in CAMPOS}))
        for bloco in r:
            t = pa.Table.from_batches([bloco])
            soma['linhas'] += len(t)
            d = pc.min_max(t['datahora']).as_py()
            soma['ini'], soma['fim'] = min(soma['ini'] or d['min'], d['min']), max(soma['fim'] or d['max'], d['max'])
            for x in pc.value_counts(t['id_sensor']).to_pylist():
                soma['sensores'][x['values']] += x['counts']
            t = t.append_column('ano', pc.utf8_slice_codeunits(t['datahora'], 0, 4))
            for x in t.group_by(['codestacao', 'uf', 'ano']).aggregate([]).to_pylist():
                soma['estações'][x['codestacao']] = x['uf']
                soma['anos'][x['ano']].add(x['codestacao'])


def inventario(cam):
    soma = {'linhas': 0, 'ini': None, 'fim': None, 'sensores': collections.Counter(), 'estações': {}, 'anos': collections.defaultdict(set), 'avisos': []}
    out = [f'## {os.path.basename(cam)}', f'bytes {os.path.getsize(cam)}; SHA-256 {sha256(cam)}']
    with zipfile.ZipFile(cam) as z:
        nomes = [i for i in z.infolist() if not i.is_dir()]
        out.append(f'arquivos dentro: {len(nomes)}: ' + '; '.join(f'{i.filename} ({i.file_size} bytes)' for i in nomes[:15]))
        for i in nomes:
            if i.filename.lower().endswith('.csv'):
                le_csv(z, i.filename, soma)
            else:
                soma['avisos'].append(f'{i.filename}: não é CSV, sem ler')
    letra = collections.Counter(e[-1:] for e in soma['estações'])
    out += [f"linhas {soma['linhas']}; de {soma['ini']} a {soma['fim']}",
            f"estações {len(soma['estações'])}; pela última letra do código: {dict(letra)}",
            'por UF: ' + ', '.join(f'{u} {n}' for u, n in sorted(collections.Counter(soma['estações'].values()).items())),
            'estações com registro por ano: ' + ', '.join(f'{a} {len(e)}' for a, e in sorted(soma['anos'].items())),
            'sensores (linhas): ' + ', '.join(f'{s} {n}' for s, n in sorted(soma['sensores'].items(), key=lambda x: (len(x[0]), x[0])))]
    return '\n'.join(out + soma['avisos'][:20]) + '\n\n'


def rodar(pasta, saida):
    feito = open(saida, encoding='utf-8').read() if os.path.exists(saida) else ''
    zips = sorted(glob.glob(os.path.join(glob.escape(pasta), 'PED_Cemaden_*.zip')), key=os.path.getsize)
    if not zips:
        raise SystemExit(f'❌ nenhum PED_Cemaden_*.zip em {pasta}')
    for cam in zips:
        nome = os.path.basename(cam)
        if any(x in nome for x in JA_FEITO) or f'## {nome}\n' in feito:
            print('já feito:', nome)
            continue
        print('lendo:', nome, round(os.path.getsize(cam) / 1e6), 'MB', flush=True)
        texto = inventario(cam)
        with open(saida, 'a', encoding='utf-8') as f:
            f.write(texto)
        print(texto)
    print('✅ pronto:', saida)


if __name__ == '__main__' and os.path.isdir('/content'):
    from google.colab import drive
    drive.mount('/content/drive')
    achadas = [PASTA] if PASTA else [d for d in glob.glob('/content/drive/MyDrive/**/CEMADEN', recursive=True) if glob.glob(d + '/PED_Cemaden_*.zip')]
    if len(achadas) != 1:
        raise SystemExit(f'❌ achei {len(achadas)} pasta(s) CEMADEN: {achadas}; preencha PASTA e rode de novo.')
    rodar(achadas[0], SAIDA)
