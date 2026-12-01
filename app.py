"""ImpactTrace — embedded Relate graph change-impact explorer."""
import json
import os
from pathlib import Path
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse, parse_qs
import relate

ROOT = Path(__file__).resolve().parent
STORE = Path(os.getenv('IMPACTTRACE_STORE', str(ROOT / 'data' / 'impact.rl')))
NODES = [
 ('R1','Requirement','Change wallet transfer limit'), ('R2','Requirement','Require step-up authentication'),
 ('S1','Screen','Transfer confirmation'), ('S2','Screen','Limit settings'),
 ('A1','Service','Transfer API'), ('A2','Service','Risk policy engine'),
 ('C1','Control','Daily transfer threshold'), ('C2','Control','Strong authentication'),
 ('T1','Test','Boundary amount tests'), ('T2','Test','Step-up authentication tests'),
 ('T3','Test','Limit display accessibility'), ('E1','Evidence','Synthetic risk review finding'),
 ('O1','Owner','Payments engineering'), ('O2','Owner','Product design'),
 ('L1','Release','Wallet release candidate')]
EDGES = [('R1','S1','changes'),('R1','S2','changes'),('R1','A1','changes'),('R1','C1','affects'),
 ('R2','A2','changes'),('R2','C2','affects'),('A1','A2','depends on'),('A2','C2','enforces'),
 ('S1','T2','verified by'),('S2','T3','verified by'),('A1','T1','verified by'),('C1','T1','verified by'),
 ('C2','T2','verified by'),('C1','E1','supported by'),('A1','O1','owned by'),('S2','O2','owned by'),
 ('T1','L1','gates'),('T2','L1','gates'),('T3','L1','gates')]

def rows(conn, query, params=None):
    return [dict(r) for r in conn.execute(query, params or {}).fetchall()]

def open_graph():
    STORE.parent.mkdir(parents=True, exist_ok=True)
    conn = relate.connect(database=str(STORE))
    try:
        for ident, kind, name in NODES:
            conn.execute('MERGE (n:Artifact {id: $id}) SET n.kind = $kind, n.name = $name', {'id':ident,'kind':kind,'name':name})
        for source,target,relation in EDGES:
            conn.execute('MATCH (a:Artifact {id:$source}), (b:Artifact {id:$target}) MERGE (a)-[r:LINK {kind:$relation}]->(b)', {'source':source,'target':target,'relation':relation})
        return conn
    except Exception:
        conn.close(); raise

def catalog(conn):
    return rows(conn,'MATCH (n:Artifact) RETURN n.id AS id, n.kind AS kind, n.name AS name ORDER BY n.id')

def impact(conn, ident, depth):
    known = {n['id']: n for n in catalog(conn)}
    if ident not in known: raise ValueError('Unknown artifact')
    paths = {ident: []}; queue = [ident]; links = []
    while queue:
        source = queue.pop(0)
        if len(paths[source]) >= depth: continue
        for edge in rows(conn, 'MATCH (a:Artifact {id:$id})-[r:LINK]->(b:Artifact) RETURN a.id AS source, b.id AS target, r.kind AS relation ORDER BY b.id', {'id':source}):
            links.append(edge)
            if edge['target'] not in paths:
                paths[edge['target']] = paths[source] + [edge]
                queue.append(edge['target'])
    items = [{**known[k], 'distance':len(p), 'path':p} for k,p in paths.items() if k != ident]
    return {'root':known[ident], 'items':items, 'links':links, 'depth':depth, 'release_gates':[i for i in items if i['kind'] in ('Control','Test','Release')]}

class Handler(BaseHTTPRequestHandler):
    def send(self, status, data, content_type):
        self.send_response(status); self.send_header('Content-Type',content_type); self.send_header('Cache-Control','no-store'); self.send_header('X-Content-Type-Options','nosniff'); self.end_headers(); self.wfile.write(data)
    def do_GET(self):
        p = urlparse(self.path)
        try:
            if p.path == '/': return self.send(200,(ROOT/'index.html').read_bytes(),'text/html; charset=utf-8')
            if p.path == '/api/catalog': result = catalog(self.server.graph)
            elif p.path == '/api/impact':
                q = parse_qs(p.query); ident = q.get('id',['R1'])[0]; depth = int(q.get('depth',['4'])[0])
                if not 1 <= depth <= 6: raise ValueError('Depth must be 1–6')
                result = impact(self.server.graph,ident,depth)
            else: return self.send(404,b'Not found','text/plain')
            self.send(200,json.dumps(result).encode(),'application/json')
        except ValueError as e: self.send(400,json.dumps({'error':str(e)}).encode(),'application/json')
        except Exception as e:
            print(type(e).__name__,str(e)); self.send(500,b'{"error":"Graph query failed; inspect server logs"}','application/json')

def main():
    conn = open_graph()
    try:
        server = HTTPServer(('127.0.0.1', int(os.getenv('PORT','8000'))),Handler); server.graph = conn
        print('ImpactTrace: http://127.0.0.1:%s | Relate store: %s' % (server.server_port,STORE)); server.serve_forever()
    except KeyboardInterrupt: pass
    finally: conn.close()
if __name__ == '__main__': main()
