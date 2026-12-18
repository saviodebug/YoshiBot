# YoshiBot

Bot de Discord em Python (discord.py) que escrevi para administrar o servidor da comunidade Yoshizinho City: atendimento por tickets, moderação automática e manual, cargos por reação, logs e aviso de vídeos e lives do canal do YouTube.

Servidor da comunidade: https://discord.gg/2AHxXhb8Sh

## O que ele faz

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

### Persistência

Não há banco de dados. Contadores, tickets, infrações, boosters e avaliações são gravados como mensagens/embeds em canais privados do próprio servidor e relidos pelo bot (`utils/discord_db.py`). É simples de hospedar, mas fica limitado pela velocidade de leitura do histórico do Discord.

## Comandos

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

## Estrutura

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

## Tecnologias

Python 3.10+, discord.py 2.x, aiohttp, python-dotenv, YouTube Data API v3. Hospedagem na Discloud (`discloud.config`).

## Como rodar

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

### Testes

```bash
python -m unittest discover -s tests -t .
```

A suíte ainda é pequena (cobre a permissão dos comandos de teste do YouTube) e não conecta ao Discord.

### Deploy na Discloud

O deploy é manual, por zip. A pasta `deploys discloud/` guarda os zips localmente (eles não vão para o Git); o checklist do que não pode ir no zip está em [`deploys discloud/README.md`](deploys%20discloud/README.md).

## Licença

MIT. Veja [LICENSE](LICENSE).
