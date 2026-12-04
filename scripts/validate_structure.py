"""Validate the curriculum scaffold without external dependencies."""
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
catalog = json.loads((ROOT / 'catalog/chapters.json').read_text(encoding='utf-8'))
chapters = catalog['chapters']
assert len(chapters) == 23 and len({c['id'] for c in chapters}) == 23
assert [c['id'] for c in chapters] == [f'{i:02d}' for i in range(1, 24)]
for chapter in chapters:
    base = ROOT / chapter['path']
    assert len(chapter['topics']) >= 5, chapter['title']
    for name in ('README.md','theory/README.md','notebooks/README.md','code/README.md','visuals/README.md','exercises/README.md','exercises/solutions/README.md','datasets/README.md','references/README.md'):
        assert (base / name).is_file(), base / name
for md in ROOT.rglob('*.md'):
    text = md.read_text(encoding='utf-8')
    targets = re.findall(r'\]\(([^)]+)\)', text) + re.findall(r'src="([^"]+)"', text)
    for target in targets:
        target = target.split('#', 1)[0]
        if target and '://' not in target:
            assert (md.parent / target).exists(), (md.relative_to(ROOT), target)
print(f'Validated {len(chapters)} chapters and local Markdown links.')
