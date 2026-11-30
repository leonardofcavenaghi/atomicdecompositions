"""Build the catalogue tables (master index and dimension pages) from the normalized record index.

Run without arguments to rewrite the tables, or with ``--check`` to verify
that the published pages agree with ``docs/data/catalog-records.json``.
With ``--ambient`` the ``ambient`` field of every record is first recomputed
from its executable input (flag records) or its record page (toric records).
"""
from __future__ import annotations

import argparse
import ast
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / 'docs/catalog'
RECORDS = ROOT / 'docs/data/catalog-records.json'
HEADER = '| Geometry | Ambient variety | Dimension | Recorded Chern index | Matrix size | h(1,1) | Analysis |'
OLD_HEADERS = (
    '| Geometry | Ambient presentation | Dimension | Recorded Chern index | Ambient dimension | h(1,1) | Analysis |',
)
DIMENSION_PAGES = {
    'points-curves.md': (0, 1),
    'surfaces.md': (2,),
    'threefolds.md': (3,),
    'fourfolds.md': (4,),
    'fivefolds.md': (5,),
    'higher-dimensional.md': None,  # dimension six and higher
}
SUP = str.maketrans('0123456789', '⁰¹²³⁴⁵⁶⁷⁸⁹')
SUB = str.maketrans('0123456789', '₀₁₂₃₄₅₆₇₈₉')
DEGREE_NAMES = {2: 'quadric', 3: 'cubic', 4: 'quartic', 5: 'quintic', 6: 'sextic', 7: 'septic'}
DIMENSION_NAMES = {1: 'curve', 2: 'surface', 3: 'threefold', 4: 'fourfold', 5: 'fivefold',
                   6: 'sixfold', 7: 'sevenfold', 8: 'eightfold'}


def natural_key(text: str):
    return [int(part) if part.isdigit() else part.lower() for part in re.split(r'(\d+)', text)]


def sort_key(record):
    return (-record['dimension'], -record['index'], natural_key(record['title']))


# --- ambient names -----------------------------------------------------------

def projective(n: int) -> str:
    return 'P' + str(n).translate(SUP)


def simple_quotient(kind: str, rank: int, keep: list[int]) -> str:
    """Name of G/P for a simple Lie algebra and its kept simple roots (Bourbaki numbering)."""
    if kind == 'A':
        if len(keep) == 1:
            k = keep[0]
            # keep [n] is presented as the Grassmannian of hyperplanes Gr(n, n+1)
            return projective(rank) if k == 1 else f'Gr({k},{rank + 1})'
        return 'Fl(' + ','.join(map(str, sorted(keep))) + f',{rank + 1})'
    if len(keep) == 1:
        k = keep[0]
        if kind == 'B':
            return f'Q{str(2 * rank - 1).translate(SUP)}' if k == 1 else (f'OG({rank},{2 * rank + 1})' if k == rank else f'OG({k},{2 * rank + 1})')
        if kind == 'C':
            return projective(2 * rank - 1) if k == 1 else f'LG({rank},{2 * rank})' if k == rank else f'IG({k},{2 * rank})'
        if kind == 'D':
            if k == 1:
                return f'Q{str(2 * rank - 2).translate(SUP)}'
            if k in (rank - 1, rank):
                return f'OG({rank},{2 * rank})'
            return f'OG({k},{2 * rank})'
        if kind == 'G':
            return f'G₂/P{str(k).translate(SUB)}'
    if sorted(keep) == list(range(1, rank + 1)):
        return f'{kind}{str(rank).translate(SUB)}/B'
    return f'{kind}{str(rank).translate(SUB)}/P' + ','.join(map(str, keep))


def flag_ambient(algebra: str, keep: list[int]) -> str:
    factors, offset, names = algebra.split('x'), 0, []
    for factor in factors:
        kind, rank = factor[0], int(factor[1:])
        local = [k - offset for k in keep if offset < k <= offset + rank]
        names.append(simple_quotient(kind, rank, local))
        offset += rank
    return '×'.join(names)


TEX_REPLACEMENTS = [
    (r'\\mathbb\s*P\^\{(\d+)\}', lambda m: projective(int(m.group(1)))),
    (r'\\mathbb\s*P_\{([^{}]*)\}', lambda m: 'P_{' + m.group(1) + '}'),
    (r'\\mathcal\s*O\^\{\\oplus\s*(\d+)\}', lambda m: f'O^{m.group(1)}'),
    (r'\)\^\{\\oplus\s*(\d+)\}', lambda m: f')^{m.group(1)}'),
    (r'\\mathcal\s*O', lambda m: 'O'),
    (r'\s*\\oplus\s*', lambda m: ' ⊕ '),
    (r'\s*\\times\s*', lambda m: '×'),
]


def tex_to_text(tex: str) -> str:
    for pattern, repl in TEX_REPLACEMENTS:
        tex = re.sub(pattern, repl, tex)
    return tex.strip()


def toric_ambient(record) -> str:
    page = (CATALOG / record['link'].split('#')[0]).read_text(encoding='utf-8')
    match = re.search(r'Ambient variety:\s*\\\((.+?)\\\)(?: over \\\((.+?)\\\))?', page)
    if match:
        name = tex_to_text(match.group(1))
        return name + (', ' + tex_to_text(match.group(2)).replace('=', ' = ') if match.group(2) else '')
    match = re.search(r'Smooth projective bundle \\\((.+?)\\\)', page)
    if match:  # the variety is itself the toric ambient
        return tex_to_text(match.group(1))
    rays = TORIC_FANS[record["id"]]
    rays = ast.literal_eval(rays) if isinstance(rays, str) else rays
    dimension, picard = len(rays[0]), len(rays) - len(rays[0])
    return f'toric {dimension}-fold, Picard rank {picard}'


TORIC_FANS = {}


def recompute_ambients(records):
    for name in ('toric-threefolds', 'toric-fourfolds', 'toric-fivefolds'):
        for record in json.loads((ROOT / f'docs/data/{name}.json').read_text())['records']:
            TORIC_FANS[record['id']] = record['rays']
    flags = {e['id']: e['input'] for e in json.loads((ROOT / 'docs/data/localization-results.json').read_text())['examples']}
    flags.update({r['id']: r['input'] for r in json.loads((ROOT / 'docs/data/flag-fourfolds.json').read_text())['records']})
    for record in records:
        if record['id'] in flags:
            spec = flags[record['id']]
            if isinstance(spec, str):
                spec = ast.literal_eval(spec)
            record['ambient'] = flag_ambient(spec['algebra'], list(spec['keep']))
        else:
            record['ambient'] = toric_ambient(record)


# --- common names used by the table filter -----------------------------------

def common_names(record, aliases):
    names = []
    match = re.fullmatch(r'P(\d+) / O\((\d+)\)', record['title'])
    if match and int(match.group(2)) in DEGREE_NAMES and record['dimension'] in DIMENSION_NAMES:
        degree, dimension = int(match.group(2)), record['dimension']
        names.append('conic' if (degree, dimension) == (2, 1) else f'{DEGREE_NAMES[degree]} {DIMENSION_NAMES[dimension]}')
    names += [a for a in aliases.get(record['id'], []) if a != record['title']]
    return names


def load_aliases():
    data = json.loads((ROOT / 'docs/data/localization-results.json').read_text())['examples']
    return {e['id']: [a['title'] for a in e['catalog_aliases'] if a['page'] == 'fanography.md'] for e in data}


def display_html(text: str) -> str:
    """Typeset the plain-text notation P_{B}(O^2 ⊕ O(1)) with HTML sub/superscripts.

    Markdown would otherwise read the underscores as emphasis."""
    text = re.sub(r'_\{([^{}]*)\}', r'<sub>\1</sub>', text)
    text = re.sub(r'_([A-Za-z0-9])', r'<sub>\1</sub>', text)
    text = re.sub(r'\^\{([^{}]*)\}', r'<sup>\1</sup>', text)
    text = re.sub(r'\^([0-9]+)', r'<sup>\1</sup>', text)
    return text.replace('_', '\\_')


def geometry_cell(record, aliases, prefix=''):
    cell = f'[{display_html(record["title"])}]({prefix}{record["link"]})'
    names = common_names(record, aliases)
    return cell + (' (' + '; '.join(names) + ')' if names else '')


def analysis_label(row, prefix=''):
    text = '[Operator](' + prefix + row['link'] + ')'
    if row.get('atomic_invariants_link'):
        text += ' · [Hodge and atomic data](' + prefix + row['atomic_invariants_link'] + ')'
    return text


def render_table(records, aliases):
    rows = ''.join(
        f'| {geometry_cell(r, aliases)} | {display_html(r["ambient"])} | {r["dimension"]} | {r["index"]} | '
        f'{r["matrix_rank"]} | {r["h11"]} | {analysis_label(r)} |\n'
        for r in sorted(records, key=sort_key))
    return HEADER + '\n|---|---|---:|---:|---:|---:|---|\n' + rows


ATOMIC_HEADER = '| Geometric presentation | Dimension | Matrix size | Full Hodge-invariant dimension | Data |'
ATOMIC_LABELS = {
    'full_coarse_factors': 'Atomic decomposition',
    'unit_cyclicity_not_established': 'Hodge and spectral data',
    'ambient_sector_incomplete': 'Hodge and ambient spectral data',
}


def render_atomic_page(records, aliases):
    path = CATALOG / 'atomic-invariants.md'
    text = path.read_text(encoding='utf-8')
    prefix, rest = text.split(ATOMIC_HEADER)
    suffix = rest[rest.index('\n</div>'):]
    by_id = {r['id']: r for r in records}
    atomic = json.loads((ROOT / 'docs/data/atomic-invariants.json').read_text())['records']
    rows = []
    for a in atomic:
        r = by_id[a['id']]
        rows.append((sort_key(r), f'| {geometry_cell(r, aliases)} | {a["dimension"]} | {a["ambient_rank"]} | '
                     f'{a["full_hodge_invariant_rank"]} | [{ATOMIC_LABELS[a["classification"]]}]({r["atomic_invariants_link"]}) |'))
    rows.sort(key=lambda row: (row[0][0], row[0][2]))  # dimension, then natural name
    return prefix + ATOMIC_HEADER + '\n|---|---:|---:|---:|---|\n' + '\n'.join(row for _, row in rows) + suffix


def split_prefix(text: str) -> str:
    for header in (HEADER, *OLD_HEADERS):
        if header in text:
            return text.split(header)[0]
    raise ValueError('catalogue table header not found')


def render_pages(records=None):
    if records is None:
        records = json.loads(RECORDS.read_text())['records']
    aliases = load_aliases()
    pages = {CATALOG / 'index.md': records}
    for name, dims in DIMENSION_PAGES.items():
        pages[CATALOG / name] = [r for r in records if (r['dimension'] >= 6 if dims is None else r['dimension'] in dims)]
    rendered = {path: split_prefix(path.read_text(encoding='utf-8')) + render_table(subset, aliases)
                for path, subset in pages.items()}
    rendered[CATALOG / 'atomic-invariants.md'] = render_atomic_page(records, aliases)
    return rendered


def render_index():
    return render_pages()[CATALOG / 'index.md']


COUNT_SENTENCES = {
    'docs/index.md': r'The catalogue has {total} presentations; for {full} of them',
    'docs/catalog/index.md': r'The catalogue has {total} presentations in dimensions {dmin}–{dmax}\. For {full} of them .*?; for {cyclic}, .*?; for {ambient}, ',
    'docs/catalog/atomic-invariants.md': r'Of the {total} presentations, {full} have .*? For {cyclic}, .*? For {ambient}, ',
}


def check_counts(records):
    """The headline counts written in prose must match the atomic-invariant data."""
    counts = json.loads((ROOT / 'docs/data/atomic-invariants.json').read_text())['counts']
    values = dict(total=len(records), full=counts['full_coarse_factors'],
                  cyclic=counts['unit_cyclicity_not_established'], ambient=counts['ambient_sector_incomplete'],
                  dmin=min(r['dimension'] for r in records), dmax=max(r['dimension'] for r in records))
    assert values['full'] + values['cyclic'] + values['ambient'] == values['total'], 'atomic counts do not add up'
    for page, pattern in COUNT_SENTENCES.items():
        text = (ROOT / page).read_text(encoding='utf-8')
        assert re.search(pattern.format(**values), text, re.S), f'Stale catalogue counts in {page}'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    parser.add_argument('--ambient', action='store_true', help='recompute the ambient field of every record')
    args = parser.parse_args()
    if args.ambient:
        data = json.loads(RECORDS.read_text())
        recompute_ambients(data['records'])
        RECORDS.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n')
    pages = render_pages()
    check_counts(json.loads(RECORDS.read_text())['records'])
    for path, text in pages.items():
        if args.check:
            assert path.read_text(encoding='utf-8') == text, f'Catalogue table disagrees with canonical records: {path.name}'
        else:
            path.write_text(text, encoding='utf-8')
    print(f'Catalogue tables synchronized: {len(pages)} pages')


if __name__ == '__main__':
    main()
