# Relatório de encerramento — Thinknew Historical Website Archive

Data: 2026-12-10. Estado: READY FOR OWNER REVIEW / PASS WITH LIMITATIONS; não CLOSED.

## Âmbito
Preservação histórica para memória futura, sem site novo, sem publicação online, sem alojamento, sem alterações DNS. Feedback do proprietário sobre motor original: avaliação visual preliminar positiva.

## Evidências e auditoria
Cópia privada candidata: thinknew-arquivo-historico-v1.0.0-rc1.zip.
SHA-256 do ZIP entregue: e003ff0c3ae85b25060ab77c6805815feb20a4efa6080fa44b1993ecd6279f73
Tamanho: 8 440 467 bytes; 178 entradas. Verificados: CRC do ZIP e 177 hashes SHA-256 do manifesto. V4: 159 hashes confirmados; 39 HTML Arquivo.pt e 25 ficheiros distintos adicionais Wayback, todos com digest declarado correspondente; total 64 ficheiros e 43 conteúdos distintos. Quatro recursos gráficos Wayback com digest confirmado. Dez recursos tipográficos verificados nos ZIP do proprietário; bytes não incluídos no ZIP RC1, montagem local disponível.

Teste efetivo de extração do RC1, script de verificação, montagem local com os dois ZIP do proprietário e 189 hashes do manifesto local: PASS. Chromium em modo offline (set_content): seleção das três gerações, seis/nove slides nas edições institucionais, navegação anterior/seguinte, um slide visível após transições, zero erros de página e zero pedidos HTTP(S). A tipografia Raleway não ficou confirmada nas duas edições institucionais no teste final; Safari e fidelidade visual pixel a pixel não verificados. O contador inicial é aproximado. Não há garantia de cobertura integral da Internet, nem código servidor/base de dados recuperados. Bibliotecas legadas não aprovadas para produção.

## Tarefas F01–F06
- F01: RC1 consolidado; montagem autónoma com fontes testada neste ambiente. Proprietário ainda precisa executar a montagem ou guardar os dois ZIP de fonte com o RC1.
- F02: documentação, hashes e evidências no GitHub público. Payloads históricos, imagens e fontes permanecem privados, sem autorização expressa suficiente de redistribuição; cópia integral não publicada.
- F03: auditoria realizada com limitações acima.
- F04: documentação de encerramento preparada.
- F05: merge pendente de autorização explícita e validação de branch.
- F06: versão v1.0.0/tag/release pendente de autorização e mecanismo de criação disponível.

## Gate final
Confirmar posse dos backups privados, aceitar limitações e âmbito de documentação pública, aprovar merge e criação de versão estável. Não criar GitHub Pages nem modificar domínio. Encerramento formal apenas depois destas verificações.

## Adenda — preservação independente do computador local (2026-12-10)
O proprietário informou ter eliminado os ficheiros do Mac. Os arquivos continuam acessíveis nesta sessão; não se presume uma cópia local nem uma cópia remota privada. Revalidação efetiva: CRC RC1, 177/177 hashes e 10/10 referências tipográficas nos dois arquivos de origem, todos correspondentes. RC1 permanece byte a byte inalterado.

Destino proposto: repositório privado separado `ajmeireles/thinknew-historical-archive`, exclusivamente para preservação, sem Pages ou deploy. O conector disponível não disponibiliza criação de repositórios, transferência direta do ZIP local ou criação de releases. A criação do repositório e transferência binária não foram efetuadas. A documentação pública não substitui a cópia privada. Não colocar conteúdo histórico no repositório público.

| Arquivo | Bytes | SHA-256 |
|---|---:|---|
| thinknew-arquivo-historico-v1.0.0-rc1.zip | 8440467 | e003ff0c3ae85b25060ab77c6805815feb20a4efa6080fa44b1993ecd6279f73 |
| thinknew-arquivo-historico-consolidado-v2.zip (origem das quatro fontes locais) | 4705030 | 10025967350bfbef684d778b1a10ecabc44892ca352267c127b877a0868893e2 |
| thinknew-wayback-results.zip (origem das seis fontes externas) | 449473 | 4b15ff66ad49b2298321648bab93541b24d39c586c96635af3eac4c2b8c1aa7b |

Git blob SHA-1 esperado do RC1: `8c94b5be0e22e218196183799626a394e9fe6501`. Não representa um blob já carregado. A cópia RC1 é navegável offline, mas não inclui integralmente os ficheiros tipográficos; as referências e hashes permanecem documentados. A preservação independente das fontes exige guardar os originais detidos pelo proprietário de forma privada e autorizada. Encerramento formal permanece bloqueado até verificação do arquivo remoto, aceitação de limitações e finalização da versão estável; não houve merge.

## Adenda — transferência remota confirmada (2026-12-10)
O proprietário criou o repositório privado e carregou o ZIP. O conector confirmou visibilidade private e permissões de leitura/escrita. Recuperados os bytes do ZIP via GitHub (base64), descodificados e recalculado SHA-256: `e003ff0c3ae85b25060ab77c6805815feb20a4efa6080fa44b1993ecd6279f73`, 8 440 467 bytes, Git blob `8c94b5be0e22e218196183799626a394e9fe6501`: PASS, correspondência integral ao RC1. Não se trata de mera confirmação de metadados. O manifesto interno foi testado antes da transferência. A cópia remota não inclui os dez recursos tipográficos integralmente; não há segunda cópia independente confirmada. A preservação remota do RC1 está concluída; F01 limitado pela tipografia, F05/F06 pendentes. Aceitação das limitações, autorização expressa de merge e formalização de versão estável ainda necessárias. Não há ação de criação de release/tag no conector disponível. Nenhuma publicação, deploy ou alteração DNS.
