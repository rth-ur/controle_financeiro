from pathlib import Path
def edit(file,changes):
 p=Path(file)
 s=p.read_text(encoding="utf8")
 for prefix,repl in changes:
    old=next(line for line in s.splitlines() if line.startswith(prefix))
    s=s.replace(old,repl,1)
 p.write_bytes(s.encode())
edit("src/index.html",[
('            <div class="srow"><div class="sr-info"><div class="sr-label">Autenticação 2 fatores','            <div class="srow"><div class="sr-info"><div class="sr-label">Autenticação em dois fatores</div><div class="sr-desc">Indisponível nesta versão</div></div></div>'),
('            <div class="srow"><div class="sr-info"><div class="sr-label">Encerrar sessão automaticamente','            <div class="srow"><div class="sr-info"><div class="sr-label">Duração da sessão</div><div class="sr-desc">Por padrão, 15 minutos a partir do login. Recarregar exige nova entrada.</div></div></div>'),
('      <span class="set-title">Configurações','      <span class="set-title">Configurações · prévia</span>'),
('        <div class="spanel" id="sp-notif">','        <div class="spanel" id="sp-notif"><p role="note">Simulação visual. Nenhuma notificação é enviada.</p>'),
('        <div class="spanel" id="sp-financeiro">','        <div class="spanel" id="sp-financeiro"><p role="note">Simulação visual. Estas opções não alteram os cálculos.</p>')])
edit("README.md",[("**Limite de validação","**Validação em 13/12/2026.** A [auditoria](docs/projeto-final/AUDITORIA_FINAL.md) verificou a stack em porta alternativa, a migração e a leitura de uma meta após recriação dos containers com o mesmo volume. Se 8080 estiver ocupada, consulte o [roteiro de entrega](docs/projeto-final/CHECKLIST_ENTREGA.md)."),
("GitHub Actions preserva","A [execução 49029069195](https://github.com/rth-ur/controle_financeiro/actions/runs/49029069195) falhou na integração de navegador. Compose e deploy foram pulados. Pages hospeda arquivos estáticos e não executa a API. Demonstre a aplicação pelo Compose.")])
p=Path('README.md')
p.write_bytes(p.read_text(encoding='utf8').replace('desempenho, Docker/PostgreSQL, recuperação','desempenho, recuperação').encode())
