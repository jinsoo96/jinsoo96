"""README 의 Recently Updated 칸을 공개 저장소의 마지막 커밋 순으로 다시 쓴다.

본인 계정의 공개 저장소 중 포크 · 보관 · 미러(설명이 "Mirror of" 로 시작) · 프로필 저장소를 빼고,
기본 가지 마지막 커밋 날로 줄 세워 위에서 SHOW 개를 싣는다. 문구는 LINES 가 있으면 그것을, 없으면 저장소 설명을 쓴다.
pushed_at 은 커밋 없이 가지 · 태그만 올려도 바뀌어 순서 기준으로 쓰지 않는다.
"""
import json
import os
import re
import urllib.request

OWNER = 'jinsoo96'
SHOW = 6
README = 'README.md'
START, END = '<!-- recent-repos:start -->', '<!-- recent-repos:end -->'

# 저장소 설명이 길거나 거친 곳만 README 에 실을 한 줄을 따로 둔다
LINES = {
    'js-Aegis': ('XGEN Aegis', 'AI governance, management and control kept in one ontology and operated through chat.'),
    'missile-studio': ('missile-studio', 'A personal LLM studio that brings model providers, local MCP servers and remote agent servers into one place.'),
    'js-omnifuse': ('OmniFuse', 'Backend-agnostic one-shot GraphRAG that fuses vector and graph seeds into a single synthesis.'),
    'js-ontology-build': ('xgen-ontology-build', 'Builds a clean knowledge graph from documents and tables on any graph store, and searches it in one pass.'),
    'js-image-studio': ('js-image-studio', 'Prompt-driven image generation, LoRA training and harness-based review on a self-hosted GPU server through MCP.'),
    'alterlens': ('ALTERLENS', 'A mobile web app that redraws the street and the people in the camera frame into another world in real time.'),
    'xgen-seepage': ('xgen-seepage', 'An offline-installable XGEN connector for Excel and CSV with live in-workbook editing.'),
    'jermes': ('Jermes', 'An agent that learns skills and tools from finished runs and keeps only what measurably works.'),
    'xgen-maker': ('XGEN MAKER', 'Query-driven development automation over a deterministic, cross-repository code knowledge graph.'),
    'xgen-harness-executor': ('xgen-harness', 'A 10-stage agent execution engine published on PyPI as xgen-harness.'),
    'xgen-creator': ('XGEN CREATOR', 'Source-grounded deliverable automation with a live bridge from the UI to the source line.'),
    'forge-engineering': ('Forge Engineering', 'Agents that rewrite their own harness under versioned, benchmark-gated control.'),
}


def gh(path):
    req = urllib.request.Request(f'https://api.github.com/{path}', headers={'Accept': 'application/vnd.github+json', 'User-Agent': f'{OWNER}-profile'})
    token = os.environ.get('GITHUB_TOKEN')
    if token:
        req.add_header('Authorization', f'Bearer {token}')
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def clean(text):
    text = re.sub(r'\s*[—–]\s*', ', ', text or '').strip()
    return text if text.endswith('.') else text + '.'


def main():
    repos = [r for r in gh(f'users/{OWNER}/repos?type=owner&per_page=100&sort=pushed')
             if not (r['fork'] or r['archived'] or r['private'] or r['name'].lower() == OWNER.lower()
                     or (r.get('description') or '').startswith('Mirror of'))
             and (r['name'] in LINES or r.get('description'))]
    rows = []
    for r in repos[:SHOW * 3]:
        head = gh(f"repos/{OWNER}/{r['name']}/commits?per_page=1")
        if head:
            rows.append((head[0]['commit']['committer']['date'][:10], r))
    rows.sort(key=lambda x: x[0], reverse=True)
    out = []
    for date, r in rows[:SHOW]:
        title, line = LINES.get(r['name'], (r['name'], clean(r['description'])))
        meta = ' · '.join(x for x in (r.get('language'), 'updated ' + date.replace('-', '.')) if x)
        out.append(f"- **[{title}]({r['html_url']})** &nbsp;<sub>{meta}</sub><br/>\n  {line}")
    block = START + '\n' + '\n'.join(out) + '\n' + END
    text = open(README, encoding='utf-8').read()
    new = re.sub(re.escape(START) + r'.*?' + re.escape(END), lambda _: block, text, flags=re.S)
    if new != text:
        open(README, 'w', encoding='utf-8', newline='\n').write(new)
        print('README updated')
    else:
        print('no change')


if __name__ == '__main__':
    main()
