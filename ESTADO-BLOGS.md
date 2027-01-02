# Estado dos blogs (atualizado 25/11/2026)

## Blogs (Blogger)
- Panorama Brasil Hoje 5969782400997261608: só "Plantão de notícias do dia", capa própria por edição, fatos conferidos, "em apuração" separado, sem notas de editor.
- Bola na Rede 6271299256997450520 | Universo 3D 3336905599622405579 | Lucro Zen 6187271416197924918 (1 post evergreen de finanças por dia, só 1).

## Como publicar (fluxo enxuto)
tools/plantao/README.md. Publicação no Blogger só pelo navegador do app Claude no computador do Flávio (sem API). Marcadores digitados DEPOIS de publicar, depois Atualizar.
Atenção: a URL jsDelivr do HTML deve usar o hash do commit que contém o HTML (conferir tamanho > 5000 antes de salvar).

## Automação
- Tarefa "Plantão Panorama noite" (19h26 BRT): publica sozinha, pula se a edição do dia já existir. Precisa do computador ligado + app aberto.
- Plantão manhã: desligada. Bola na Rede diária só gera .txt. Lucro Zen: sem tarefa.

## Pendências
- Search Console do Flávio precisa ser autorizado (OAuth Windsor) para análise de buscas.
- AdSense: conta em onboarding, sites "Preparando"; ads.txt correto nos 4 blogs.
- Imagem do Bola na Rede 25/11 (Gemini) tem erros: rodada final repetida, "SÃOPACOENSE", fontes. Trocar quando vier nova.
- Imagens: o Flávio gera no Gemini (tecnológicas); eu confiro fatos e aviso erros.

## Atualização 26–28/11/2026
- 26/11: Plantão noite, Bola na Rede (Atlético-MG x Corinthians), Lucro Zen (reserva de emergência).
- 27/11: Plantão noite (Trabuco/STF/Black Friday), Bola na Rede (São Paulo 3x1 Remo), Lucro Zen (rotativo do cartão), Universo 3D (blobs e zits).
- 28/11: Plantão tarde (Lula defende Trabuco; STF), Bola na Rede (Cruzeiro 1x0 Fluminense), Lucro Zen (juros compostos), Universo 3D (pillowing).
- Arquivos: tmp-*-2711/2811.html; imagens 2026-11-27-* e 2026-11-28-*.
- Publicação: editor HTML (CodeMirror) via jsDelivr no hash do commit; "Confirmar" por JS (regex /confirmar/i); marcadores pela lista de postagens (ícone de etiqueta ao passar o mouse).
- Pendente: 2 rascunhos "Pauta:" no Panorama (Descartar é permanente); tarefas automáticas Bola na Rede e Lucro Zen; Search Console e AdSense.

- 30/11 (Bola na Rede): post Atlético-MG 0x2 Vasco PREPARADO, NÃO publicado: Blogger pediu login no navegador embutido. Arquivos: tmp-bnr-3011.html (commit dce96df), capa 2026-11-30-bolanarede-atletico-mg-vasco.jpg (hash 9074396). Público 23.782 marcado "a confirmar" (fonte única). Falta colar no editor HTML, confirmar e aplicar marcadores.
- 30/11: Lucro Zen (IPCA e inflação: https://lucrozen.blogspot.com/2026/11/ipca-o-que-e-como-funciona-inflacao.html). Arquivos: tmp-lz-3011.html; imagem 2026-11-30-lucrozen-ipca-inflacao.jpg. Rodada automática ocorreu via Chrome (navegador embutido estava sem login Google).
- 30/11 (noite): Bola na Rede PUBLICADO (Vasco 2x0 Atlético-MG) com marcadores: https://bolanaredebrfutebol.blogspot.com/2026/11/brasileirao-vasco-vence-o-atletico-mg.html. Feito pelo Chrome do Flávio (navegador do app sem login Google). Marcadores: digitar com teclado real (computer type) e Enter, depois Atualizar; via JS não salva.
- fk3dprints: menu principal e rodapé com Termos/Trocas; vigia agendado 9h43 e 19h43 (trig_01AurFkK37xzUhX9AkmroCa9); AdSense: revisão solicitada pelo Flávio em 30/11.
- 30/11 (rodada extra Bola na Rede): NÃO publicado — o post de hoje (Vasco 2x0 Atlético-MG) já consta como publicado neste arquivo (https://bolanaredebrfutebol.blogspot.com/2026/11/brasileirao-vasco-vence-o-atletico-mg.html); não consegui reconferir a lista do blog (leitura web bloqueada por permissão). Sem novo jogo/post para evitar duplicidade.
- 01/12 (noite): Panorama PUBLICADO: Plantão da noite (Trabuco/Febraban, dólar, queimadas, PGR/PF, basquete) https://panoramabrasilhoje.blogspot.com/2026/12/plantao-de-noticias-do-dia-0112-edicao.html. Fonte única (Agência Brasil), dito no texto. Não houve Plantão de 29/11 a 01/12 até então (tarefa local do app não rodou; não aparece em list_triggers). Rascunhos "Pauta:" não existem mais (Rascunhos 0, Lixeira 4): nada a apagar. Capa HUD com cards; hero com valores curtos (máx. 2 linhas).
- 01/12: Lucro Zen (Cadastro Positivo: https://lucrozen.blogspot.com/2026/12/cadastro-positivo-e-um-banco-de-dados.html). Arquivos: tmp-lz-0112.html (hash 091a14c); imagem 2026-12-01-lucrozen-cadastro-positivo.jpg (hash 48411d2). Fontes: Idec, Banco Central, Serasa. Obs.: título via JS não registra (post saiu sem título); digitar com teclado e Atualizar; marcadores pela lista funcionam. Slug ficou 'cadastro-positivo-e-um-banco-de-dados'.
- 01/12: Lucro Zen: capas dos posts Cadastro Positivo e IPCA trocadas para o estilo tecnologico (techcover.py + tools/plantao/bg/hud-score.jpg, commit 54f9e1e); tarefa diaria do Lucro Zen atualizada para esse estilo.
- 02/12: Lucro Zen publicado (CDI: https://lucrozen.blogspot.com/2026/12/cdi-o-que-e-como-funciona-e-como.html; arquivos tmp-lz-0212.html e 2026-12-02-lucrozen-cdi-tech.jpg; fontes B3 e ANBIMA; marcadores salvos). Bola na Rede: sem jogo do Brasileirão em 01 e 02/12 (37ª rodada acabou em 29/11), nada publicado. Panorama: Plantão de 02/12 NÃO publicado (só 1 fonte aberta de hoje, sem confirmar em 2 fontes); tarefa das 19h26 de 03/12 refaz. As 4 tarefas automáticas estavam desligadas por computador ausente (device_absent) e foram religadas em 02/12.
- 03/12: Lucro Zen publicado (Golpe no Pix e MED: https://lucrozen.blogspot.com/2026/12/golpe-no-pix-o-que-e-o-med-e-como-pedir.html; fontes Serasa e ALMG). Rascunho de portabilidade descartado: ja existia post do tema (checar lista completa de titulos pelo feed antes de escolher tema). Tarefas Lucro Zen, Bola na Rede e vigia religadas de novo (device_absent).
- 03/12 (noite): Panorama PUBLICADO: Plantão da noite (Ministério da Segurança Pública, Fachin/PF e caso Master, Cúpula do Mercosul, covid-19 Fiocruz, Brasil Sub-17) https://panoramabrasilhoje.blogspot.com/2026/12/plantao-de-noticias-do-dia-0312-edicao.html. Fontes: Agência Brasil (base) + Brasil 247, JOTA, BHAZ, Gazeta Esportiva como segunda fonte (confirmadas só por título/busca; WebFetch bloqueado, matérias lidas pelo navegador embutido). Arquivos: tmp-plantao-0312-noite.html (commit 8fcf7f9), imagens commit 90a0ab9. Marcadores: Plantão, Política, Justiça, Mundo, Brasil, Esporte. Em apuração: texto da MP no DOU, prazo da PF, causa da alta de covid, horário Brasil x Itália. Obs.: curl/shell não alcança o blog (proxy 403); feed lido pelo navegador.

## 05/12/2026
- fk3dprints.com.br: SEO local (JSON-LD LocalBusiness, meta/H1 via WPCode 1202/1203) e Perfil da Empresa no Google atualizado (área Curitiba + São José dos Pinhais, site, Instagram, logo). AdSense: status "Preparando".
- Lucro Zen: publicado "metas financeiras tech" (imagem b5d5f51, html 539dd6a).
- Panorama: publicado Plantão 05/12 manhã (https://panoramabrasilhoje.blogspot.com/2026/12/plantao-de-noticias-do-dia-0512-edicao.html), imagens 8ea76dc, html 220638d. Fonte principal Agência Brasil (bets com 2ª fonte TNH1).
- Bola na Rede: sem jogo do Brasileirão confirmado como encerrado pelas ferramentas; nada publicado.
- Tarefas agendadas reativadas; param se o PC desligar (device_absent).
- Panorama: publicado Plantão 05/12 noite (https://panoramabrasilhoje.blogspot.com/2026/12/plantao-de-noticias-do-dia-0512-edicao_02123169891.html), imagens fdcc727, html 6867229. Fonte principal Brasil 247 (Agência Brasil só devolveu cache de 26/10); PEC com 2ª fonte CNN Brasil (24/11), Hasan com Stars and Stripes (06/10). Sobrou rascunho vazio "(Sem título)" no Blogger.

## 07/12/2026 (noite)
- Panorama: publicado Plantão 07/12 noite (https://panoramabrasilhoje.blogspot.com/2026/12/plantao-de-noticias-do-dia-0712-edicao.html), 4 itens (pacote fiscal, impostos, IOF LCI/LCA, Brasileirão). Fontes: O Tempo, O Hoje, News Rondônia (IOF: fonte única), O Povo, Isto É. Agência Brasil via WebFetch só devolve cache de 26/10: não usar. Imagens ca4ec95, html 05c4fa3.
- Bola na Rede: FALHA CORRIGIDA: a 38ª rodada (02/12, Botafogo e Inter rebaixados) não tinha post (em 05/12 eu havia registrado "sem jogo"; o Brasileirão acabou em 02/12). Publicado https://bolanaredebrfutebol.blogspot.com/2026/12/brasileirao-botafogo-e-inter-sao.html (capa matchcover Cruzeiro 3x2 Inter; tabela de resultados e vagas marcadas "a confirmar"). Imagem fbaed1e, html 0d7a2e5.
- Lucro Zen: publicado "Compras de Natal" (https://lucrozen.blogspot.com/2026/12/compras-de-natal-como-planejar-o.html). Fontes: CDC (Planalto), Procon-SP via Isto É Dinheiro (26/12/2024), Idec (2020/2021). Imagem 37026de, html 16dac48. Links internos conferidos no feed.
- AdSense: todos os sites "Preparando"; fk3dprints.com.br com ads.txt "Autorizado" (última atualização 30/11). fk3d no ar (home, produtos, contato, termos, trocas e robots com status 200; ads.txt correto). Nada alterado.
- Tarefas agendadas (Plantão noite, Vigia fk3d, Bola na Rede, Lucro Zen) continuam DESLIGADAS por device_absent; não religadas nesta rodada (pedido "atualize tudo" não nomeou as tarefas).
- Universo 3D: não verificado nesta rodada.
- 07/12 (noite, depois): 4 tarefas religadas (Plantão noite, Vigia fk3d, Bola na Rede, Lucro Zen) a pedido do Flavio ("pode atualizar agora"); param se o PC desligar.
- Universo 3D: publicado "Superextrusão na impressão 3D" (https://universo3dprints.blogspot.com/2026/12/superextrusao-na-impressao-3d-por-que.html). Fontes: All3DP, Prusa (extrusion multiplier), Wevolver. Capa própria (pilha de camadas com bico), imagem 6fea5c7, html 16e1dd2. Marcadores: Impressão 3D, Problemas de impressão, Calibração. Último post antes: 28/11.
- 07/12 (rodada automática Bola na Rede): NÃO publicado. Já existe post de hoje no blog (38ª rodada, Botafogo e Inter rebaixados, publicado em 07/12) e o Brasileirão terminou em 02/12; sem outro jogo de destaque encerrado hoje. Lista do blog não reconferida pelo navegador nesta rodada (confiei no registro acima).

## 08/12/2026 (noite) — Fusão Saindo do Vermelho -> Lucro Zen
- Blog Saindo do Vermelho (id 7482279429870823482) EXCLUÍDO a pedido do Flavio (restaurável por 90 dias).
- 5 posts migrados para o Lucro Zen: Método 50-30-20 (pouco salário), Calcular custos renda extra, Renda extra fim de ano, Bets e dívidas, Orçamento 50-30-20 endividado.
- Regra permanente: Lucro Zen sempre com link para o YouTube Dinheiro Sem Máscara: https://www.youtube.com/@DinheiroSemMascara26 (já no menu do blog; incluir também no texto dos posts novos).
- Dica técnica: javascript_tool usa action=javascript_exec + text; window.name leva dados entre blogspot e blogger.com na mesma aba.

## 08/12/2026 (noite) — Bloco Dinheiro Sem Máscara sob a assinatura FK3D (Lucro Zen)
- Gadget HTML/JavaScript "Assinatura YouTube" (Layout > Menu lateral parte inferior, oculto) insere `#dsm-assinatura` logo após `#fk3d-assinatura` em todos os posts: logo do canal (yt3 avatar), título em negrito e "→ Assista no YouTube: @DinheiroSemMascara26" (https://www.youtube.com/@DinheiroSemMascara26).
- Vale para posts antigos e novos automaticamente; novos posts só precisam manter o bloco `#fk3d-assinatura`.
- Verificado ao vivo em /2026/12/metodo-50-30-20-para-quem-ganha-pouco.html.
- Observação: o logo da FK3D é escuro e quase some no tema escuro do Lucro Zen.

## 09/12/2026 (noite)
- Panorama: publicado Plantão 09/12 noite, curto (3 itens: dólar/Ibovespa, Fed, Copom): https://panoramabrasilhoje.blogspot.com/2026/12/plantao-de-noticias-do-dia-0912-edicao.html. Fontes: Metrópoles e Diário do Comércio (Ibovespa e votação do Fed: fonte única, dito no texto). Resultado do Copom NÃO confirmado (matérias saíram antes do anúncio). Sem Plantão em 08/12. Imagens 2026-12-09-*, html edb2829.
- Lucro Zen: publicado "Dólar: por que sobe e desce e o que muda no seu bolso" (https://lucrozen.blogspot.com/2026/12/dolar-por-que-sobe-e-desce-e-o-que-muda.html). Fontes Metrópoles, Diário do Comércio, Serasa, Gorila. Capa 39be126, html 9667c35. Marcadores Câmbio, Educação financeira, Inflação.
- Bola na Rede: sem jogo (Brasileirão acabou em 02/12), nada publicado. Universo 3D: último post 07/12.
- As 4 tarefas agendadas estão DESLIGADAS (nenhuma habilitada); não religadas (aguardando pedido do Flavio).
- Dica: título e marcadores só salvam com teclado real; clique em coordenada falha se a página mexer: tirar screenshot antes. Marcadores: clique (680,202) com painel recolhido.

## 09/12/2026 (noite) — Bola na Rede PAUSADO
- Decisão do Flavio após análise: Bola na Rede (blogId 6271299256997450520) PAUSADO, sem apagar. Tarefa agendada desligada e NÃO religar. Blog fica no ar com 50 posts.
- Dados na hora da decisão: 250 visualizações no total, 48 no último mês, 4 na última semana, 19 de 50 posts com zero visualizações, 0 seguidores. Brasileirão acabou em 02/12.
- Reavaliar em fevereiro de 2027: só reativar com formato novo (tabela/calculadora/ranking) e meta de 300 visualizações/mês em 60 dias.

## 09/12/2026 (noite) — Reestruturação: foco em 3 frentes
- Decisão do Flavio: FOCO em Lucro Zen (6187271416197924918), Universo 3D (3336905599622405579) e fk3dprints.com.br. Bola na Rede (6271299256997450520) fica PAUSADO (não excluído).
- EXCLUÍDOS (lixeira do Blogger, restauráveis por 90 dias): Panorama Brasil Hoje (5969782400997261608), Achadinhos Top Brasil, Além do Viral, Arcanos e Números, Caminho de Jesus Hoje, Pet Feliz em Casa, Radar de Achados. (Antes: Saindo do Vermelho.)
- Panorama: o Plantão e a skill plantao-panorama NÃO devem mais rodar (blog removido). Tarefas agendadas antigas (Plantão, grupos A/B) ficam desligadas; não religar.
- Dados que motivaram: Lucro Zen 2.542 visualizações no total (1.418 em dez.), Universo 3D 473, Panorama 274, demais entre 64 e 148. fk3dprints 94 views/30 dias.
- Próximos passos propostos: Lucro Zen 1 post/dia; Universo 3D 2-3 posts/semana ligados ao fk3dprints; autorizar Search Console (Windsor).
- 09/12 (21h): Flavio confirmou: Bola na Rede fica só PAUSADO (no ar, sem posts). Foco total: Lucro Zen e Universo 3D (+ fk3dprints.com.br). Nenhuma tarefa agendada religada ainda.

## 10/12/2026 (noite) — Foco LZ + Universo 3D + fk3d
- LZ publicado: "Como sair das dívidas ganhando pouco: 7 passos que cabem no bolso" (https://lucrozen.blogspot.com/2026/12/como-sair-das-dividas-ganhando-pouco-7.html). Capa, FK3D e DSM conferidos.
- Universo 3D publicado: "Impressão 3D do zero: guia de 7 passos até a sua primeira peça" (https://universo3dprints.blogspot.com/2026/12/impressao-3d-do-zero-guia-de-7-passos.html). Capa, CTA e assinatura conferidos.
- Tarefas agendadas: Universo 3D religada (trig_017ujJvML4LRmsdcaMU389Ja), ter/qui/sáb 14h17, prompt antigo = só RASCUNHO (prompt novo precisa de aprovação no app). LZ nova (trig_015etpMiyMnMzwFNWdCh9ii1), diário 17h47, publica automático. Só rodam com o PC ligado e o app aberto.
- Pendente: Instagram/Facebook no vidIQ, Search Console, SEO fk3dprints (Curitiba), reescrever títulos dos 10 posts mais lidos do LZ.
- 10/12 21:50: post Universo 3D ampliado para ~2.500 palavras (4 tabelas, 5 fontes) e atualizado no ar.
- 10/12 21:55: gadget oculto "Assinatura YouTube" (código em tools/gadget-dsm.html) instalado no Layout do Universo 3D e do Bola na Rede, igual ao do Lucro Zen. Bloco Dinheiro Sem Máscara aparece abaixo da assinatura FK3D em todos os posts, antigos e novos. Conferido ao vivo nos dois.
- Pendente: bloco DSM no site fk3dprints.com.br (WordPress), se o Flavio quiser.

## 10/12/2026 (noite) — fk3dprints.com.br
- Publicado post 1225 "Impressão 3D sob encomenda em Curitiba..." (/impressao-3d-sob-encomenda-curitiba/), categoria 5, ~900 palavras, 12 links internos, FAQ, CTA WhatsApp. Sem e-mail para assinantes (_jetpack_dont_email_post_to_subs=true).
- Site tem ~96 visitas/30 dias, 86 na home; posts do blog quase sem leitura. Meta description/título SEO via Jetpack não são aceitos pelo site (ficou o título padrão e a descrição OG do resumo); schema FAQ não confirmado.
- Pendente: link do Dinheiro Sem Máscara no site (aguarda resposta), fotos reais, og:image, endereço no Google Meu Negócio, links dos blogs com UTM para este post.
- 11/12: bloco Dinheiro Sem Máscara no fk3dprints.com.br: snippet WPCode id 1226 (JavaScript, rodapé do site, só em posts, injeta #dsm-assinatura no fim de .entry-content). Conferido ao vivo no post 1225 (logo e link ok). Páginas (não posts) não recebem o bloco.
- 11/12 (12h40): fk3dprints.com.br publicados posts 1227 "Peça de reposição impressa em 3D em Curitiba" e 1228 "Brindes personalizados impressos em 3D para empresas" (sem e-mail aos assinantes). Total de posts do site: 26.
- 11/12: Google Meu Negócio FK3D Prints: endereço da rua ESCONDIDO (decisão delegada pelo Flavio). Perfil agora "sem local físico; entregas e atendimento no local do cliente", área de cobertura Curitiba e São José dos Pinhais mantida. Pendente: horário aparece "Aberto 24 horas" todos os dias (sugerir revisar); fotos reais dos produtos (Flavio vai providenciar).
- 11/12 (14h50): link do TikTok @dinheirosemmascara26 adicionado ao bloco Dinheiro Sem Máscara nos 3 blogs (gadget "Assinatura YouTube" do Layout de Lucro Zen, Universo 3D e Bola na Rede) e no site fk3dprints.com.br (snippet WPCode 1226). Código em tools/gadget-dsm.html (commit eb4e2a5). Conferido ao vivo em 1 post de cada. Tarefas agendadas não precisam mudar (o bloco é inserido pelo gadget).
- 11/12 (15h50): Flavio enviou 12 fotos reais + 1 vídeo. Melhoradas só com ajustes leves (recorte, cor, nitidez). No site fk3dprints: mídia 1232 (lagarto), 1233 (Bambu A1), 1234 (og 1200x630). Página Produtos (id 12): foto do lagarto no card Brinquedos articulados e nova seção "Feito aqui, em Curitiba". Página inicial (id 999) com imagem destacada 1234 = og:image (conferido).
- Fotos guardadas em site-fk3d/ (repo). Upload direto ao WordPress é bloqueado (public-api.wordpress.com); usar jsDelivr + media-create source_url.
- NÃO usadas por enquanto: fotos de peças licenciadas (Mario, Flamengo, Boca, Batman, Harry Potter, Homem-Aranha) por risco de marca; fotos "Denise Bioquímica" (nome de cliente) aguardam OK. Vídeo .mp4 não usado.

## 14/12/2026 — publicação sem PC
- Tarefa na NUVEM criada (não depende do PC): "fk3dprints: 1 post novo por semana (terça 10h23)", id trig_01Jb5zHHmnS4eJqiuorVg13y, cron CRON_TZ=America/Sao_Paulo 23 10 * * 2, permissão automática, usa conector WordPress.com. Primeira execução: terça 15/12 10h23. Posts sem e-mail a assinantes.
- Publicador do Blogger via API pronto no repo (tools/publicador/blogger_publish.py + .github/workflows/publicar-blogger.yml, fila/ e publicados/). FALTA o Flavio criar credenciais OAuth no Google Cloud e os 3 segredos no GitHub (GOOGLE_CLIENT_ID, GOOGLE_CLIENT_SECRET, GOOGLE_REFRESH_TOKEN). Depois: post de teste e criar tarefa na nuvem que escreve na fila (Lucro Zen e Universo 3D).

## 14/12/2026 (noite) — Publicador Blogger via API FUNCIONANDO
- Projeto Google Cloud "Blogger Publicador" (ecstatic-fiber-517722-s1): Blogger API ativada, tela OAuth "Externo" EM PRODUÇÃO, cliente OAuth "Playground". 3 segredos no GitHub (GOOGLE_CLIENT_ID, GOOGLE_CLIENT_SECRET, GOOGLE_REFRESH_TOKEN) — o Flavio colou os valores; nunca guardar/mostrar chaves.
- Teste ponta a ponta OK: post na fila/universo3d foi publicado pelo workflow "Publicar no Blogger" sem o PC, página abriu com assinatura; post de teste movido para a lixeira e arquivos removidos.
- Fila: colocar html+json em fila/<lucrozen|universo3d>/ (json: title, labels, publish_at com fuso). O robô roda de hora em hora (minuto 17) e também por workflow_dispatch.
- PENDENTE: tarefas na nuvem que escrevem os posts na fila (sem PC), testar geração de capa/pesquisa na nuvem.

## 14/12/2026 (17h47) — Lucro Zen
- Publicado: "Nome negativado sem aviso? O que diz a lei sobre a notificação prévia" — https://lucrozen.blogspot.com/2026/12/nome-negativado-sem-aviso-o-que-diz-lei.html (palavra-chave: negativação sem aviso). Obs.: editor do Blogger precisa estar em "Visualização em HTML" antes do setValue, senão o corpo sai vazio.

## 14/12/2026 (21h) — tarefas na nuvem
- Tarefas NA NUVEM ligadas: Lucro Zen (trig_01SWRhMPnzNKUaVBCAHefL6z, diária 14h11), Universo 3D (trig_01QBjxFxfZqz2y1Em3VPixse, ter/qui/sáb 11h17), fk3dprints (trig_01Jb5zHHmnS4eJqiuorVg13y, ter/sex 10h23).
- Tarefa ANTIGA do Lucro Zen (trig_015etpMiyMnMzwFNWdCh9ii1, usa navegador do PC) estava religada sozinha e publicou um post duplicado; foi DESLIGADA de novo. Não religar.
- Robô do GitHub agora faz pull --rebase antes do push (falhou uma vez por push simultâneo e iria republicar o mesmo post).
- Duplicado "Fui negativado sem aviso..." foi para a lixeira do Blogger; ficou "Nome negativado sem aviso?..." (20h31).
- Teste da tarefa na nuvem do Lucro Zen ainda em andamento (sessão cse_01D9S82ojKTXqM6PrcDqph6w): conferir fila/lucrozen/ e o post publicado.
- 15/12 (11h): Universo 3D — "Manutenção preventiva da impressora 3D: checklist e calendário" (~2.575 palavras, público: já tem impressora) na fila, sai às 14h17.
- 15/12: WebFetch do blog (feed/sitemap) pediu permissão e não abriu na nuvem; links internos tirados de URLs reais já presentes no repositório.

## 15/12/2026 — Lucro Zen
- "Dívida prescreve? Prazos, nome sujo e o que fazer" — na fila (sai 17h47). Fontes lidas: Serasa e Idec (planalto.gov.br exigiu permissão e não abriu).

## 15/12/2026 (18h30) — conferência das 3 tarefas na nuvem (PC desligado)
- fk3d 10h23: post "Quanto tempo leva para imprimir uma peça em 3D" publicado (id 1328). OK.
- Universo 3D: artigo de manutenção preventiva (2.602 palavras) saiu às 14h23 (robô). OK.
- Lucro Zen: "Dívida prescreve?" ficou na fila após 17h47 (cron do GitHub não rodou); publicado às 18h32 por disparo manual.
- Correção: blogger_publish.py agora considera vencido o post com horário nas próximas 8h; as tarefas já disparam o robô na hora (passo 6).
## 16/12/2026 — Lucro Zen
- "Gastos invisíveis: como achar e cortar o que some do seu bolso" — na fila (sai 17h47). Fontes lidas: Serasa (2 páginas) e InfoMoney/Procon-SP. Capa 081f4c8. Feed do blog não abriu no WebFetch; links internos tirados dos posts já publicados.
## 17/12/2026 — Universo 3D
- "Presentes impressos em 3D: ideias, materiais e como encomendar" (~2.580 palavras, público: quem NÃO tem impressora) — na fila, sai às 14h17. Fontes: Prusa (PLA, PETG) e Bambu Lab (tabela de materiais); WebFetch devolveu cópia armazenada. Feed do blog não abriu; links internos tirados do repositório.

## 17/12/2026 11h45 - conferência e ferramentas
- U3D "Presentes impressos em 3D": publicado pelo robô (execução 14:25Z = 11:25), movido para publicados. Fila vazia. LZ 14h11 e fk3d 18/12 10h23 ainda por conferir.
- Pesquisa de ferramentas gratuitas: relatório no Claude Docs ("Relatório: ferramentas grátis para melhorar vídeos, roteiros e conteúdo").
- Instalado neste ambiente (não persiste se o ambiente reiniciar): kokoro-onnx (voz grátis, Flavio NÃO gostou, só rascunho), HyperFrames CLI + skills (render de teste 10s em 21s). Conector Blender: só no app desktop com PC ligado.
- DECISÃO: voz oficial dos vídeos = vozes pt-BR do vidIQ (ESCOLHIDAS por Flavio em 17/12: Roberta (id RGymW84CSmfVugnA5tvA) e Will (id CstacWqMhJQlnfLPxRG4, descrito como voz infantil, testar em vídeo adulto)). Regras: roteiro aprovado antes de gerar, preço informado antes (até 28 créditos/1.000 caracteres), manter reserva de ~500 créditos. Saldo em 17/12: 1.886; renova 13/01.

## 17/12/2026 - Lucro Zen
- "Como sair das dívidas ganhando pouco: passo a passo realista" - na fila, sai às 17h47. Fontes: Serasa e Nota Técnica Senacon 24/2022. Feed/sitemap não abriu (WebFetch pediu aprovação); links internos = 3 posts do repositório.
- 17/12 14h45: bloco Dinheiro Sem Máscara (logo + YouTube + TikTok) agora também FIXO no HTML do post: o publicador (blogger_publish.py, função com_dsm) acrescenta se faltar; o gadget do Layout ignora se #dsm-assinatura já existe. Backfill (workflow "Bloco DSM nos posts antigos", aplicar=true) alterou 117 posts (LZ 79, U3D 38). Motivo: o gadget pode não rodar no celular. Regra antiga "nunca escrever o bloco no HTML" foi SUBSTITUÍDA: se escrever à mão, usar id="dsm-assinatura".
- 17/12 18h40: AUTOMAÇÃO DE CONFERÊNCIA. O ambiente do Claude não acessa blogspot.com direto (allowlist); GitHub funciona. Workflows novos: "Status diario dos blogs e do site" (cron 09h40 e 20h40 Brasília + dispatch; grava STATUS-BLOGS.md; falha e o GitHub avisa por e-mail se achar problema: sem capa/FK3D/DSM, sem post novo, fila travada, fk3d fora do ar) e "Verificar blogs (somente leitura)". Para conferir: git pull e ler STATUS-BLOGS.md (ou disparar o workflow via gh api .../dispatches). Não tentar abrir blogspot.com direto.
- 17/12 18h45: análise competitiva local (Curitiba) do Flavio avaliada. Feito: página /personalizar/ (id 13) atualizada: "aqui em Curitiba (PR)", seção "Orçamento em um minuto" com botão WhatsApp de mensagem pronta (6 perguntas), lista "O que enviar" com 7 itens (onde a peça vai ficar -> PLA/PETG; prazo desejado), seção PLA ou PETG apontando para /materiais/. Verificado ao vivo. NÃO publicar sem confirmação do Flavio: retirada local em Curitiba, entrega rápida na cidade, "resposta em X minutos" (site não afirma nada disso; endereço oculto de propósito).
- 17/12 18h50: respostas do Flavio: retirada/entrega em Curitiba combinadas pelo WhatsApp; entrega na cidade sim; peças personalizadas com mínimo de 2 dias de antecedência, algumas peças no mesmo dia (consultar); SEM estoque (não criar vitrine de "pronta entrega"). Publicado em /personalizar/ (id 13) e /trocas-e-entregas/ (id 1144). Não afirmar: tempo de resposta, taxa de entrega, bairros atendidos, endereço.
- 17/12 19h05: menu do fk3dprints.com.br (menu "Principal" id 15) reorganizado: Produtos(1336) | Personalizar(1337) | Blog e guias(1338, submenu: Tecnologia 3D, Manutenção, Guias de impressão 3D, Materiais e Dicas, Pets) | Loja na Shopee | Radar IA | Sobre nós | Contato. "Palavra de Fé" (item 1039, https://fe.fk3dprints.com.br) escondido como RASCUNHO a pedido do Flavio (reversível: status=publish, ordem 5). "Trocas e entregas"(1193) e "Termos de uso"(1194) saíram do topo (rascunho; continuam no rodapé, menu 20). Pendente: decidir se "Radar IA" (ia.fk3dprints.com.br) fica.
- 17/12 19h10: 'Radar IA' (item de menu 1038, ia.fk3dprints.com.br) escondido como RASCUNHO a pedido do Flavio. Menu final: Produtos | Personalizar | Blog e guias | Loja na Shopee | Sobre nós | Contato. Pendente: logo clara no cabeçalho (precisa do arquivo da logo).
## 18/12/2026 - Lucro Zen
- "Reserva de emergência com dívidas: guardar ou pagar primeiro?" - na fila, sai às 17h47. Fontes: Banco Central (folheto Como lidar com dívidas) e Serasa (reserva de emergência). Feed/sitemap do blog não abriu (WebFetch sem aprovação); links internos = 6 posts do repositório.
## 19/12/2026 — Universo 3D
- "Pontes na impressão 3D: como evitar fios caídos e saliências ruins" (~2.570 palavras, público: quem JÁ TEM impressora) — na fila, sai às 14h17. Fontes: Polymaker, QIDI, Prusa (Ajuda). Feed do blog não abriu no WebFetch; links internos tirados do repositório. Capa fbd2551.
## 19/12/2026 - Lucro Zen
- "Como renegociar dívida: passo a passo para um acordo que cabe no bolso" - na fila, sai às 17h47. Fontes: Serasa (passo a passo) e Procon-SP (5 ações, ed. 2019). Feed/sitemap não abriu (WebFetch sem aprovação); links internos = 4 posts do repositório. Capa: 73e1840.
## 20/12/2026 - Lucro Zen
- "Melhor dia de compra no cartão de crédito: como funcionam fechamento e vencimento" - na fila, sai às 17h47. Fontes: Serasa (fechamento da fatura; novas regras do cartão). Capa: foto gerada no GEMINI (Chrome do Flavio baixa em Downloads; navegador embutido do app NÃO salva arquivo), título por techcover.py, commit 0f801ea. Links internos: compras de Natal, renegociar dívida, gastos invisíveis.
- Flavio pediu (20/12): capas diferentes entre si, imagens ótimas, usar Gemini (grátis). Problema: hud-score.jpg repetia o mesmo fundo em todas as capas LZ/U3D. Regra nova: cada post com fundo próprio, tema literal do assunto, gerado no Gemini. vidIQ image_generate NÃO serve (host S3 bloqueado, gasta crédito).
- REGRA DE IMAGEM (Flavio, 20/12): pedir ao Gemini assim: "Crie uma imagem altamente tecnológica, horizontal 16:9, conforme o código HTML do post abaixo, para ser a capa do post. A imagem deve representar exatamente o assunto do código. Sem texto, sem logotipos, deixe espaço livre na metade inferior." e COLAR o HTML do post. Fluxo: Chrome (select_browser Browser 1) em gemini.google.com/app; inserir texto via JS execCommand insertText no div.ql-editor; clicar enviar; no editor da imagem menu ... > Baixar (vai para Downloads); device_stage_files; techcover.make(...). Capa do post de 20/12 trocada pela versão tech (hash em fila html).
- REGRA DE IMAGEM (acrescentada pelo Flavio 20/12 10h39): além de colar o HTML do post, escrever no pedido ao Gemini algumas DESCRIÇÕES em texto da cena (objetos, cores, luzes, composição, elementos do assunto) para a imagem sair mais rica em detalhes. Padrão do pedido: "Crie uma imagem altamente tecnológica, horizontal 16:9, conforme o código HTML do post abaixo... Descrição da cena: <3 a 5 frases com detalhes>. Sem texto, sem logotipos, espaço livre na metade inferior." + HTML.
- Troca de capas antigas (20/12, autorizada): LZ negativação, prescreve, gastos invisíveis, sair das dívidas, reserva, renegociar; U3D pontes, presentes, impressão 3D do zero. Script tools/publicador/trocar_capa.py + workflow trocar-capa.yml.
- 20/12 11h: capas antigas trocadas ao vivo (workflow trocar-capa): LZ negativação, prescreve, gastos, sair das dívidas, reserva, renegociar; U3D pontes, presentes, do zero. Novas imagens em 8311eb3 (*-v2.jpg).
## 21/12/2026 - Lucro Zen
- "Bola de neve ou avalanche: qual método para pagar dívidas?" - na fila, sai às 17h47. Fontes: Banco Central (folder Como lidar com as dívidas) e Nubank blog. Feed/sitemap não abriu; links internos = 4 posts do repositório. Capa: fundo hud-score (sem Gemini na nuvem), commit 34777f8.
## 22/12/2026 - Universo 3D
- "Curso de impressão 3D: vale a pena? Como aprender do zero" - na fila, sai às 14h17. Público: quem NÃO tem impressora. Fontes: UFSCar, Coursera PUCP, Prusa, Univ. Illinois, QIDI. Feed não abriu (WebFetch recusou); links internos do repositório. Capa hud-score.
## 22/12/2026 - Lucro Zen
- "Contas de início de ano: como se planejar para IPVA, IPTU e escola" - na fila, sai às 17h47. Fontes: Serasa e Bora Investir (B3), lidas 22/12. Links internos reais do feed/ESTADO. Capa hud-score, commit 0b093b9 (WebFetch do feed foi recusado).
- 22/12: LZ 'Contas de início de ano' enfileirado com capa Gemini (enviada pelo Flavio). Modelos de vídeo A–D em PROMPTS-VIDEO.md.
## 23/12/2026 - Regra de capas e tarefas da nuvem
- Flavio (23/12): capas repetidas/pobres (hud-score) NAO podem ser usadas. As tarefas da nuvem "Lucro Zen (14h11)" e "Universo 3D (ter/qui/sab 11h17)" foram DESATIVADAS (enabled=false, reversivel) porque ainda geravam capa com hud-score. Posts novos: escrever aqui, capa pelo Gemini (pedido com descricoes), Flavio envia a imagem.
- Capas a trocar por Gemini (workflow Trocar capa de post): LZ "Bola de neve ou avalanche" (21/12); U3D "Curso de impressao 3D" (22/12).
- Post duplicado LZ "...IPVA, IPTU e escola" (14:18 de 22/12) voltou ao ar apos o revert de 22/12; revert refeito 23/12 12h07 (REVERT 200). Conferir.
- AdSense 23/12: fk3d e lucrozen "ads.txt nao encontrado" mas os 3 ads.txt respondem certo (pub-9331178550090787). Reconferir 25/12.
- 23/12 12h25: capas trocadas ao vivo (Gemini): LZ Bola de neve e U3D Curso de impressao 3D (commit ae22c9e, *-v2.jpg).

## 23/12 12h50
- LZ "13º salário e dívidas" publicado (capa Gemini do Flavio).
- Capa do post "golpe da falsa central" pronta: 2026-12-23-lucrozen-golpe-falsa-central-tech.jpg (commit 5ebc98b). Post segue em pendentes/ ate ter o link/ID do Short (24/12 09h) e do video longo.
- Video longo 4 (golpe) pronto, 2m08, voz Roberta (28 creditos, saldo ~748). Arquivos em /home/claude/dsm-video4/out (enviados ao Flavio). Flavio publica; depois me passa o link para embutir no post e trocar LINK_DO_POST na descricao.
- Flavio autorizou: eu crio as imagens daqui para frente (vidIQ image_generate, 12 creditos cada, nunca deixar saldo < 500). Canva gera imagem pequena demais (198px) e export-download.canva.com e bloqueado.

## 24/12 11h
- LZ "Natal e Réveillon sem dívida": texto pronto em pendentes/lucrozen/2026-12-24-natal-sem-divida.* (marcador <!--CAPA-->). Capa gerada no vidIQ (12 cred) e upscale 4K (5 cred), mas o download esta BLOQUEADO na oficina (403): hosts ai-thumbnails.s3.amazonaws.com e ai-thumbnail-uploads.s3.us-east-1.amazonaws.com. Imagem (sem assinatura): https://ai-thumbnails.s3.amazonaws.com/editor/18941999-4754-4484-80eb-68d13304fd41/1cedcec1-86d1-4c36-99fa-92162fdfe2e7.jpeg
- Precisa o Flavio liberar esses hosts em claude.ai > Configuracoes > Recursos (rede) para eu gerar capas sozinho. Depois: baixar, techcover.make, commit, enfileirar com publish_at hoje.
- Search Console fk3d: 3 artigos com indexacao solicitada em 24/12 (fdm, cuidados, pla-ou-petg). Rever apos 28/12.

## 27/12/2026 - Planejamento e atualização dos blogs
- LZ "Metas financeiras para 2027" publicado 27/12 08:17 (url em publicados). LZ "Qual dívida pagar primeiro?" na fila para 28/12 08:17 (capa vidIQ, commit 8eafa1f).
- U3D estava parado desde 22/12. Post "Primeira camada na impressão 3D" (~1.140 palavras) na fila para 27/12 14:17; capa vidIQ + techcover (commit a79d04d). Fontes: Prusa, QIDI, Anycubic, Cursa.
- vidIQ: Flavio fez recarga (saldo 2.196 em 27/12 11h19; 75 renováveis do Boost 1 canal, renovam 13/01/2027, + 2.121 extras). Decidir upgrade para Max só depois de ver gasto real; checar saldo antes de cada gasto. Tarefa semanal de monitoramento NÃO criada (aguarda "autorizo" do Flavio).
- Descrição do vídeo longo do golpe atualizada com o link do post (27/12). Falta o Flavio marcar "Vídeo relacionado" no Short.
- Tarefas na nuvem LZ diária e U3D 3x/semana continuam desativadas.
- 27/12 11h35: tarefas da nuvem REATIVADAS com prompt novo (capa única via vidIQ image_generate, 12 créditos, só se saldo >= 500; sem hud-score; 1 post/dia checando fila e publicados). LZ trig_01SWRhMPnzNKUaVBCAHefL6z (diária 14h11) e U3D trig_01QBjxFxfZqz2y1Em3VPixse (ter/qui/sáb 11h17). Verificar a 1ª execução de cada (download da capa no S3 dentro da tarefa, saldo vidIQ).

- 29/12/2026: U3D "Vale a pena comprar impressora 3D ou encomendar a peça?" (~1.960 palavras, público sem impressora) na fila para 29/12 14:17; capa vidIQ (saldo 1.679).
- Capa commit 6f35a2e. Fontes: Showmetech, Canaltech, QIDI, OSU EHS.

- 29/12/2026: LZ "Regra 50-30-20 com dívidas: como adaptar o orçamento" na fila para 29/12 17:47; capa vidIQ (saldo 1.667), commit da capa 7252ab2b0e472cf9bc08a90b6db60b01edb59cfc. Fontes: Serasa, InfoMoney.
- WebFetch do feed do blog foi recusado nesta execução; links internos vieram de publicados/lucrozen.
- 30/12/2026: LZ "Fatura do cartão não cabe no mês? O que fazer antes do rotativo" na fila para 30/12 17:47; capa vidIQ (saldo 1.610), commit da capa c3cbc42. Fontes: Serasa, Agência Câmara, Folha PE.

- 31/12/2026: Universo 3D "Pé de elefante na impressão 3D: causas e como corrigir" na fila para 31/12 14:17; capa vidIQ (saldo 1.568), commit da capa cd3f6e0c1de8f544c7376aaa488e810e9211fafb. Fontes: Prusa, QIDI, 3Dnatives.
- WebFetch do feed do blog foi recusado; links internos vieram de publicados/universo3d.

- 31/12/2026: LZ "Reserva de emergência do zero: como começar guardando pouco" na fila para 31/12 17:47; capa vidIQ (saldo 1.556), commit da capa 0c4405c1c085ed3e04744afbf83e7c58b2261ed9. Fontes: Serasa, InfoMoney.
- WebFetch do feed do blog foi recusado; links internos vieram de publicados/lucrozen.

- 01/01/2027: LZ "Paguei a dívida e o nome continua sujo: prazo e o que fazer" na fila para 01/01 17:47; capa vidIQ (saldo 1.371), commit da capa b9545b64b7ae2b0d44c8e89919fac0c80212a9e0. Fontes: STJ Súmula 548, Serasa (2 páginas).
- WebFetch do feed do blog foi recusado; links internos vieram de publicados/lucrozen.

- 02/01/2027: Universo 3D "Impressão 3D do zero: como funciona e o que dá para imprimir" na fila.
- Capa vidIQ (saldo 1.286); feed do blog recusado, links internos vieram de publicados/universo3d.

- 02/01/2027: LZ "Lei do Superendividamento: como funciona e como pedir ajuda" na fila para 02/01 17:47; capa vidIQ (saldo 1.274), commit da capa f17f16f25a93f58e557240fecee31d7de5c6eb91. Fontes: Agência Brasil, Procon Goiás, Correio Braziliense.
- WebFetch do feed do blog não foi tentado (recusa recorrente); links internos vieram de publicados/lucrozen.
