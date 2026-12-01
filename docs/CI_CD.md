# Pipeline de CI e CD do FinTrack

O workflow `.github/workflows/ci.yml` executa em push e pull request para `main`, e também manualmente por `workflow_dispatch`.

## Etapas

1. Checkout do código e preparação do Node.js 24.
2. Validação da sintaxe de `src/finance.js` e `src/script.js` com `npm run check`.
3. Execução dos testes com `npm test`, gravando a saída em `reports/tests.txt`. `pipefail` preserva a falha dos testes mesmo com `tee`.
4. Upload do relatório como artefato `resultados-testes`, inclusive quando os testes falham.
5. Deploy dependente do job de testes. Só roda na `main`, em push ou execução manual; pull requests não publicam.
6. Configuração do Pages, empacotamento de `src/` e publicação. O job apresenta a URL retornada pelo GitHub.

Não há instalação de pacotes ou build: a aplicação é estática e os testes usam bibliotecas nativas do Node. Há limites de tempo e serialização dos deploys. Permissões de escrita em Pages e emissão do token OIDC ficam no job de deploy.

## Publicação e demonstração

O repositório de entrega confirmado é `https://github.com/rth-ur/controle_financeiro`. A execução remota de 30/11/2026 foi aprovada nos jobs de validação, testes e deploy: `https://github.com/rth-ur/controle_financeiro/actions/runs/46335956910`. A aplicação foi publicada em `https://rth-ur.github.io/controle_financeiro/` e validada no navegador.

No repositório de destino, abrir Settings → Pages e escolher GitHub Actions como origem. Enviar os arquivos para `main` ou integrar um pull request. Em Actions, abrir CI / CD, conferir o commit, os logs de validação e testes, baixar o artefato e abrir a URL do job deploy. Validar CM08 e guardar a URL da execução e da aplicação na checklist.

Para demonstrar que falhas bloqueiam publicação, em uma branch de demonstração alterar temporariamente uma expectativa de teste, abrir PR e observar o job vermelho. Corrigir a expectativa e observar o sucesso. Não integrar a falha proposital na `main`. O bloqueio de merge requer proteção de branch configurada separadamente; `needs: test` já condiciona o deploy ao sucesso dos testes.

O workflow e a hospedagem foram demonstrados. Uma falha em CDN, Supabase ou AwesomeAPI ainda pode afetar a aplicação publicada mesmo com CI verde.
