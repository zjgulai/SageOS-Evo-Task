#!/usr/bin/env python3
"""Validate the document project without running the product."""
import argparse
import json
from pathlib import Path
import re


BASELINE = '69806403d178b24e13f29b2714c2fe37ace4d4a5'
EXPECTED_SOURCE_COUNTS = {'EXT-V1': (56,23), 'EXT-V2': (72,37), 'CHAT-V3': (24,5), 'BE-V1': (12,5), 'FE-V1': (14,4), 'IA-V2': (66,21)}
REQUIRED = ['README.md', 'LICENSE', '.gitignore', '01-unified-proposal.md', '02-to-spec.md', '03-to-ticket.md', 'sources.json', 'source-baseline.json', 'cleanup-plan.json', 'docs/consolidation.md', 'docs/contracts-and-examples.md', 'docs/implementation-and-acceptance.md', 'docs/stitch-prompts.md', 'docs/review.md', 'evidence/README.md', 'evidence/research-results.json']


def parse(root):
    spec = (root/'02-to-spec.md').read_text(encoding='utf-8')
    req = [{'id':m[1], 'title':m[2]} for m in re.finditer(r'^### (EVO-R\d{3}) (.+)$', spec, re.M)]
    tickets=[]
    text=(root/'03-to-ticket.md').read_text(encoding='utf-8')
    for line in text.splitlines():
        if not re.match(r'^\| EVO-T\d{2} \|',line): continue
        cells=[x.strip() for x in line.strip('|').split('|')]
        if len(cells)!=5: raise ValueError('Invalid ticket row '+line)
        tickets.append({'id':cells[0], 'title':cells[1], 'priority':cells[2], 'dependencies':re.findall(r'EVO-T\d{2}',cells[3]), 'requirements':re.findall(r'EVO-R\d{3}',cells[4]), 'status':'not-started'})
    for r in req: r['tickets']=[t['id'] for t in tickets if r['id'] in t['requirements']]
    return {'schema':'sageos.evo.trace.v1','baseline':BASELINE,'requirements':req,'tickets':tickets,'boundary':'Documentation requirements and product tasks only; not product acceptance.'}


def validate(root):
    errors=[]
    for name in REQUIRED:
        if not (root/name).is_file():errors.append('Missing required file '+name)
    if errors:return errors,{}
    files=[p for p in root.rglob('*') if p.is_file() and '.git' not in p.parts and '__pycache__' not in p.parts]
    for p in files:
        name=str(p.relative_to(root))
        if p.suffix in ('.md','.json','.py','.yml','.yaml') or p.name in ('LICENSE','.gitignore'):
            try:text=p.read_text(encoding='utf-8')
            except UnicodeError:errors.append('Invalid UTF-8 '+name);continue
            if '\0' in text:errors.append('NUL byte '+name)
            if re.search(r'/(?:Users|private/tmp)/|(?:file|lody):/{2}',text):errors.append('Private local path/attachment '+name)
            if re.search(r'-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY|\bgh[pousr]_[A-Za-z0-9]{20,}|\bgithub_pat_[A-Za-z0-9_]{20,}|\bsk-ant-[A-Za-z0-9_-]{20,}',text):errors.append('Potential credential '+name)
            if p.suffix=='.json':
                try:json.loads(text)
                except ValueError:errors.append('Invalid JSON '+name)
            if p.suffix=='.md':
                for link in re.findall(r'\]\(([^)]+)\)',text):
                    if link.startswith(('http://','https://','#','mailto:')):continue
                    target=link.split('#',1)[0]
                    if not (p.parent/target).exists():errors.append('Broken link '+name+' -> '+target)
                    try:(p.parent/target).resolve().relative_to(root.resolve())
                    except ValueError:errors.append('Link escapes repository '+name)
        if any(x in p.parts for x in ('node_modules','.lody')) or p.name=='.env' or p.suffix in ('.zip','.tgz','.pem','.key') or p.name.startswith('credentials'):
            errors.append('Forbidden public file '+name)
    actual=parse(root)
    req_ids=[r['id'] for r in actual['requirements']]
    ticket_ids=[t['id'] for t in actual['tickets']]
    if req_ids!=[f'EVO-R{x:03d}' for x in range(1,97)]:errors.append('Requirement IDs are not exactly EVO-R001..096')
    if ticket_ids!=[f'EVO-T{x:02d}' for x in range(1,31)]:errors.append('Ticket IDs are not exactly EVO-T01..30')
    req_set=set(req_ids);ticket_set=set(ticket_ids)
    graph={t['id']:t['dependencies'] for t in actual['tickets']}
    for r in actual['requirements']:
        if not r['tickets']:errors.append('Uncovered requirement '+r['id'])
    tt=(root/'03-to-ticket.md').read_text()
    for t in actual['tickets']:
        if not re.search(r'^### '+re.escape(t['id'])+r' ',tt,re.M):errors.append('Missing detailed ticket '+t['id'])
        for dep in t['dependencies']:
            if dep not in ticket_set:errors.append('Unknown dependency '+dep)
        for r in t['requirements']:
            if r not in req_set:errors.append('Unknown requirement '+r)
    visiting=set();visited=set()
    def visit(node):
        if node in visiting:errors.append('Dependency cycle '+node);return
        if node in visited or node not in graph:return
        visiting.add(node)
        for dep in graph[node]:visit(dep)
        visiting.remove(node);visited.add(node)
    for node in graph:visit(node)
    if (root/'traceability.json').exists() and json.loads((root/'traceability.json').read_text())!=actual:errors.append('Traceability differs from canonical spec/ticket')
    source=json.loads((root/'sources.json').read_text())
    if source['baseline']!=BASELINE:errors.append('Source baseline differs')
    for sid,(rc,tc) in EXPECTED_SOURCE_COUNTS.items():
        rr=[r for r in source['requirements'] if r['source']==sid];tr=[t for t in source['tickets'] if t['source']==sid]
        if len(rr)!=rc or len(tr)!=tc:errors.append('Legacy counts differ '+sid)
    for family,target_set in [('requirements',req_set),('tickets',ticket_set)]:
        seen=set()
        for row in source[family]:
            key=(row['source'],row['oldId'])
            if key in seen:errors.append('Duplicate source ID '+str(key))
            seen.add(key)
            if not row['newIds']:errors.append('Missing legacy mapping '+str(key))
            if not set(row['newIds']).issubset(target_set):errors.append('Unknown mapped target '+str(key))
    for p in root.glob('*to-spec*'):
        if p.name!='02-to-spec.md':errors.append('Parallel specification '+p.name)
    for p in root.glob('*to-ticket*'):
        if p.name!='03-to-ticket.md':errors.append('Parallel ticket plan '+p.name)
    spec=(root/'02-to-spec.md').read_text()
    for m in re.finditer(r'EVO-R\d{3}|EVO-T\d{2}',spec):
        if m[0] not in req_set|ticket_set:errors.append('Stale reference '+m[0])
    for needle in ['工作流、进行中、收件、成果','市场、扩展包、连接器、技能','未知','同步','opaque ref','不授予发布资格','0命中不写','百分点与百分比']:
        if needle not in spec:errors.append('Missing protected rule '+needle)
    baseline=json.loads((root/'source-baseline.json').read_text())
    if baseline['commit']!=BASELINE or baseline['dsh']!='0.2.2-rc.5':errors.append('Product pin changed')
    counts={'requirements':len(req_ids),'tickets':len(ticket_ids),'sourcePackages':len(source['sources']),'legacyRequirements':len(source['requirements']),'legacyTickets':len(source['tickets'])}
    mandatory_owners = {
        'EVO-R012': ['EVO-T06'], 'EVO-R013': ['EVO-T04', 'EVO-T06', 'EVO-T22'],
        'EVO-R074': ['EVO-T10', 'EVO-T24'],
        'EVO-R075': ['EVO-T13', 'EVO-T25'],
        'EVO-R062': ['EVO-T28'], 'EVO-R063': ['EVO-T28'],
    }
    for requirement, owners in mandatory_owners.items():
        actual_owners = [t['id'] for t in actual['tickets'] if requirement in t['requirements']]
        if not set(owners).issubset(actual_owners): errors.append('Missing domain owner '+requirement)
    if 'EVO-T10' not in graph.get('EVO-T24', []): errors.append('Chat recovery missing operation dependency')
    if not {'EVO-T03','EVO-T05'}.issubset(graph.get('EVO-T04', [])): errors.append('Skill readiness missing connection/knowledge dependencies')
    details = dict(re.findall(r'^### (EVO-T\d{2}) ([\s\S]+?)(?=^### EVO-T|^## 3\.|\Z)',tt,re.M))
    required_evidence = {
        'EVO-T04': ['依赖', '缺必需', '同名', '本次可执行'],
        'EVO-T06': ['流程定义与运行实例', '停用自动化不删除流程', '触发输入', '专家和流程的知识库/连接/工具依赖'],
        'EVO-T22': ['专家依赖来源明确', 'EVO-T28'],
        'EVO-T10': ['原operationId核对', '不再次新提交'],
        'EVO-T13': ['素材/证明材料/背景', '内容摘要', '增删替换生成新包'],
        'EVO-T25': ['包/素材版本和角色', '同名文件'],
        'EVO-T28': ['授权范围/期限/撤销结果', 'unknown保留草稿'],
    }
    for ticket, needles in required_evidence.items():
        for needle in needles:
            if needle not in details.get(ticket, ''): errors.append('Missing ticket evidence '+ticket+' '+needle)
    return errors,counts


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--refresh',action='store_true')
    args=parser.parse_args();root=Path(__file__).resolve().parents[1]
    if args.refresh:
        (root/'traceability.json').write_text(json.dumps(parse(root),ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    errors,counts=validate(root)
    report={'status':'passed' if not errors else 'failed','counts':counts,'errors':errors,'scope':'Document IDs, source mapping, dependencies, links and public-content checks. No Sanbao implementation or runtime acceptance tests executed.'}
    print(json.dumps(report,ensure_ascii=False,indent=2))
    raise SystemExit(bool(errors))


if __name__=='__main__':main()
