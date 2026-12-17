"""Package relative paths and verify an independent extracted build."""
from pathlib import Path
import zipfile, tempfile, subprocess, sys, json
root = Path(__file__).resolve().parents[1]
archive = root / 'prakash-dealers-local.zip'
files = []
for directory in ('frontend', 'tools', 'tests', 'reports', 'reference', 'security'):
    files.extend(p for p in (root / directory).rglob('*') if p.is_file() and '__pycache__' not in p.parts)
files.extend(p for p in (root / 'source').glob('*') if p.is_file())
files.extend(root / name for name in ('README.md', 'AGENTS.md', 'start-preview.ps1', 'vercel.json', '.vercelignore', '.gitignore'))
with zipfile.ZipFile(archive, 'w', zipfile.ZIP_DEFLATED) as package:
    for path in sorted(set(files)):
        package.write(path, path.relative_to(root).as_posix())
(root / '.tmp').mkdir(exist_ok=True)
with zipfile.ZipFile(archive) as package:
    assert package.testzip() is None
    assert 'frontend/index.html' in package.namelist()
    assert 'tools/serve.py' in package.namelist()
    with tempfile.TemporaryDirectory(prefix='package-check-', dir=root / '.tmp') as folder:
        package.extractall(folder)
        for script in ('tools/build.py', 'tests/check_site.py'):
            subprocess.run([sys.executable, '-B', script], cwd=folder, check=True)
        subprocess.run(['node', 'security/build.mjs'], cwd=folder, check=True)
        subprocess.run(['node', 'security/test.mjs'], cwd=folder, check=True)
print(json.dumps({'archive': str(archive), 'bytes': archive.stat().st_size, 'files': len(set(files)), 'extracted_build_and_checks': 'pass'}, indent=2))
