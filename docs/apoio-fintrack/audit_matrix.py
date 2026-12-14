from pathlib import Path
from collections import Counter
import re
d=Path("docs/projeto-final")
rows=[l.split("|") for l in (d/"AUDITORIA_FINAL.md").read_text(encoding="utf-8-sig").splitlines() if re.match(r"^\| \d\d ",l)]
print(Counter(r[3] for r in rows))
ids="BRD-01–08 SRS-01–02 PLN-01 PLN-01 PLN-02 UML-01–04 API-01 API-02 SEC-01/03 SEC-02 CRUD-01–03 API-03 ERR-01 TST-01–02 DB-01 DB-02 ARC-01 ARC-01 CODE-01 DOC-01 REP-01–02 EVD-01 DEM-01".split()
p=d/"MATRIZ_REQUISITOS.md"
s=p.read_text(encoding="utf8")
header="""## Parecer vigente em 13/12/2026

A [auditoria final](AUDITORIA_FINAL.md) substitui as classificações históricas para a decisão de entrega. Dos 23 critérios avaliados, 15 estão comprovados, 7 parciais e 1 não atendido. Os IDs compartilhados foram desdobrados conforme os critérios solicitados. DOC-02 é transversal à ERS, arquitetura e diagramas. TEC-01 permite Python. VAL-01 e U-01/02 não acrescentam itens à contagem. A apresentação em sala permanece sem verificação.

Nº | Referência | Critério | Situação | Prova e ressalvas
---|---|---|---|---
"""
for key,r in zip(ids,rows,strict=True):
 header+=" | ".join(x.strip() for x in (r[1],key,*r[2:5]))+"\n"
p.write_text(s.splitlines()[0]+"\n\n"+header+"\n## Histórico de avaliações\n\n"+s[s.index("Data:"):],encoding="utf8")
for path,notice in [('APRESENTACAO.md','Guia histórico das suítes anteriores. Para apresentar a versão FastAPI com PostgreSQL, siga o [checklist atual](docs/projeto-final/CHECKLIST_ENTREGA.md).'),('docs/projeto-final/ARQUITETURA_PROPOSTA.md','Os diagramas desta proposta são históricos. Consulte os [quatro desenhos da implementação e a validação PostgreSQL](AUDITORIA_FINAL.md).')]:
 p=Path(path)
 title,body=p.read_text(encoding="utf8").split("\n",1)
 p.write_text(title+"\n\n> "+notice+"\n"+body,encoding="utf8")
