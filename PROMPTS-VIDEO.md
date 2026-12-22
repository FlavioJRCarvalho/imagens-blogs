# Modelos de prompt para vídeos (adaptados em 22/12/2026)

Base: modelos de "vídeo em HTML + GSAP" (HyperFrames), adaptados à realidade do Flavio:
Shorts verticais 9:16, 1080x1920, 30 fps, 15 a 25 s, pt-BR, voz Roberta (vidIQ), legenda palavra por palavra, sem marcas/personagens com direitos, só dados verificados em fonte oficial.

## Regras fixas (valem para todos os modelos)
- Área segura 9:16: texto entre y 288–1248 e x 120–888 (120–780 abaixo de y 840). Legenda na faixa 1000–1236.
- Nunca letra em cima de letra. Cada texto na sua zona.
- Paleta DSM: fundo quase-preto #0A0A0F, azul #2F6BFF (marca), amarelo #FFD400 (alerta/destaque), branco. Vermelho #FF3B30 só para "golpe/perigo".
- Fonte: Inter Black/ExtraBold, caixa alta no título; UMA palavra por frase em itálico serifado colorido (Playfair Display Italic) para destacar.
- Primeiro quadro nunca vazio (vira miniatura). Gancho em até 2 s.
- Números só se vierem de fonte oficial citada na descrição. Count-up nos números.
- Sem logos, marcas, rostos de pessoas reais, personagens com direitos.
- Final: botão "Seguir" sendo clicado + @dinheirosemmascara26, 2 s.
- Conferir folha de contato (1 quadro a cada 0,5 s) antes de renderizar.

## Modelo A — Alerta de golpe (DSM)  [de "Produto em destaque" + "Showreel"]
Crie em HTML (1080x1920, GSAP, 18s) um Short de alerta: fundo quase-preto alternando com amarelo de alerta, tipografia extra bold em caixa alta, transições rápidas com motion blur e rastro.
Tema: [GOLPE] | Fonte oficial: [ÓRGÃO/URL] | Narração: voz Roberta (arquivo [ÁUDIO]).
Cenas: gancho com a mensagem falsa aparecendo em um celular genérico (0–3 s) → "É GOLPE" com a palavra em itálico vermelho → 3 sinais de alerta em cards que entram ao redor do celular (cada um com ícone) → o que fazer, em 3 passos numerados → frase final de impacto → botão "Seguir" clicado.

## Modelo B — Explica com números (DSM)  [de "Showreel de motion"]
Crie em HTML (1080x1920, GSAP, 20s) um Short explicativo: fundo alternando preto e grafite, fonte condensada pesada, azul e amarelo de destaque, anotações manuscritas com setinhas.
Tema: [ASSUNTO] | Dados: [NÚMERO 1 + fonte], [NÚMERO 2 + fonte].
Cenas: pergunta-gancho em letras grandes → palavras animadas pelo próprio sentido ([PALAVRA 1], [PALAVRA 2]) → número 1 com count-up e barra que cresce → comparação com gráfico (antes x depois) → relógio/barra de prazo ("faltam X dias") → conclusão em uma frase → "Seguir".

## Modelo C — Abertura e encerramento fixos do canal  [de "Motion de apresentação"]
Crie em HTML (1080x1920, GSAP) dois blocos que se repetem em todos os vídeos.
Abertura (1,5 s): fundo preto, linha azul vira pílula e forma o "O" de "SEM MÁSCARA"; a máscara cai.
Encerramento (2 s): logo do canal + "@dinheirosemmascara26" + botão "Seguir" sendo clicado, com wipe circular (íris).
Usar sempre os mesmos arquivos para manter a identidade.

## Modelo D — Peça em destaque (FK3D Prints)  [de "Produto em destaque"]
Crie em HTML (1080x1920, GSAP, 15s) um comercial de peça impressa em 3D: duas cores ([COR DA PEÇA] e quase-preto), tipografia extra bold, a FOTO REAL da peça ([FOTO]) como protagonista com leve giro/parallax (sem inventar modelo 3D), transições com motion blur.
Marca: FK3D Prints | Logo: [LOGO] | Tagline: [TAGLINE].
Cenas: pontinho de luz explode na tela → [FRASE 1] → close nos detalhes (camadas, acabamento) usando fotos reais → [BENEFÍCIO 1] e [BENEFÍCIO 2] em cards ao redor → [FRASE 3] → [PALAVRA 1] [PALAVRA 2] [PALAVRA 3] → logo + site + "peça a sua".
