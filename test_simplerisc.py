import os, subprocess, sys
ROOT = os.path.dirname(os.path.abspath(__file__))
def run(*args):
    return subprocess.run([sys.executable, 'main.py', *args], cwd=ROOT, capture_output=True, text=True, timeout=30)
def test_cli_usage():
    result = run()
    assert 'Usage:' in result.stdout
def test_visual_viewer_exists():
    html = open(os.path.join(ROOT, 'visual.html')).read()
    assert 'Visual Trace' in html and 'Load trace' in html
def test_assembler_input_exists():
    assert os.path.exists(os.path.join(ROOT, 'input.txt'))
