# AGENTS.md — TV Bela (fork português do tvOS Launcher)

Regras para qualquer agente ou pessoa que trabalhe neste repo. O upstream é
`techgenius1/tvOS-Launcher`; o fork vive em `braindeadpt/tvOS-LauncherTuga`.
**Nunca** abras PRs nem pushes contra o upstream — usa sempre `--repo braindeadpt/tvOS-LauncherTuga`.

## Cortes permanentes da versão portuguesa

Decisão do dono (2025-12-19), sem exceções: as funcionalidades seguintes foram **removidas**
da versão portuguesa e **nunca podem voltar a ficar ativas** — nem por omissão, nem opcionais,
nem sequer presentes no código:

- **críquete** (widget, resultados ESPN cricket);
- **horas de oração** (widget, api.aladhan.com, métodos de cálculo, Diyanet);
- **versículo bíblico** (widget, bible.com);
- **fontes turcas** (beyazperde.com e conteúdo específico da Turquia em geral).

Motivo: a versão portuguesa é adaptada à realidade portuguesa — notícias de Portugal
(RTP / Notícias ao Minuto / CNN Portugal), futebol de Portugal, filmes e séries mais vistos
em Portugal (JustWatch `country=PT`), meteorologia com Lisboa por omissão. Ninguém aqui
quer críquete nem orações para nada.

**Ao fundir futuras versões do upstream**, estas funcionalidades voltam dentro do código
do merge: é preciso excisá-las outra vez no merge, não basta desligá-las por omissão.

A proteção é automática: `tools/check_portugal_cuts.py` corre no CI antes do build e
**falha** se algum destes identificadores reaparecer em `src/`. Se o check falhar depois
de um merge, o merge está incompleto — não é o check que está mal.

## pt-PT formal

A versão portuguesa usa sempre «você» (nunca «tu»). `tools/check_pt_formal.py` corre no CI
e falha com tratamento por «tu» em `values-pt`/`values-pt-rBR` (exceções documentadas no
próprio script, só por chave, cada uma com comentário a dizer porquê).

## Build e verificação

- Build: `bash build.sh` (Windows: Git Bash; precisa do SDK em `C:\Users\<user>\Android\Sdk`).
- Antes de commitar: `python tools/check_pt_formal.py` e `python tools/check_portugal_cuts.py` verdes.
- A chave debug de testes em dispositivos da família é a do checkout principal
  (`Documents/tvOS-LauncherTuga/debug.keystore`), não a dos worktrees — as boxes da família
  foram assinadas com ela e atualizações exigem a mesma assinatura.
- A chave de release nunca entra no repo nem é lida por agentes (ver `docs/release.md`).
