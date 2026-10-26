# Motion do BrandOS

Cada movimento deve ajudar a entender uma ação, uma mudança ou o material. Motion não substitui direção de arte, bom texto ou demonstração real. Estes tempos são parâmetros iniciais de projeto, não resultados de estudos de conversão.

| Contexto | Uso proposto | Parâmetro inicial | Alternativa |
|---|---|---|---|
| Planner | Confirmação de registro e mudança de estado | 120–180 ms, opacity/transform discreto | Estado final imediato e mensagem textual |
| Página de oferta | Uma demonstração da atividade | 200–350 ms, uma vez | Conteúdo estático já legível |
| Vídeo | Sequência que explica uma tarefa | Definir no storyboard, sincronizar com leitura | Legendas e quadros compreensíveis |
| Produto 3D | Exploração espacial indispensável à compreensão | Render sob demanda, assets limitados | Imagem e descrição em HTML |

GSAP já está no exemplo HyperFrames. Anime.js e Motion Primitives são alternativas por contexto, não dependências a empilhar. Motion Primitives usa React; o storefront Astro não precisa receber React apenas para revelar textos. Three.js permanece opção para uma necessidade espacial concreta. PDF/EPUB não recebem animações web como requisito de leitura.

Respeitar `prefers-reduced-motion`; não esconder conteúdo essencial até executar JS. Nada de scroll hijacking. Estados de foco, mensagens de erro e feedback precisam funcionar com teclado e sem animação. Pausar loops fora da tela; limpar listeners, timers, timelines e recursos WebGL ao desmontar. Medir tamanho do bundle e custo de renderização antes/depois no contexto real.

Glass/liquid glass: usar somente quando a superfície translúcida tiver função clara e contraste estável. Oferecer fundo opaco de fallback. Não aplicar sobre instruções, campos de escrita, preço ou texto longo. Uiverse e kits visuais são repertório, com licença verificada por componente, não uma identidade pronta.

Aceite: capturas desktop/mobile e estado reduzido; verificar legibilidade, teclado, resize e console. Um efeito só entra na versão de produção se ajudar a tarefa e couber no orçamento de carregamento definido para a página.
