import os
import urllib.request

base = 'https://raw.githubusercontent.com/DataTalksClub/llm-zoomcamp/main'
files = [
    ('/01-agentic-rag/code/rag_helper.py', 'rag_helper.py'),
    ('/04-evaluation/code/evaluation_utils.py', 'evaluation_utils.py'),
]

for rel, name in files:
    url = base + rel
    target = os.path.join(os.getcwd(), name)
    urllib.request.urlretrieve(url, target)
    print(f'downloaded {name} -> {target}')
