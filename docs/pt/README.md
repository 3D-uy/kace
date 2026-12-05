![KACE — Klipper Automated Configuration Ecosystem](../assets/kace_banner.png)

# KACE

### Klipper Automated Configuration Ecosystem

**Configuração guiada de impressoras, preparação de firmware e implantação para Klipper.**

[![KACE version 0.10.0-rc.1](https://img.shields.io/badge/KACE-0.10.0--rc.1-e88c30?style=flat-square)](../../VERSION)

**O KACE 0.10.0-rc.1 está disponível para testes controlados em bancada.** O instalador verificado deste guia instala o runtime `7cd66e7`. A candidata publicada `ac4c6b2` passou na CI, incluindo a validação completa das configurações do Klipper. A primeira inicialização do Pi, a verificação da MCU e a colocação da impressora em serviço ainda exigem um teste físico. Aplicar uma configuração nova substitui o arquivo raiz ativo e pode descartar calibrações e includes anteriores. Verifique um backup externo antes de aplicá-la. [CI da candidata](https://github.com/3D-uy/kace/actions/runs/45678607330)
[![Status: pre-release](https://img.shields.io/badge/status-pre--release-d29b32?style=flat-square)](#estado-do-projeto)
[![Python 3.11+](https://img.shields.io/badge/Python-3.11%2B-3776AB?style=flat-square&logo=python&logoColor=white)](../en/INSTALLATION.md)
[![License: GPLv3](https://img.shields.io/badge/license-GPLv3-2d718f?style=flat-square)](../../LICENSE)
[![GitHub Actions: KACE CI](https://img.shields.io/github/actions/workflow/status/3D-uy/kace/ci.yml?branch=main&style=flat-square&label=tests&logo=githubactions&logoColor=white)](https://github.com/3D-uy/kace/actions/workflows/ci.yml)<br>
[![Host: Linux](https://img.shields.io/badge/host-Linux-454545?style=flat-square&logo=linux&logoColor=white)](../en/INSTALLATION.md)
[![Host: Raspberry Pi](https://img.shields.io/badge/host-Raspberry_Pi-A22846?style=flat-square&logo=raspberrypi&logoColor=white)](https://www.raspberrypi.com/software/)
[![For Klipper](https://img.shields.io/badge/for-Klipper-e88c30?style=flat-square)](https://www.klipper3d.org/)
[![API: Moonraker](https://img.shields.io/badge/API-Moonraker-5965a8?style=flat-square)](https://moonraker.readthedocs.io/en/latest/)
[![GitHub stars](https://img.shields.io/github/stars/3D-uy/kace?style=flat-square&logo=github&label=stars&color=e3b341)](https://github.com/3D-uy/kace)

🌐 [English](../../README.md) · [Español](../es/README.md) · [Português](README.md)

O KACE orienta as escolhas de hardware da impressora para gerar e revisar sua configuração do Klipper.
Seu assistente de terminal prepara firmware MCU quando suportado e acompanha a aplicação e a verificação da instalação.

[Início rápido](#início-rápido) · [Hardware](#hardware-e-plataformas) · [KACE Studio](#kace-studio) · [Documentação](#documentação)

<a id="o-que-o-kace-faz"></a>

## ✨ O que o KACE faz

| Capacidade | O que você obtém |
| --- | --- |
| 🔌 **Escolher hardware** | Seleção de placa/MCU, motores, sondas, termistores e ventoinhas. |
| 📄 **Gerar configuração** | `printer.cfg` e macros aplicáveis em `~/kace/`, a partir de perfis revisados e suas respostas. |
| ⚙️ **Preparar firmware** | Compilação para as MCUs declaradas, com o método de instalação disponível e as etapas manuais necessárias. |
| 🔎 **Revisar alterações** | Revisão da configuração nova e dos backups antes de publicar; instalação nova não mescla calibração nem includes antigos. |
| ✅ **Aplicar e verificar** | Implantação no host e verificações de ativação e identidade de firmware exigidas. |

<a id="conheça-o-assistente"></a>
<a id="configuração-guiada"></a>

## 🧙 Configuração guiada

O assistente de terminal oferece **português, inglês e espanhol**, com modos **Iniciante** e **Avançado**.

O editor de perfil permite **manter ou inverter a rotação de cada motor** em relação
ao `dir_pin` da placa/socket, incluindo os Z independentes e o extrusor. A rota sem
perfil oferece a mesma escolha. Só altera o `!` inicial, mantém homing e geometria
separados e exige verificar o sentido físico.

Cada opção do editor ocupa uma linha, com dicas curtas e explicações completas ao
abrir o campo. O sentido é escolhido por motor. A orientação breve de polaridade
preserva o menu existente; um sinal desconhecido segue provisório para conferir depois.

Instalações iniciais colocam o `macros.cfg` escolhido ao lado de `printer.cfg`, com
seu include no início, após o Mainsail. Os comentários da sonda ficam alinhados ao
lado dos parâmetros. Calibrar Z depois mantém uma revisão breve do curso e a
confirmação física quando necessária. Falhas de ativação mostram a causa observada;
o reinício permite que o erro anterior do Klipper desapareça dentro do prazo existente.

No código atual, os números e recomendações usam amarelo claro e as perguntas turquesa têm peso normal. Os catálogos mostram resultados numerados conforme o espaço disponível, sua quantidade visível, busca opcional em todo o catálogo e Voltar/Sair; a impressora exige uma escolha explícita. Os menus preservam a disposição contínua, as explicações em quadros e o desenho da sonda, ajustando o texto à largura do terminal. As revisões do perfil e da sonda explicam os parâmetros apresentados. O homing do perfil é reutilizado salvo ambiguidade automática. Voltar retorna a uma etapa interativa. O resumo da configuração gerada informa que a aplicação e a verificação da instalação continuam pendentes. O Crowsnest mostra seu estado observado em colunas alinhadas; sua presença não identifica quem o instalou.

A seleção da placa começa com candidatas para a MCU exata; buscar outras placas é uma ação explícita. A busca de impressora pede primeiro um nome e numera as correspondências visíveis a partir de um. A instalação nova revisa e valida a árvore nova, salva arquivos existentes fora dos includes ativos e não mescla SAVE_CONFIG, calibrações nem includes anteriores. Não exclui arquivos alheios. As APIs legadas de reconciliação mantêm a preservação, mas não são a política padrão da instalação guiada.

A instalação nova desvincula os ramos anteriores de sonda da árvore gerada ativa. Macros omitidas ficam em um arquivo inerte, com os bytes originais no backup. A validação se aplica à árvore nova completa; sua calibração precisa ser revisada para essa configuração. Os resumos de firmware e configuração mantêm valores brancos alinhados, títulos turquesa normais e separação entre grupos.

Se o offset provisório zero conflitar com o mínimo Z, o KACE oferece preparar um mínimo compatível de zero após confirmação explícita do curso físico. A mesma revisão permite informar um offset Z conhecido de uma sonda personalizada sem alterar o curso, após validação e confirmação. A calibração desconhecida continua pendente; cancelar preserva os valores aceitos e não se inventa um offset.

> **Escolher hardware** → **Configuração guiada** → **Verificar geometria**<br>
> → **Etapas de firmware** → **Gerar configuração Klipper** → **Revisar** → **Aplicar** → **Verificar**

As etapas de firmware dependem do alvo suportado e do fluxo escolhido.

Com homing Z por sonda, o KACE verifica se o offset de acionamento está dentro
do curso Z antes de preparar firmware. Um mínimo importado incompatível exige
revisão explícita; o KACE não o altera silenciosamente nem inventa um offset
medido. Se o firmware já foi verificado em uma instalação incompleta, execute
`kace` e escolha **Revisar mínimo de Z** para corrigir o mínimo salvo preservando
a evidência de firmware. Continue depois a configuração e as verificações;
essa edição não conclui a instalação. Veja [recuperação (EN)](../DEVELOPMENT.md).

<!-- Inserir aqui uma captura real do assistente/revisão: docs/assets/kace-wizard.png.
     Incluir texto alternativo e a versão do KACE capturada. Não usar um mockup como captura do produto. -->

Drivers TMC removíveis usam a fiação revisada do conector mesmo quando o exemplo do perfil cita outro chip. O mapeamento entre modelos exige correntes explícitas; veja [escopo e perfis aceitos (EN)](../TMC_SOCKET_MAPPING.md).

<a id="início-rápido"></a>

## 🚀 Início rápido

Em um **Raspberry Pi ou host Linux existente**, abra um terminal ou conecte por SSH.
Você precisa de **Python 3.11+**, Git, Bash, suporte a venv do Python e acesso à internet.
O instalador pode solicitar sudo para dependências do sistema e o comando `kace`.

```bash
git clone https://github.com/3D-uy/KACE.git kace-source &&
cd kace-source &&
KACE_SOURCE_REF="$(git rev-parse HEAD)" bash install.sh
```

Isso instala em `~/kace/` a revisão que você acabou de clonar e abre o KACE.
Execute `kace` para abrir novamente. Esta opção acompanha a branch padrão atual do repositório; para o candidato fixo, use a opção verificada abaixo.

Após revisar as alterações, confirme a aplicação e ativação e siga as [verificações de hardware (EN)](../HARDWARE_TESTING.md) antes de imprimir.

Aplicar e verificar a configuração exige um host com Klipper/Moonraker funcionando.
Para um Pi novo, comece pelo [KACE Studio](#kace-studio) ou pela [preparação manual do host (EN)](../en/INSTALLATION.md).

<a id="instalação-verificada-pinned"></a>

### 🔒 Instalação verificada / pinned

Para usar um candidato fixo com verificação do checksum do instalador, utilize o comando abaixo.
O comando verifica o SHA-256 do instalador baixado antes de executá-lo.

<details>
<summary>Mostrar o comando de instalação fixada</summary>

Requer `curl` e `sha256sum`. Revise o script antes de executá-lo.

```bash
KACE_COMMIT='7cd66e7985632670adb0c52fdaf5ad9f1ee16f84'
KACE_INSTALL_SHA256='8321a6c9706e459dbcd8e6e29b7f8a847e2cac2c9ffd5401f6ffe268281da452'
installer=$(mktemp)
trap 'rm -f "$installer"' EXIT
curl -fsSLo "$installer" "https://raw.githubusercontent.com/3D-uy/KACE/${KACE_COMMIT}/install.sh" &&
printf '%s  %s\n' "$KACE_INSTALL_SHA256" "$installer" | sha256sum -c - &&
KACE_SOURCE_REF="$KACE_COMMIT" KACE_EXPECTED_COMMIT="$KACE_COMMIT" bash "$installer"
```

</details>

<a id="kace-studio"></a>

## 🖥️ KACE Studio

O [KACE Studio](https://github.com/3D-uy/KACE-studio) é o aplicativo desktop complementar para preparar um Raspberry Pi pelo **Windows 10/11**.

- Grave uma imagem de Pi em SD/USB e configure hostname, conta, rede e SSH para o primeiro boot.
- Descubra o Pi e conecte por um espaço de trabalho SSH.
- Navegue e baixe arquivos por SFTP e continue a configuração com o KACE no Pi.

**O Studio prepara o host; o KACE configura a impressora.** O Studio requer Microsoft Edge WebView2 Runtime e também está em fase anterior à 1.0.
Consulte suas [instruções iniciais](https://github.com/3D-uy/KACE-studio/blob/main/docs/pt/README.md) para instalação e imagens/plataformas disponíveis.

<a id="hardware-e-plataformas"></a>

## 🔌 Hardware e plataformas

| Área | Escopo atual |
| --- | --- |
| Host do KACE | Raspberry Pi / Linux com Python 3.11+; a ativação usa Klipper e Moonraker. |
| Configuração da impressora | Cartesiana e CoreXY, extrusor principal e mesa aquecida, com os fluxos suportados de motores, sondas e ventoinhas. |
| Preparação pelo desktop | KACE Studio no Windows 10/11; o Studio valida as opções de modelo de Pi e SO. |

Os [contratos de placa atuais](../../data/board_contracts/v1/) declaram fluxos de firmware em execução para estes alvos exatos:

| Placa | Variante MCU | Conexão ao host |
| --- | --- | --- |
| BTT SKR Mini E3 v3.0 | STM32G0B1 | USB nativo |
| BTT SKR v1.4 / v1.4 Turbo | LPC1768 / LPC1769, respectivamente | USB nativo |
| BTT SKR Pico v1.0 | RP2040 | USB nativo |
| Creality v4.2.7 | STM32F103 | Ponte serial USB, USART1 da MCU |
| MKS Robin Nano V3 | STM32F407 | USB nativo |

São fluxos implementados em software, **não uma lista de impressoras certificadas fisicamente**.
Revisão da placa, MCU, fiação, bootloader e método de instalação devem corresponder ao alvo escolhido.
Outras entradas podem ser provisórias, somente de configuração ou somente de preparação; encontrar um perfil Klipper não comprova suporte completo.
Consulte o [escopo (EN)](../en/SUPPORT_SCOPE.md) e os [perfis de instalação de firmware](../../data/firmware_deployments.yaml).

<a id="estado-do-projeto"></a>

## 🧪 Estado do projeto

O KACE está em fase **anterior à 1.0**. Consulte [VERSION](../../VERSION) para a versão do código, [CHANGELOG](../../CHANGELOG.md) para alterações e [ROADMAP](ROADMAP.md) para o trabalho pendente.

- A validação física ainda está pendente; sensores, endstops, movimento e aquecimento precisam ser verificados na sua impressora.
- Múltiplos extrusores, IDEX/toolchangers e migração geral de perfis arbitrários do Klipper estão fora do escopo atual.
- A geração guiada de telas ativas ainda não dispõe de um par placa/tela qualificado; veja o [suporte a telas](DISPLAYS.md).
- Algumas alterações remotas exigem aplicação manual. O KACE cobre a instalação inicial e retomadas pendentes; não monitora edições posteriores.

<a id="documentação"></a>

## 📚 Documentação

| Para… | Leia |
| --- | --- |
| Preparar o host, instalar e executar a partir do código | [Guia de instalação (EN)](../en/INSTALLATION.md) |
| Revisar configuração, implantar, coordenar edições e recuperar | [Guia de implantação (EN)](../en/DEPLOYMENT.md) |
| Consultar limites de hardware e recursos | [Escopo (EN)](../en/SUPPORT_SCOPE.md) · [Telas](DISPLAYS.md) |
| Verificar a impressora antes de usar | [Testes de hardware (EN)](../HARDWARE_TESTING.md) |
| Arquitetura, contratos, testes e ambientes de compilação | [Guia de desenvolvimento (EN)](../DEVELOPMENT.md) |
| Versões fixadas, checksums e validação de releases | [Guia de releases (EN)](../RELEASE.md) |
| Trabalho planejado e alterações recentes | [Roadmap](ROADMAP.md) · [Changelog](../../CHANGELOG.md) |

<a id="desenvolvimento-e-contribuições"></a>

## 🛠️ Desenvolvimento e contribuições

Contribuições com relatos de bugs, melhorias de documentação e suporte de hardware revisado são bem-vindas.
Comece pelo [guia de desenvolvimento (EN)](../DEVELOPMENT.md) para conhecer o código, preparar o ambiente e executar os testes relevantes.
Ao relatar um bug, inclua revisão do KACE, ambiente do host, placa/MCU exatas e passos de reprodução, sem credenciais.

Siga o [código de conduta (EN)](../../CODE_OF_CONDUCT.md). Relate vulnerabilidades conforme a [política de segurança (EN)](../../SECURITY.md).

<a id="comunidade-e-agradecimentos"></a>

## ❤️ Comunidade e agradecimentos

**Um agradecimento especial ao projeto Klipper e à sua comunidade** pelo firmware, exemplos de configuração, documentação e conhecimento compartilhado que tornam o KACE possível.

| Projeto | Sua relação com o KACE |
| --- | --- |
| [<img src="https://www.klipper3d.org/img/klipper.svg" width="24" height="24" alt="">&nbsp;Klipper](https://www.klipper3d.org/) | Firmware e sistema de configuração para o qual o KACE trabalha; perfis revisados e código upstream sustentam a geração e compilação MCU. |
| [<img src="https://moonraker.readthedocs.io/en/latest/assets/images/favicon.png" width="24" height="24" alt="">&nbsp;Moonraker](https://moonraker.readthedocs.io/en/latest/) | API do host usada para acessar configurações, ativar alterações e verificar o estado da impressora/firmware. |
| [<img src="https://docs.mainsail.xyz/assets/logo.svg" width="24" height="24" alt="">&nbsp;Mainsail](https://docs.mainsail.xyz/) e<br>[<img src="https://docs.mainsail.xyz/assets/logo.svg" width="24" height="24" alt="">&nbsp;MainsailOS](https://docs.mainsail.xyz/mainsailos/) | Interface oferecida pelo bootstrap e base de imagem pré-configurada utilizada pelo Studio. |
| [<img src="https://raw.githubusercontent.com/fluidd-core/fluidd/7a75e4857282a24d733540ebf07cf6b1bc7717e9/public/img/icons/favicon-32x32.png" width="24" height="24" alt="">&nbsp;Fluidd](https://docs.fluidd.xyz/) | Interface alternativa instalada pelo bootstrap quando selecionada, incluindo sua configuração cliente. |
| [<img src="https://downloads.raspberrypi.com/raspios_armhf/Raspberry_Pi_OS_(32-bit).png" width="24" height="24" alt="">&nbsp;Raspberry&nbsp;Pi](https://www.raspberrypi.com/software/) | Ecossistema do host, opções de imagem Raspberry Pi OS e Imager para preparação manual. |
| [<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/mainsail-crew/crowsnest/436042452f564f3d737e3b980a213f849a8a0562/.github/crowsnest-logo-darkmode.png"><img src="https://raw.githubusercontent.com/mainsail-crew/crowsnest/436042452f564f3d737e3b980a213f849a8a0562/.github/crowsnest-logo-lightmode.png" width="24" height="24" alt=""></picture>&nbsp;Crowsnest](https://docs.mainsail.xyz/crowsnest/) | Streaming opcional de câmera instalado pelo bootstrap. |

Relate bugs e sugira melhorias pelas [issues do KACE](https://github.com/3D-uy/kace/issues).

**O KACE é um projeto independente e não é oficialmente afiliado nem endossado pelo Klipper ou pelos demais projetos mencionados aqui.**

<a id="licença"></a>

## 📜 Licença

O KACE é open source sob a [GNU GPL v3](../../LICENSE).

Correções no código-fonte: redirecionamentos do Moonraker são rejeitados. Consulte os [contratos de desenvolvimento](../DEVELOPMENT.md) para operações remotas e limites de validação. O candidato para download não muda até preparar uma nova release.

## Diagnóstico de reinicializações

Novas execuções do bootstrap configuram um diário persistente do Linux com orçamento de 64 MiB, retenção de sete dias e sincronização a cada 30 segundos. Após uma inicialização interrompida, use `journalctl -b -1`; registros não sincronizados antes de um travamento ou corte podem ser perdidos. Isso não diagnostica nem corrige a causa de um travamento do host.

Atualização no código-fonte: no host da impressora, escolha Moonraker para instalar e verificar a configuração, inclusive na primeira instalação sem printer.cfg ativo. Exportar para uma pasta não ativa o Klipper. SSH opcional só é oferecido se sua dependência estiver disponível; o KACE nunca a instala durante a execução.

A geração e retomada da configuração independente pedem confirmação da área imprimível exata do arquivo gerado e do curso configurado, inclusive com checkpoints antigos. Esta revisão não edita o checkpoint nem os arquivos congelados de recuperação; para alterar a geometria, cancelar e usar outro fluxo de geração revisado. O tamanho físico da mesa continua desconhecido. Essas alterações no código ainda exigem qualificação do candidato.
