# Handover — arquivo histórico

## Recuperar no futuro
1. Localizar a cópia privada `thinknew-arquivo-historico-v1.0.0-rc1.zip` entregue ao proprietário. Verificar SHA-256 conforme CLOSURE.md.
2. Extrair e abrir `visualizacao/index.html`, preferencialmente offline. Não executar os HTML/JS históricos armazenados como .txt.
3. Executar `python3 scripts/verificar.py` para verificar os 177 ficheiros do manifesto.
4. Para montar uma cópia privada com os 10 recursos tipográficos, usar os dois ZIP de origem já detidos pelo proprietário: `thinknew-arquivo-historico-consolidado-v2.zip` e `thinknew-wayback-results.zip`. Na pasta RC1 extraída: `python3 scripts/montar_arquivo_privado.py --sources /pasta/dos/zips --out /pasta/nova`. A montagem local cria um manifesto próprio e `visualizacao/index-com-fontes.html`. Verificar com o mesmo script.
5. Conservar duas cópias privadas independentes do arquivo local completo e os ZIP de origem (estes últimos também preservam evidência bruta e não devem ser publicados).

## Continuidade
Sem manutenção recorrente obrigatória; não é necessário alojamento. O GitHub público não é backup completo. Direitos de redistribuição de terceiros e conteúdos institucionais não confirmados de modo suficiente para republicação. Não copiar payloads históricos ou dados brutos para a branch pública. Uma futura migração ou publicação exige decisão expressa e revisão de segurança/direitos.

Estado: aguarda confirmação da cópia local e aprovação explícita para merge/release. P00 de um eventual website novo permanece fora do âmbito de encerramento.

## Adenda de continuidade
O proprietário informou ter eliminado as cópias no Mac. A instrução anterior de localização local fica condicionada à recuperação dos arquivos de origem. O objetivo passa a ser preservação remota privada, com hashes registados em CLOSURE.md. Não assumir que os arquivos estão no GitHub antes de verificar a transferência. A cópia RC1 permite visualização offline sem os dez recursos tipográficos; a recuperação integral da tipografia exige os arquivos de origem. Sem publicação nem novo desenvolvimento.

## Adenda final de localização (2026-12-10)
A cópia remota privada do RC1 já existe e foi verificada byte a byte por SHA-256. Recuperar em `ajmeireles/thinknew-historical-archive`, branch main, ficheiro `thinknew-arquivo-historico-v1.0.0-rc1.zip`. Verificar o manifesto e abrir a visualização offline. As instruções anteriores sobre a montagem tipográfica dependem dos ZIP de origem, cuja preservação remota não está confirmada. Não presumir segunda cópia de segurança. Mantém-se a proibição de publicar o site.
