# pue-victoryroad

O **PUE** (P- Ultimate Evolved), jogo de fã do **Lyran** feito em Godot 4.7 sobre o PBA (P- Battle Advanced) de
The Daigan, rodando num **PS5 desbloqueado**. Aqui fica o **título pronto para PS5**: ele baixa o jogo no próprio console
e se atualiza sozinho. Projeto pessoal, sem fins lucrativos.

> **Nenhum arquivo daqui traz o jogo.** Ele vem do servidor do Lyran, baixado pelo launcher do próprio título no PS5.

## Download

Em **[Releases](https://github.com/omanobr/pue-victoryroad/releases/latest)**, baixe o **`PUE-<versão>-PS5.zip`**: a pasta do
título, sem o jogo. A versão normal é a marcada como *Latest*. As páginas de *pre-release* são de teste ou do atualizador
do launcher: não precisa baixar nada delas.

## O jogo

**PUE** (P- Ultimate Evolved), do **Lyran**: uma versão expandida do PBA (P- Battle Advanced, de The Daigan), um RPG
de fã em 3D com batalhas em tempo real, com campanha nova, coop online, conta com saves na nuvem e português próprio.
O jogo para Windows é baixado e atualizado pelo **PUE Launcher** do Lyran; avisos, ajuda e gente para jogar em coop
ficam no servidor do jogo no Discord: **https://discord.gg/NAy8W3H33W**. Todo o mérito do jogo é dos autores: este
projeto só faz a versão de Windows rodar no PS5. Os nomes e as marcas do jogo original pertencem aos seus donos; nem
o jogo de fã nem este projeto são oficiais.

## Tutorial

**Você precisa de:** um PS5 desbloqueado com kstuff (ou etaHEN) e o **ShadowMountPlus**, um servidor FTP no PS5 na porta
2121 (o ftpsrv, por exemplo) e internet no console.

**Instalar:**
1. Baixe o `PUE-<versão>-PS5.zip` e extraia.
2. Copie a pasta **`PPSA71025-PUE`** inteira para `/data/homebrew/` no PS5.
3. Dê permissão **777** à pasta e a tudo dentro dela. Sem isso o PS5 pode mostrar o erro CE-107750-0, e o launcher não
   consegue se atualizar. Alguns servidores FTP já fazem isso.
4. O ShadowMountPlus põe o título na tela inicial. Abra: o launcher mostra **PRIMEIRA INSTALAÇÃO**. Aperte **BAIXAR**: o
   jogo (~1,1 GB) vem do servidor do Lyran.
5. No fim, aperte **JOGAR**.

**Vindo da 0.5.1 ou anterior** (imagem `.ffpfsc` ou PPSA16261): instale a pasta nova, abra, confira o seu save e só então
apague o título antigo. **Não apague `/data/GodotPS5`**: os saves e o jogo baixado ficam lá e servem para o título novo.

**Atualizar:** tudo pelo launcher, no próprio PS5.
- **O jogo:** quando sai versão nova, aperte **ATUALIZAR**. Ele baixa só o que mudou e só troca o jogo depois de conferir.
- **A versão de PS5** (engine, launcher e correções): o launcher também avisa, baixa, troca e reabre sozinho.
- Sem internet, joga-se a versão instalada.

No launcher, X escolhe, Círculo cancela um download, Quadrado troca o idioma e ↑↓ rolam as novidades.

**Durante o jogo:**
- **touchpad (lado direito) + R3**: menu "Opções do PS5" (contador de FPS, painel de memória, frame generation
  experimental para TVs de 120 Hz);
- **touchpad (lado esquerdo) + R3**: chat do coop;
- campos de texto abrem um **teclado na tela** (R1: frases prontas para o chat);
- o login do Discord mostra o link com um **QR code** para abrir no celular;
- no menu inicial, **SAVES NA NUVEM** abre a conta do jogo (com a conta do Discord conectada).

## Estado

O jogo roda num PS5 Pro (firmware 13.60, kstuffNG, ShadowMountPlus) pelo Vulkan. As novidades de cada versão são
testadas no PC, com a mesma engine compilada para Linux, e depois no console; as notas da release dizem o que ainda
não foi visto no PS5.

## Como foi feito

A Godot 4.7.2 (a mesma versão do jogo) com uma plataforma de PS5: Vulkan pelo driver RADV do Mesa portado pelo
mihawk-99. O jogo não é recompilado: a engine abre o arquivo do jogo do jeito que veio. As correções para o console (botões, fontes, carregamento, menu inicial) vão ao lado dele, em grupos
que só entram enquanto servem para a versão instalada; o launcher do título atualiza o jogo pelo servidor do Lyran,
com a autorização dele, e a própria versão de PS5 por este repositório. O trabalho (engine, correções, testes) fica num repositório próprio; aqui só chegam as builds,
publicadas por `scripts/publish.py`.

## Créditos

Este projeto só existe porque muita gente publicou o que fez. Obrigado a todos.

**O jogo**: todos os créditos do jogo vão para o **Lyran**.
- **PUE** (P- Ultimate Evolved), do **Lyran**, sobre o **[PBA](https://thedaigan.itch.io/pba)** (P- Battle
  Advanced), de **The Daigan** (Daigan Games).

**Versão de PS5 e launcher**: By: **Liankael**.

**Engine**
| Projeto | De | Usado para |
|---|---|---|
| [Godot Engine](https://github.com/godotengine/godot) | Godot Engine contributors | a engine (4.7.2, MIT) |
| [PS5_Godot](https://github.com/Yahballon/PS5_Godot) | Yahballon | base da plataforma PS5 (controle, áudio, arquivos, `.pck`) |
| [tmp_lap](https://github.com/Yahballon/tmp_lap), [PS5-DevBridge](https://github.com/Yahballon/PS5-DevBridge) | Yahballon | receita e SDK do build de referência do PS5_Godot |
| [PS5_Vulkan](https://github.com/mihawk-99/PS5_Vulkan), [PS5_Mesa](https://github.com/mihawk-99/PS5_Mesa) | mihawk-99 (fork do [Mesa](https://mesa3d.org)) | driver Vulkan RADV no PS5, toolchain e receita do título |
| [PS5_PayloadSDK](https://github.com/mihawk-99/PS5_PayloadSDK) | mihawk-99 (fork do [ps5-payload-dev/sdk](https://github.com/ps5-payload-dev/sdk)) | SDK e camada de plataforma do título PS5 |
| [PS5_MihawkGen](https://github.com/mihawk-99/PS5_MihawkGen) | mihawk-99 | frame generation no PS5 |
| [QR Code generator](https://github.com/nayuki/QR-Code-generator) | Project Nayuki | o QR code do login na tela |
| [LLVM / Clang](https://github.com/llvm/llvm-project) | LLVM project | compiladores do PS5 |

**Online**
| Projeto | De | Usado para |
|---|---|---|
| [libdatachannel](https://github.com/paullouisageneau/libdatachannel), [libjuice](https://github.com/paullouisageneau/libjuice) | paullouisageneau | WebRTC (canais de dados, ICE/STUN) |
| [usrsctp](https://github.com/sctplab/usrsctp) | sctplab | SCTP do WebRTC |
| [plog](https://github.com/SergiusTheBest/plog) | SergiusTheBest | log da libdatachannel |
| [webrtc-native](https://github.com/godotengine/webrtc-native) | Godot Engine | a cola entre a Godot e a libdatachannel |
| [Mbed TLS](https://github.com/Mbed-TLS/mbedtls) | Mbed TLS | TLS e DTLS (dentro da Godot) |
| [shadPS4](https://github.com/shadps4-emu/shadPS4) | shadPS4 | consulta aos protótipos do resolvedor de nomes do console |

**Montagem do título**
| Projeto | De | Usado para |
|---|---|---|
| [Python](https://www.python.org) 3.14 | Python Software Foundation | as ferramentas que montam o título |
| [Pillow](https://github.com/python-pillow/Pillow) | Pillow contributors | ícones e telas de abertura |
| [MkPFS](https://github.com/PSBrew/MkPFS) | PSBrew | imagens `.ffpfsc` do PS5 (até a 0.5.1) |
| [bc7enc_rdo](https://github.com/richgel999/bc7enc_rdo) | richgel999 | fundo da tela inicial do PS5 em BC7 |
| [DejaVu Fonts](https://github.com/dejavu-fonts/dejavu-fonts) | DejaVu | fonte reserva dos símbolos dos botões |
| [GDRE Tools](https://github.com/GDRETools/gdsdecomp) | GDRETools | estudar o `.pck` e o bytecode do jogo |
| [WSL](https://learn.microsoft.com/windows/wsl/), [SCons](https://scons.org), [GitHub Actions](https://github.com/features/actions) | | compilar a engine e publicar as builds |

**No console** (do usuário; não vêm no zip): [ShadowMountPlus](https://github.com/drakmor/ShadowMountPlus) (drakmor),
[kstuff](https://github.com/EchoStretch/kstuff) (EchoStretch), [ftpsrv](https://github.com/ps5-payload-dev/ftpsrv) e
[klogsrv](https://github.com/ps5-payload-dev/klogsrv) (ps5-payload-dev).

**Referências** (anotações e soluções que guiaram o port)
- [haloce-nx](https://github.com/nx-mod/haloce-nx) (`PS5_FINDINGS.md`): gerar e assinar o `eboot.bin`, memória de um título.
- [PS5_Longshot_Plus](https://github.com/groovy2312/PS5_Longshot_Plus): `param.json` e a decisão pela rota Vulkan.
- [unofficial-stremio-ps5-port](https://github.com/Sp9nky/unofficial-stremio-ps5-port): app OpenGL + `.ffpfsc` + ShadowMountPlus.
- [playden-ps5](https://github.com/leolobato/playden-ps5): o erro CE-107750-0 (permissões pelo FTP).

Feito com a ajuda do [Claude Code](https://claude.com/claude-code). As licenças do que vai dentro do título vêm nele, na
pasta `assets/licencas`.

## Publicação

O workflow **Publicar as builds** (`.github/workflows/publish.yml`) roda a cada hora e pode ser disparado à mão
(Actions > Publicar as builds > Run workflow). Ele usa o segredo `PBA_READ_TOKEN`, um token *fine-grained* que só lê
o repositório onde as builds são feitas; sem ele, não faz nada. Um zip que traga qualquer coisa que não é pública não
é publicado. O que o launcher baixa para se atualizar fica na pre-release `pk-titulo`, com lista assinada. O texto de cada release vem das notas das builds (as de todas as versões que saíram desde a última
release daqui).
