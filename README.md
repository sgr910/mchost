# MCHost

Hospede um servidor de Minecraft **no seu celular Android**, num **PC com Windows** ou num PC com Linux, e controle tudo por um painel com botões, sem digitar comandos.

O MCHost é um app único: ele traz o Termux por baixo e um painel web (MCPanel) por cima, no estilo dos painéis de hospedagem.

> **Em teste.** Feito para uso próprio e entre amigos. Pode ter erros. Faça backup do seu mundo.

## Baixar

Vá em [**Releases**](../../releases) e baixe:

| Arquivo | Para quê |
|---|---|
| `MCHost-app-unico.apk` | Celular Android (arm64) |
| `MCHost-Windows.bat` | PC com Windows 10 ou 11 |
| `mcpanel-pc-install.sh` | PC com Ubuntu ou Debian |

Baixe **somente daqui**. O APK é assinado com uma chave de teste pública, então um APK vindo de outro lugar pode ser falso.

## Instalar no celular

1. Baixe o `MCHost-app-unico.apk` e abra. O Android vai pedir para permitir "instalar apps desconhecidos".
2. Abra o **MCHost** e siga os botões da tela. Na primeira vez ele baixa o Java e prepara tudo (precisa de internet e alguns minutos).
3. Na aba **Versões**, escolha o tipo e a versão do servidor. Depois toque em **Iniciar**.

Observações:
- O app usa o mesmo identificador do Termux. Se você já tem o Termux instalado, o Android não deixa instalar os dois ao mesmo tempo.
- Deixe o celular na tomada e tire a restrição de bateria do app, senão o Android pode fechar o servidor.
- Celular esquenta: use `view-distance` baixo (6 a 8).

## Instalar no Windows

1. Baixe o `MCHost-Windows.bat` e dê dois cliques. Se o Windows mostrar "O Windows protegeu o computador", toque em **Mais informações** e **Executar assim mesmo**.
2. Espere ele baixar o Python e copiar o painel (alguns minutos na primeira vez). Ele pergunta se o MCHost deve ligar junto com o Windows: responda S ou N.
3. O painel abre no navegador, já logado. Na aba **Versões**, escolha o servidor e toque em **Iniciar**. O Java certo é baixado sozinho.

- Use o atalho **MCHost** na área de trabalho para abrir e **Parar MCHost** para desligar (ele salva o mundo antes).
- Se o Firewall perguntar, toque em **Permitir**, para quem está no mesmo Wi-Fi conseguir entrar.
- Tudo fica em `%LOCALAPPDATA%\MCHost`, sem precisar de administrador. Para atualizar, rode o `.bat` novo: mundo, mods, backups e configurações ficam.

## Só controlar um servidor (sem hospedar)

Na primeira vez, o app do celular e o instalador do Windows perguntam se você quer **hospedar um servidor** ou **só controlar um servidor de outro aparelho**. No modo controle nada pesado é baixado: você coloca o endereço (ou lê o QR code) e entra com o código de 6 números.

## Conectar outro aparelho (QR code ou código)

No painel, em Configs → **Conectar outro aparelho**, aparece um QR code e um código de 6 números (valem 5 minutos e uma vez só). O outro aparelho lê o QR com a câmera, ou digita o código em "Entrar com código" na tela de login.

Ao contrário também: em Configs → **Outros servidores**, o PC mostra um QR; o celular com o servidor lê com o botão **Ler QR code** e o painel do celular abre no PC já logado.

## Usar no iPhone (controle remoto)

O iPhone não consegue hospedar o servidor, mas pode controlá-lo. Abra o endereço do painel no **Safari**, toque em **Compartilhar** e em **Adicionar à Tela de Início**. O MCHost vira um ícone que abre em tela cheia. Funciona igual em outro Android ou no PC (Chrome ou Edge → **Instalar app**).

## Instalar no PC (Ubuntu / Debian)

```
sudo bash mcpanel-pc-install.sh
```

Pode rodar de novo para atualizar: não apaga mundo, mods, backups nem configurações. Depois abra `http://IP-DO-PC:8080` no navegador.

## O que o painel faz

- **Console** com gráficos de CPU e RAM, e botões Iniciar / Reiniciar / Parar
- **Versões**: Vanilla, Paper, Purpur, Leaves, Spigot, Fabric, Forge e NeoForge, com lista de versões e builds
- **Jar personalizado**: envie qualquer .jar de servidor (Paper, Purpur, Spigot, Fabric, Mohist, Velocity, instalador do Forge/NeoForge...) e o painel descobre o que é, a versão do Minecraft e o Java certo. Se só tem um jar na pasta, é só clicar em Iniciar
- **Mods / Plugins**, **Arquivos** (editor, copiar, mover, zip) e **Propriedades** do servidor
- **Jogadores**: whitelist, ban, kick, op
- **Backups** manuais e agendados, e **Agendamentos** de tarefas
- **Rede**: endereços da rede local e túneis do [playit.gg](https://playit.gg) para amigos de fora
- **Bedrock**: instala e configura Geyser + Floodgate para quem joga no celular ou console
- **Subusuários** com permissões, login por Discord e registro de **Atividade**
- **Banco de dados**: cria bancos MySQL/MariaDB para plugins (LuckPerms, CoreProtect, Plan...) com usuário e senha prontos para copiar
- **Bots do Discord, Python, Node.js e sites**: em "Novo servidor" escolha o tipo. Vem com exemplo pronto, instala sozinho o requirements.txt / package.json, guarda o token em variáveis escondidas e dá link público https grátis (ou domínio próprio pelo Cloudflare) para sites
- **Conexão direta (sem playit)**: o painel abre a porta no roteador sozinho (UPnP), avisa se a internet usa CGNAT, entra por IPv6 (libera o firewall IPv6 do roteador), testa de fora e dá um nome grátis do DuckDNS que acompanha o IP
- **Domínio próprio no Minecraft**: a aba Rede monta o registro SRV com o endereço do playit ou do DuckDNS
- **Vários servidores** ligados ao mesmo tempo, cada um na sua porta (25565, 25566...), com lista de servidores e subusuários por servidor
- **Modo 2**: cabeçalho grande com nome, IP, botões de energia e tempo ligado; abas Console, Arquivos, Propriedades, Backups e Configurações (o resto em cartões). Escolha em Configs → Aparência
- Clique com o **botão direito** (ou segure o dedo) num arquivo para abrir o menu
- **Atualizar agora**: quando sai versão nova, o painel baixa sozinho e reinicia (os servidores ligados voltam sozinhos)
- Aviso de **porta em uso** antes de ligar (outro servidor do MCHost ou outro programa)

O painel roda um servidor por vez.

## Créditos e licença

O MCHost é um fork do [Termux](https://github.com/termux/termux-app) e segue a mesma licença, [GPLv3](LICENSE.md). Todo o crédito do terminal e do ambiente Linux é do projeto Termux.

Os nomes e logotipos dos tipos de servidor (Paper, Spigot, Fabric, Forge e outros) pertencem aos respectivos projetos. O MCHost não é afiliado à Mojang, à Microsoft nem a nenhum deles.
