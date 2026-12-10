# Thinknew — recuperação histórica (P01, trabalho preliminar)

Domínio confirmado: www.thinknew.pt. Pesquisa e registo: 2026-12-10.

## Estado
GitHub: branch dedicada criada após resolução do erro 403. Main não alterada por esta investigação.
Capturas históricas recuperadas e verificadas: zero. Isto não significa que não existam capturas.
Acesso aos índices Wayback Machine e Arquivo.pt indisponível via pesquisa web; tentativas diretas no ambiente de execução falharam na resolução DNS.

## Fontes
- https://web.archive.org/web/*/http://www.thinknew.pt/
- https://arquivo.pt/
- https://index.commoncrawl.org/
- https://www.cityberia.com/ourservices/design — referência externa a ThinkNew Technology Consulting, consultoria tecnológica e desenvolvimento Web, consultada em 2026-12-10. Data original desconhecida; não é uma cópia do website Thinknew.

## Recuperação
Executar num computador com Internet:
```sh
python3 scripts/discover_history.py --out "$HOME/thinknew-recovery"
python3 scripts/discover_history.py --out "$HOME/thinknew-recovery" --download-wayback
```
O script consulta índices de páginas iniciais (www e domínio sem www), guarda metadados e, mediante opção explícita, tenta descarregar HTML original de capturas Wayback. Não executa conteúdo nem escreve no Git. Não recupera ainda todos os recursos, páginas internas ou capturas do Arquivo.pt. Paginação e completude devem ser verificadas. Resultados não validados não devem ser considerados capturas recuperadas.

## Critérios de aceitação
1. Identificar versões e datas de captura.
2. Recuperar e validar páginas originais, CSS, JS, imagens e documentos disponíveis; registar faltas.
3. Guardar fonte, URL original, data de captura, data de recolha e SHA-256 de cada ficheiro.
4. Preservar originais e reconstruções navegáveis separadamente; não executar código histórico não auditado.
5. Rever direitos de reutilização e dados sensíveis antes de publicar material num repositório público.
6. Só depois de aprovação integrar no Git as cópias verificadas, sem alterar a main diretamente.

Estrutura proposta: archive/<data>/original/, archive/<data>/reconstructed/, docs/history/ (inventário e evidências). Nenhuma pasta archive é criada enquanto não existirem conteúdos recuperados e aprovados.

O presente registo é preliminar; não constitui conclusão da fase P01, nem substitui a governação P00.
