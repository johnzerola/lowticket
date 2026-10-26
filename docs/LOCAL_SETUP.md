# Preparar o computador pessoal

Esta sessão está na nuvem Linux. Não houve inspeção do Windows nem dos projetos audiovisuais. Não há necessidade de contratar VPS ou instalar todos os candidatos para o laboratório.

1. Preserve as pastas atuais e confira seus backups antes de qualquer integração. Não mova nem sobrescreva os projetos Hyperframe/CraftBridge.
2. Em PowerShell, na pasta do BrandOS, execute `powershell -File .\scripts\diagnose-windows.ps1`. O script só consulta hardware, disco, disponibilidade e versões de ferramentas. Foi escrito nesta sessão, mas **não executado/testado em Windows**. Não altere políticas globais de execução para fazê-lo funcionar; pode inspecionar e executar os comandos manualmente.
3. Opcionalmente passe `-ProjectPaths` com caminhos que você já conhece. Não há varredura do disco, leitura de credenciais ou sondagem de processos de terceiros. Revise caminhos pessoais antes de compartilhar o resultado.
4. O protótipo precisa somente de Python 3.12+ e Git para desenvolvimento. Se faltarem, usar instaladores oficiais com verificação normal; validar `py -3 --version` e `git --version`. Node será necessário para Paperclip/Astro futuros, conforme os pins das revisões escolhidas; não instalar versões aleatórias agora.
5. Copie/obtenha o código e rode `py -3 -m unittest discover -s tests -v`, depois `py -3 -m brandos.app`. O código ainda não foi enviado ao GitHub por esta sessão.
6. Só depois de observar recursos e interfaces, testar Paperclip isolado e definir no máximo 1–2 tarefas IA simultâneas com limite de custo. Não executar renderização pesada antes do diagnóstico GPU/VRAM e espaço.
7. Para CraftBridge, fornecer documentação local ou comandos públicos existentes de submit/status/result. Um arquivo final reproduzível é critério de integração, não um nome de ferramenta ou resposta MCP.

Ao desligar/suspender o PC, o serviço local para. Nenhuma rotina agendada ou renderizador está instalado por este projeto. O laboratório não armazena credenciais e não publica nada.
