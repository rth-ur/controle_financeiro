from pathlib import Path
import hashlib,re
d=Path("docs/projeto-final/evidencias")
p=d/"INDICE_EVIDENCIAS.md"
t=p.read_text(encoding="utf8")
for w in "Documentação evidências Criação Saída temporário migrações Descrição saudáveis Integração operações Evolução três Serviços evolução verificações revisões disponível Índice Reprodução Código Tráfego Distribuição referências aleatório contínua módulos Execução métodos lançamento são código revisão transações após Persistência exclusão São inválidos reproduzível Confirmação diagnóstico Três sequência Gestão saída autorização Formulário depreciação".split():
 t=t.replace(re.sub('[^a-zA-Z]','?',w),w)
assert '?' not in t
for n,stem in enumerate(['meta','evento']):
 for k,tag in enumerate(['editar','salvo','confirmar','excluido']):
  f='complemento/'+stem+'-'+tag+'.png'
  desc=['Formulário de edição','Resultado da alteração','Confirmação de exclusão','Consulta após exclusão'][k]
  code=['RF07','RF08'][n]
  t+=f'\nE{45+4*n+k} | [{f}]({f}) | 13/12/2026 | {code} | Chrome, conta fictícia complementar | {desc} ({stem}) | `{hashlib.sha256((d/f).read_bytes()).hexdigest()}`'
f='complemento/http.txt'
t+=f'\nE53 | [{f}]({f}) | 13/12/2026 | RF07 e RF08 | Tráfego complementar do Playwright | POST 201, PATCH 200 e DELETE 204 nos dois recursos | `{hashlib.sha256((d/f).read_bytes()).hexdigest()}`\n'
p.write_text(t.replace('\n\nE45','\nE45'),encoding='utf8')
