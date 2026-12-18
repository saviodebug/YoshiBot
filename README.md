# YoshiBot

Bot de Discord em Python (discord.py) que escrevi e mantenho para a comunidade Yoshizinho City e para o servidor de suporte e vendas de um software meu. Faz atendimento de tickets com IA, moderação, logs, integrações e roda com troca automática de servidor quando o principal cai.

Comunidade: https://discord.gg/2AHxXhb8Sh

## O que está aberto aqui e o que não está

| | Versão 1 (este repositório) | Versão atual |
|---|---|---|
| Código | Aberto, licença MIT | Privado (repositório separado) |
| Época | Agosto de 2026 | Em produção, atualizada até dezembro de 2026 |
| Escopo | Comunidade: tickets, anti-spam, moderação, logs, cargos, YouTube | Tudo da v1 mais atendimento com IA, loja, recuperação após queda e contingência |
| Testes | 2 (permissões dos comandos de teste do YouTube) | 356 testes na suíte |

O código atual fica privado porque é o atendimento de uma loja ativa: tem a base de suporte, regras comerciais e configuração de produção. Este repositório guarda o código da v1, que continua funcional, e a descrição da versão atual com o que existe no código dela. Nada do código privado foi copiado para cá.

## Versão atual

Descrição feita a partir do código e dos testes do repositório privado (dezembro de 2026).

### Atendimento de tickets com IA

- Junta as mensagens que o cliente manda em sequência, lê o texto das imagens anexadas com OCR no próprio servidor e remove dados pessoais (e-mail, telefone, CPF, chaves, links, menções) antes de qualquer chamada externa.
- Escolhe os artigos da base de conhecimento com busca híbrida: palavras e pedaços de palavra, um classificador treinado com exemplos e correções, e embeddings. Mensagem curta herda o assunto da conversa.
- Pede a resposta ao primeiro motor de uma lista configurável: modelos de linguagem em nuvem, um adaptador LoRA treinado por mim e, opcionalmente, qualquer API compatível com a da OpenAI. Se um motor falha, estoura a cota ou tem a resposta barrada, passa para o próximo. Cada motor tem fila, limite por minuto e por dia, e o estado real (pausa, cota, erros, latência) aparece num comando de diagnóstico.
- Confere a resposta contra a base antes de enviar: números, preços, links, canais, nomes de botões, promessas que o atendimento não pode fazer e quanto o texto foge dos artigos. Barrada em todos os motores, sai o texto aprovado do artigo ou a equipe é chamada.
- Ações com efeito (trocar a máquina vinculada a uma licença, procurar um pedido, chamar a equipe, fechar o ticket no prazo que a equipe deu) são decididas por código. A IA só aponta o assunto.
- Memória por ticket com resumo, avaliações e expiração. A equipe corrige respostas; a correção vira proposta, é testada numa cópia da base e só entra com aprovação.
- Treino contínuo em processo separado: cenários sintéticos, avaliação cruzada entre modelos e sugestões que o responsável aprova ou recusa.

### Assistente no privado da equipe
No privado (DM), o responsável conversa com o bot em linguagem natural:
- Pergunta qualquer coisa: o bot responde pela base de conhecimento, pesquisa quando a base não tem a resposta e guarda as correções como proposta para aprovação.
- Dá ordens sobre os tickets sem abrir o Discord do cliente: "fala pro fulano que…", "o que o fulano quer?", "fecha o ticket do fulano". O bot acha o ticket pelo nome do cliente, mesmo com erro de digitação.
- Testa o atendimento: `testar <pergunta>` (com print, se quiser) e `simular`, uma conversa inteira em que o bot lembra o que foi dito, sem tocar em clientes.
- Acompanha e melhora: lista do que o bot não soube responder, base de conhecimento com versões e desfazer, relatório da semana, prova rápida sem gastar IA e qual motor está respondendo.
- Consulta as vendas por período em linguagem natural ("quanto vendeu semana passada?").

### Tickets e transcripts

- Tickets da comunidade com menu de categorias, formulário, numeração, botões de assumir, liberar e fechar, e avaliação de 1 a 5 por mensagem direta (herdado da v1).
- Tickets de suporte em tópicos, atendidos pela IA e pela equipe. A equipe pode mandar o bot fechar, ficar quieto ou continuar, e dar prazo ("se não responder até as 19h, fecha").
- Fechamento salva o transcript em HTML (todo conteúdo do Discord escapado, sem script), publica num site de consulta, registra no canal de log, manda o link ao cliente e só então apaga o tópico. Se não conseguir salvar, apenas tranca e arquiva.

### Moderação

- Anti-spam com punição progressiva, canal armadilha, controle de mídia e comandos de moderação com checagem de hierarquia (v1).
- Moderação do chat da loja: anúncio de venda por fora, convite e link solto.
- Ordens da equipe ao bot em linguagem natural (apagar mensagens, castigo, expulsar, banir, consultar licença), com checagem de permissão e confirmação quando a ação é grande.
- Verificação de membros: o resultado vem de um site de verificação e a equipe recebe o resumo. O IP é guardado só como HMAC e mostrado mascarado.
- Os eventos de cada servidor são separados no `main.py`: moderação e logs da comunidade não agem no servidor da loja.

### Logs

Entrada e saída de membros, mensagens apagadas e editadas, voz, cargos e apelidos (com consulta ao audit log), boosters, tickets abertos e fechados, infrações e avaliações.

### Integrações

- YouTube Data API: aviso de vídeos e lives novos.
- Pagamentos: o bot lê os pedidos confirmados que o sistema de pagamento publica num canal, gera a licença numa API de licenças e entrega no carrinho do comprador. Cada pedido é entregue uma vez só, mesmo depois de queda ou troca de servidor.
- Banco Postgres gerenciado (TLS com verificação de certificado) para o lease, o estado, os transcripts e a verificação; SQLite local para a memória do atendimento.

### Automações

- Entrega de licenças e releitura periódica dos pedidos para recuperar os que chegaram com o bot fora.
- Liberação da versão gratuita do software a partir de prints, lidos com OCR local.
- Sorteios com limite de vagas.
- Relatório de vendas por período pedido em linguagem natural no privado do responsável ("quanto vendeu semana passada?").
- Pulso de saúde para o monitor do servidor e relatório diário do treino.

### Recuperação após queda

Ao ligar (depois de uma queda ou de uma troca de servidor):

- tickets em que o cliente falou por último há até 12 h recebem resposta; os mais antigos vão numa lista para o responsável;
- pedidos das últimas 24 h são relidos e o que já foi entregue não repete;
- prints de liberação são relidos a partir do último processado;
- verificações pendentes são processadas exatamente uma vez.

### Contingência com troca automática de servidor

O bot roda num servidor principal e tem uma reserva em nuvem. Só um atende por vez:

- **Lease com época (fencing)** num banco gerenciado. O líder renova a cada 30 s; o lease vale 8 min. O servidor principal é o preferido; a reserva só assume com o lease vencido há mais de 2 min, então uma oscilação curta de rede não liga um segundo bot.
- **Evitar dois bots ao mesmo tempo:** o líder confere o próprio prazo numa tarefa separada e para sozinho antes de o lease vencer (pelo relógio monotônico local, contando do envio de cada renovação), e a reserva nunca pega um lease que o principal ainda não segurou. As vendas têm uma segunda proteção: cada pedido é reivindicado com a época do líder, então um líder antigo não entrega licença duplicada. O que isso não cobre: relógio do sistema congelado ou o processo inteiro parado (por exemplo, máquina suspensa).
- **Ações que não podem repetir** (entregar uma licença) passam por uma reivindicação gravada com a época atual. Se o mesmo pedido já foi pego em outra época, o bot avisa o responsável em vez de entregar de novo.
- **Estado junto com a liderança:** os arquivos SQLite e JSON vão para o banco a cada 5 min e na troca, com hash e checagem de integridade. Quem assume recebe o estado antes de ligar o bot e guarda uma cópia do que tinha. Época velha nunca sobrescreve época nova.
- **Volta automática:** quando o principal fica estável por 10 min, a reserva fecha o bot, envia o estado e libera o lease.

Publicação: um script roda os testes dos módulos principais no servidor antes de trocar o código, guarda a versão anterior e volta para ela se o bot não subir.

### Arquitetura

```mermaid
flowchart LR
    discord["Discord: comunidade e loja"]

    subgraph principal["Servidor principal"]
        vigiaP["Vigia: lease e estado"]
        botP["Bot: cogs de tickets, IA, moderação, logs, vendas"]
        localP[("SQLite e JSON locais")]
        treino["Treino contínuo"]
        vigiaP --> botP
        botP --> localP
        treino --> localP
    end

    subgraph reserva["Reserva em nuvem"]
        vigiaR["Vigia em espera"]
        botR["Bot, ligado só quando assume"]
        vigiaR -.-> botR
    end

    banco[("Banco gerenciado: lease, época, ações feitas, estado, transcripts")]
    ia["Modelos de IA em nuvem"]
    apis["APIs externas: YouTube, licenças"]
    site["Site de transcripts e verificação"]

    discord <--> botP
    discord -.- botR
    vigiaP <-->|"renova lease, envia estado"| banco
    vigiaR <-->|"pulso, recebe estado ao assumir"| banco
    botP --> ia
    botP --> apis
    botP -->|"transcript"| banco
    site -->|"leitura"| banco
```

### Desafios técnicos resolvidos

**Dois bots ligados ao mesmo tempo numa troca de servidor.** Com a reserva assumindo por tempo, uma queda de rede do principal podia deixar os dois atendendo.
Solução: lease com época no Postgres, usando o relógio do banco para o vencimento e o relógio monotônico local para a autoparada do líder antes do vencimento; a reserva espera um intervalo extra e não pega lease de época 0.
Teste: 14 testes de integração contra um Postgres real, num grupo separado do de produção e com tempos de segundos: queda do principal, oscilação curta, principal que pisca, volta só com estabilidade, líder sem banco que para sozinho, troca manual, reinício do processo, e um ciclo completo com dois bots falsos (principal, queda, reserva, volta) conferindo que nunca houve dois ligados. Rodou duas vezes seguidas sem falha. Ainda falta um failover real em produção.

**Licença entregue duas vezes depois de uma troca.** O pedido pode estar no meio da entrega quando a liderança muda.
Solução: antes de gerar a licença, o bot reivindica a chave do pedido com a época atual; a gravação só passa se ele ainda for o líder. A mesma época pode tentar de novo (falha da API), outra época não.
Teste: teste de integração de reivindicação entre épocas e testes do fluxo de venda com API fora do ar e erro incerto (não repete a criação).

**Estado local consistente na troca.** Copiar um SQLite com o bot escrevendo dá arquivo corrompido.
Solução: cópia pela API de backup do SQLite, SHA-256 e `integrity_check` antes de aplicar, escrita atômica, cópia do estado anterior e condição no banco para época velha não sobrescrever nova.
Teste: estado vai e volta entre os dois lados, época velha é recusada, estado corrompido é recusado sem trocar nenhum arquivo.

**Pedido ignorado em silêncio.** Um tipo de pedido fora do formato esperado era descartado sem aviso.
Solução: leitura tolerante do formato real, aviso à equipe quando não reconhece o pedido e releitura do canal a cada 2 min.
Teste: testes com pedidos no formato real, formato desconhecido, pedido já entregue e pagamento de outro comprador.

**Ticket sem resposta durante a queda.** Quem escreveu com o bot fora ficava esperando.
Solução: ao ligar, o bot procura tópicos em que a última mensagem é do cliente e responde pelo caminho normal; responder deixa o bot como última mensagem, então religar de novo não duplica.
Teste: teste de recuperação que confere uma resposta só por ticket.

**IA prometendo o que o atendimento não faz.** Em conversas reais, os modelos prometiam desempenho, diziam que tinham chamado a equipe sem chamar ou citavam preço e link fora da base.
Solução: conferência da resposta contra a base, ações decididas por código e texto aprovado como saída quando todos os motores são barrados.
Teste: 74 testes do atendimento e conjuntos de prova com casos reais anonimizados.

**Busca escolhendo o artigo errado.** Só palavras acertava 96,3% de 245 perguntas rotuladas.
Solução: busca híbrida (palavras e os 3 artigos mais próximos por embeddings), com vetores refeitos em segundo plano e nova tentativa depois de limite de taxa.
Teste: medição nos 245 casos (100% com a busca híbrida) e testes de cache, falha sem chave e nova tentativa.

**Modelo devolvendo o esquema JSON junto com a resposta.** Um dos modelos ecoava o esquema pedido ou omitia campos.
Solução: limpeza do eco, conferência dos campos obrigatórios e troca para o próximo motor.
Teste: testes de ordem dos motores, JSON ilegível e campo faltando.

### Testes

A suíte tem 319 métodos de teste em 21 arquivos (217 assíncronos) e roda 356 testes (algumas classes herdam testes); contagem de 18/12/2026. Usam dublês no lugar do Discord e das APIs. Os 14 de contingência ao vivo precisam de um Postgres de teste e são pulados sem ele. A suíte roda no servidor antes de cada publicação.

## Versão 1: o código deste repositório

O código daqui é a primeira versão do bot, só com a parte de comunidade. Ele roda sozinho com um token de bot e uma chave da YouTube Data API.

### O que ela faz

**Tickets**
- Central de atendimento com menu de categorias: Dúvida, Sorteio, Reportar alguém e Tag criador.
- Formulário (modal) antes de abrir as categorias que pedem um resumo.
- Numeração sequencial, botões para assumir, liberar e fechar o ticket.
- Transcript em `.txt` gerado antes do fechamento e enviado ao canal de log.
- Pedido de avaliação (1 a 5 estrelas) por DM ao dono do ticket depois do fechamento.

**Moderação**
- Anti-spam: flood, mensagens repetidas, excesso de menções, convites de outros servidores e links suspeitos. Punição progressiva: aviso, timeout de 10 min, timeout de 1 h e expulsão.
- Canal armadilha: quem não é staff e escreve nele é expulso.
- Controle de mídia: imagens e vídeos anexados só são aceitos nos canais liberados em `config.py`.
- Comandos `!ban`, `!kick`, `!timeout`, `!untimeout` e `!warn`, com checagem de hierarquia de cargos e registro da infração.

**Logs**
- Entrada e saída de membros, mensagem de boas-vindas e cargo automático.
- Mensagens apagadas e editadas, entrada/saída de canais de voz, mudanças de cargo e apelido (com consulta ao audit log).
- Cargo e log de booster.

**Outros**
- Cargos por reação.
- Monitor do YouTube (YouTube Data API v3, a cada 2 minutos) que avisa vídeos e lives novos mencionando o cargo de notificação.
- Ajuda (`!ajuda`) que muda conforme o nível de quem pede: membro, staff ou administração.
- Consultas de histórico para a staff.

**Persistência.** Não há banco de dados. Contadores, tickets, infrações, boosters e avaliações são gravados como mensagens/embeds em canais privados do próprio servidor e relidos pelo bot (`utils/discord_db.py`). É simples de hospedar, mas fica limitado pela velocidade de leitura do histórico do Discord. A versão atual trocou isso por SQLite local e Postgres.

### Comandos

| Comando | Quem pode usar | O que faz |
|---------|----------------|-----------|
| `!ajuda` (`!help`, `!comandos`) | Todos | Central de ajuda conforme o cargo. |
| `!regras` | Todos | Publica o painel de regras. |
| `!divulgacao` | Todos | Publica as regras de divulgação e da tag Creator. |
| `!cargos` | Todos | Publica o painel de cargos por reação. |
| `!ticket` | Gerenciar servidor | Publica a central de atendimento. |
| `!armadilha` | Gerenciar servidor | Publica o aviso do canal armadilha. |
| `!status` | Gerenciar servidor | Ping, módulos carregados, monitor do YouTube, tickets abertos e uptime. |
| `!testvideo`, `!testlive` | Gerenciar servidor | Dispara a notificação do último vídeo como vídeo ou como live. |
| `!ban`, `!kick`, `!timeout`, `!untimeout`, `!warn` | Staff com a permissão correspondente | Moderação manual com registro. |
| `!ticketinfo <id>`, `!tickets <membro>`, `!infracoes <membro>`, `!historico <membro>` | Staff | Consultas no histórico. |
| `!stats`, `!avaliacoes <staff>`, `!userinfo <membro>` | Staff | Estatísticas, avaliações de atendimento e resumo de um membro. |

"Staff" = administrador, quem tem Gerenciar servidor/Gerenciar mensagens ou um dos cargos de equipe listados em `cogs/moderacao.py` e `cogs/ticket.py`.

### Estrutura

```text
main.py            inicia o bot e carrega os cogs
config.py          variáveis de ambiente e IDs de canais/cargos do servidor
cogs/              um módulo por área (ticket, antispam, moderacao, youtube, ...)
utils/
  discord_db.py    leitura e escrita dos registros nos canais de log
  logs.py          envio padronizado de logs
  transcript.py    geração do transcript dos tickets
img/               GIF usado no painel de tickets
tests/             testes unittest
```

### Tecnologias

Python 3.10+, discord.py 2.x, aiohttp, python-dotenv, YouTube Data API v3. A v1 era hospedada na Discloud (`discloud.config`).

### Como rodar

O bot foi feito para um servidor específico: os IDs de canais e cargos estão em `config.py` e, em parte, direto nos cogs (`cargos.py`, `entradaEsaida.py`, `moderacao.py`, `ticket.py`). Para usar em outro servidor é preciso trocar esses IDs.

1. Crie a aplicação no Discord Developer Portal e ative as intents privilegiadas (o bot usa `Intents.all()`: membros, presença e conteúdo de mensagens).
2. Instale as dependências em um ambiente virtual:

   ```bash
   python -m venv .venv
   .venv/bin/pip install -r requirements.txt   # Windows: .venv\Scripts\pip
   ```

3. Copie `.env.example` para `.env` e preencha:

   | Variável | Uso |
   |----------|-----|
   | `DISCORD_TOKEN` | Token do bot. |
   | `YOUTUBE_API_KEY` | Chave da YouTube Data API v3. |

4. Rode `python main.py`.

O `.env` está no `.gitignore`; não versione o token.

### Testes e CI

```bash
python -m compileall -q .
python -m unittest discover -s tests -t .
```

A suíte ainda é pequena (cobre a permissão dos comandos de teste do YouTube) e não conecta ao Discord. O workflow em `.github/workflows/ci.yml` roda esses dois comandos e o gitleaks nos commits novos de cada push e pull request.

### Deploy na Discloud

O deploy da v1 era manual, por zip. A pasta `deploys discloud/` guarda os zips localmente (eles não vão para o Git); o checklist do que não pode ir no zip está em [`deploys discloud/README.md`](deploys%20discloud/README.md).

## Licença

O código da v1 está sob a licença MIT. Veja [LICENSE](LICENSE). A licença não cobre a versão atual, que é privada.
