# Contribuir com o BrandOS Intelligence Lab

Obrigado pelo interesse! Este é um projeto pessoal e aberto a contribuições: correções, testes, documentação e ideias são bem-vindos.

## Como começar

1. **Abra uma issue** antes de mudanças grandes, descrevendo o problema ou a proposta. Issues marcadas com `good first issue` são boas para quem está começando.
2. **Faça um fork** e crie uma branch curta (por exemplo `fix/nome-do-ajuste`). Prefira uma mudança por pull request.
3. **Prepare o ambiente:**

   Requer Python 3.12+ (sem pacotes externos). Node só é usado para uma verificação de sintaxe.
   ```sh
   git clone https://github.com/SEU-USUARIO/lowticket.git
   cd lowticket
   python -m brandos.app      # interface local em http://127.0.0.1:8000 (não exponha à Internet)
   ```

4. **Teste antes de enviar:**

   ```sh
   python -m unittest discover -s tests -v
   node --check brandos/static/app.js
   ```
   Atenção: em um clone novo, 3 dos 36 testes falham hoje porque dependem de `playwright` e de arquivos locais em `.data/stack/` (veja as issues abertas). Informe no PR quais falhas já existiam.

5. **Abra o pull request** com um resumo do que mudou, como testar e os limites do que você validou.

## Onde ajuda mais

- **Testes** adicionais para a API e para a importação de pesquisa.
- **Pesquisa de mercado:** completar preços, anúncios, tendências e reclamações descritos no README (cada dado com fonte e data).
- **Documentação** e revisão dos documentos em `docs/`.

## Contribuições assistidas por IA

Pull requests feitos com ChatGPT, Claude, GitHub Copilot, Cursor ou outra ferramenta de IA **são bem-vindos**, com uma condição: quem envia revisa o diff, executa os testes e responde pelo resultado. Antes de pedir uma alteração a um assistente, mostre a ele o [AGENTS.md](AGENTS.md), que traz os comandos do projeto e as regras de segurança.

Não envie código que você não entende nem trechos com licença incompatível com a deste repositório.

## Segurança

- **Nunca** inclua chaves, tokens, senhas, arquivos `.env` ou dados pessoais em commits, issues ou capturas de tela.
- Para relatar uma vulnerabilidade, siga o [SECURITY.md](SECURITY.md) em vez de abrir uma issue pública.

## Licença

Ao contribuir, você concorda que sua contribuição seja distribuída sob a licença do repositório (consulte o arquivo [LICENSE](LICENSE)).
