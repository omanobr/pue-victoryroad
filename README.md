# pue-victoryroad

O **PUE** (P- Ultimate Evolved), jogo de fã do **Lyran** feito em Godot 4.7 sobre o PBA (P- Battle Advanced) de
The Daigan, rodando num **PS5 desbloqueado**. Aqui fica o programa pronto, o **PK Builder PS5**, que pega a sua cópia
do jogo para Windows e gera o título do PS5. Projeto pessoal, sem fins lucrativos.

> **Nenhum arquivo daqui traz o jogo.** Ele vem do servidor do Lyran: pelo launcher do PC ou pelo launcher do próprio título no PS5.

## Download

Em **[Releases](https://github.com/omanobr/pue-victoryroad/releases/latest)** a versão mais recente traz dois
arquivos separados; baixe **um** deles:

| Arquivo | O que é | Precisa de |
|---|---|---|
| `PUE-<versão>-PS5.ffpfsc` | **o título pronto, sem o jogo** (o mais fácil): o launcher baixa o jogo no próprio PS5 | kstuff (ou etaHEN), ShadowMountPlus e um jeito de copiar o arquivo (FTP ou pendrive) |
| `PUE-<versão>-PS5.zip` | o **PK Builder PS5**, para Windows: gera o título a partir da sua cópia do jogo | o mesmo, mais o jogo **para Windows** |

Os dois dão o mesmo título no PS5 (PPSA16261): use um só. Versões de teste aparecem como *pre-release*; a versão
normal é a marcada como *Latest*.

## O jogo

**PUE** (P- Ultimate Evolved), do **Lyran**: uma versão expandida do PBA (P- Battle Advanced, de The Daigan), um RPG
de fã em 3D com batalhas em tempo real, com campanha nova, coop online, conta com saves na nuvem e português próprio.
O jogo para Windows é baixado e atualizado pelo **PUE Launcher** do Lyran; avisos, ajuda e gente para jogar em coop
ficam no servidor do jogo no Discord: **https://discord.gg/NAy8W3H33W**. Todo o mérito do jogo é dos autores: este
projeto só faz a versão de Windows rodar no PS5. Os nomes e as marcas do jogo original pertencem aos seus donos; nem
o jogo de fã nem este projeto são oficiais.

## Tutorial

### Pela imagem pronta (`.ffpfsc`)

1. Baixe o `PUE-<versão>-PS5.ffpfsc` e copie para `/data/homebrew/` no PS5 (FTP na porta 2121 ou pendrive).
2. O ShadowMountPlus põe o título na tela inicial. Abra: o launcher mostra **PRIMEIRA INSTALAÇÃO**. Aperte
   **BAIXAR**: o jogo (~1,1 GB) vem do servidor do Lyran e fica em `/data/GodotPS5/pue/`.
3. No fim, aperte **JOGAR**. Das próximas vezes o launcher só confere se há versão nova.

Para trocar por uma imagem mais nova: feche o título, **apague a imagem antiga** e só então copie a nova (sobrescrever
uma imagem montada corrompe o título). O jogo baixado e os saves ficam.

### Pelo PK Builder (com a sua cópia do jogo)

**Você precisa de:** um PS5 desbloqueado com kstuff (ou etaHEN) e o **ShadowMountPlus**; um servidor FTP no PS5 na
porta 2121 (o ftpsrv, por exemplo) ou um pendrive; o jogo **para Windows**, baixado pelo PUE Launcher.

**Instalar (no PC):**
1. Baixe o `PUE-<versão>-PS5.zip` e extraia. A pasta `runtime` tem que ficar ao lado do `PK Builder PS5.exe`.
2. Abra o **PK Builder PS5.exe** (a janela abre em inglês; **Português (Brasil)**, no canto de cima à direita,
   troca).
3. **1 · Jogo**: **Pasta…** (a pasta do jogo) ou **Arquivo…** (o `.pck`).
   O programa confere se é o jogo certo e se a versão é compatível.
4. **2 · Formato**: **Pasta do título** (o jeito mais simples por FTP) ou **Imagem `.ffpfsc`** (um arquivo só,
   comprimido; dá para levar por pendrive).
5. **3 · Pasta de saída**: onde o resultado é gravado.
6. **4 · Enviar para o PS5** (opcional): marque, digite o IP do PS5 e clique em **Testar conexão**.
7. Clique em **Gerar para PS5**.

**Sem o envio automático**, copie o resultado para `/data/homebrew/` no PS5 (cada saída traz um `LEIA-ME.txt`):
- pasta: a pasta `PPSA16261-…/` inteira, e depois dê permissão 777 ao `eboot.bin` e ao `sce_module/libc.prx`
  (sem isso o PS5 mostra o erro CE-107750-0; o envio do PK Builder já faz isso);
- imagem: o arquivo `.ffpfsc`, por FTP ou pendrive, sem ajustar permissões.

**No PS5:** o ShadowMountPlus põe o jogo na tela inicial; abra como qualquer jogo. O título abre primeiro no
**launcher**: ele confere se saiu versão nova do jogo, mostra as novidades e tem os botões **Atualizar** e
**Jogar**. X escolhe, Círculo cancela um download, Quadrado troca o idioma, ↑↓ rolam as novidades. Na primeira
abertura o jogo instalado é conferido inteiro (uns 20 s).

**Atualizar o jogo:** pelo launcher, no próprio PS5. Ele baixa só o que mudou, confere o resultado e só então troca
o jogo; sem internet, joga-se a versão instalada.

**Atualizar o PK Builder** (engine nova, correções novas): baixe a release nova, gere de novo e envie por cima. Os
saves ficam em `/data/GodotPS5/userdata/` e não são apagados.

**Durante o jogo:**
- **touchpad (lado direito) + R3**: menu "Opções do PS5" (contador de FPS, painel de memória, frame generation
  experimental para TVs de 120 Hz);
- **touchpad (lado esquerdo) + R3**: chat do coop;
- campos de texto abrem um **teclado na tela** (R1: frases prontas para o chat);
- o login do Discord mostra o link com um **QR code** para abrir no celular;
- no menu inicial, **SAVES NA NUVEM** abre a conta do jogo (com a conta do Discord conectada).

O `LEIA-ME.md` dentro do zip explica o resto (online, klog, linha de comando).

## Estado

O jogo roda num PS5 Pro (firmware 13.60, kstuffNG, ShadowMountPlus) pelo Vulkan. As novidades de cada versão são
testadas no PC, com a mesma engine compilada para Linux, e depois no console; as notas da release dizem o que ainda
não foi visto no PS5.

## Como foi feito

A Godot 4.7.2 (a mesma versão do jogo) com uma plataforma de PS5: Vulkan pelo driver RADV do Mesa portado pelo
mihawk-99. O jogo não é recompilado: o PK Builder junta a engine pronta com o `.pck` que você baixou, que fica do
jeito que veio. As correções para o console (botões, fontes, carregamento, menu inicial) vão ao lado dele, em grupos
que só entram enquanto servem para a versão instalada; o launcher do título atualiza o jogo pelo servidor do Lyran,
com a autorização dele. O trabalho (engine, correções, testes) fica num repositório próprio; aqui só chegam as builds,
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

**PK Builder**
| Projeto | De | Usado para |
|---|---|---|
| [Python](https://www.python.org) 3.14 | Python Software Foundation | o PK Builder |
| [PyInstaller](https://github.com/pyinstaller/pyinstaller) | PyInstaller | o `.exe` |
| [Pillow](https://github.com/python-pillow/Pillow) | Pillow contributors | ícones e telas de abertura |
| [MkPFS](https://github.com/PSBrew/MkPFS) | PSBrew | imagens `.ffpfsc` do PS5 |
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

Feito com a ajuda do [Claude Code](https://claude.com/claude-code). As licenças do que vai dentro do zip vêm nele, nos
arquivos `LICENSE-*`.

## Publicação

O workflow **Publicar as builds** (`.github/workflows/publish.yml`) roda a cada hora e pode ser disparado à mão
(Actions > Publicar as builds > Run workflow). Ele usa o segredo `PBA_READ_TOKEN`, um token *fine-grained* que só lê
o repositório onde as builds são feitas; sem ele, não faz nada. Um zip que traga qualquer coisa que não é pública não
é publicado. O texto de cada release vem das notas das builds (as de todas as versões que saíram desde a última
release daqui).
