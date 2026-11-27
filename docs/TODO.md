# TODO — Coffee CLI

## Human

- [ ] [H][HIGH] Definir framework CLI (Click/Typer/Rich/Custom) → `docs/research/cli-framework-comparison.md`
- [ ] [H][HIGH] Definir contrato de Plugin (interface mínima, metadata, descoberta) → ADR 006
- [ ] [H][HIGH] Definir protocolo Python ↔ C++ (JSON/stdin-stdout? gRPC?) → ADR 004
- [ ] [H][HIGH] Definir formato de configuração (TOML/YAML/Python) → ADR 007
- [ ] [H][MEDIUM] Definir esquema completo Tasks/Projects
- [ ] [H][MEDIUM] Decidir nome definitivo da pasta/engine C++ (`engine/`, `native/`, `core/`)
- [ ] [H][MEDIUM] Validar arquitetura plugin-oriented
- [ ] [H][LOW] Decidir sobre offline mode/sync no V1
- [ ] [H][LOW] Definir formato de Context Pack
- [ ] [H][HIGH] Decidir entrypoint do pyproject: `coffee = "coffee.cli.main:main"` aponta para módulo inexistente (`src/coffee/cli/` não existe). Alvo provável `coffee.main:main`, mas `main` é coroutine decorada por `@CoffeeApplicationRuntime` e `Start()` hoje contém placeholder `print("coffe")` — comportamento do entrypoint é decisão do DEV. **Status 2026-10-01:** pacote instalado via `pip install -e .` no `.venv` (`import coffee` resolve); o script `coffee.exe` existe mas falha com `ModuleNotFoundError: coffee.cli.main`
- [x] [H][MEDIUM] ~~Decidir renomeação de estrutura inconsistente: `CoffeAplicationRuntime.py`, `contener/`, `componets/`, `exepiton/`, `Services/` (maiúsculo)~~ — **EXECUTADO em 2026-09-28 por instrução explícita do DEV** (rename completo + identificadores, validado: compileall OK, 13/15 imports, zero typos em `src/`); tabela completa em `docs/doc.md` §16.10
- [x] [H][HIGH] TASK-031: Decidir escopo das interfaces DIP — quais classes além de `CoffeeApplicationRuntime` ganham interface; estilo (ABC vs Protocol — hoje só ABC existe); localização (`core/domain/interface/` vs colocalizado junto da impl, padrão `CoffeeRegistry`/`DefaultCoffeeRegistry`). DoD: DEV confirma lista + estilo + local — **CUMPRIDO** (DEV: 1ª leva = Runtime + Container + Registry completo; estilo ABC; novas em `core/domain/interface/`; Registry completado in-place, colocalizado)
- [x] [H][HIGH] TASK-032: Validar coerência das interfaces propostas com as implementações concretas (membros derivados do código real, nada inventado) antes da aplicação em massa — o DEV pediu explicitamente para ser consultado. DoD: DEV aprova membros de cada interface — **CUMPRIDO** (DEV aprovou tabela completa de membros; anotações com tipos de interface somente nas ABCs, concretas mantêm tipos concretos)
- [x] [H][HIGH] TASK-033: (DECISION) Mecanismo de registro do `@Component` no import-time + escopo de instanciação do registry — **DECISÃO 2026-11-19 (DEV): (A)** fila pendente nos próprios decorators (`Component.py`/`Module.py`, sem módulo global `registry.py`) com flush idempotente (checa `contains`/`getModule`) chamado por `CoffeeApplicationRuntime.init()` e `getRegistry()`; **e SIM** migrar `CoffeeRegistry`/`DefaultCoffeeRegistry` de classmethods → métodos de instância (estado passa a viver na instância carregada pelo Runtime; muda a ABC do ADR 006 — espelhar no ADR/TASK-038). DoD cumprido: mecanismo escolhido + escopo definido; TASK-034/039 desbloqueadas
- [ ] [H][HIGH] Decidir sobre o **gap `resetApp` na rota assíncrona/factory** do decorator (U-001): `finally` da rota async só chama `stop()` (Runtime:92-93) e a factory-form seta token no decorate sem reset → ContextVar leak → **boot exit 1 desde `628e772`**. É bug (corrigir: `resetApp(token)` no `finally` das duas rotas) ou intenção ("contexto vivo" até o fim do processo)? — `doc.md` §4.3/§17.10, `runtime.md` §5.4
- [ ] [H][HIGH] Decidir se o **ContextVar (`CoffeeApplicationContext`) é mecanismo oficial** de entrega de contexto e formalizá-lo (ADR ex. 008) — hoje commitado e em uso (`628e772`) mas sem ADR/spec (U-002); relacionado ao conflito **C-002**: ADR 007 (constructor injection) × código usa service-locator contextual — `doc.md` §17.11
- [ ] [H][MEDIUM] Decidir estratégia de venv/plataforma — o `.venv` atual é um venv **Windows** (2026-09-28: `Scripts/`, `coffee.exe`, sem `bin/`) e o DEV trabalha em **WSL/bash**, onde ele não ativa. **PROPOSAL registrada (TASK-200):** manter dual (`.venv` Windows + `.venv-linux` no WSL, caminho não-destrutivo) ou consolidar em uma única plataforma. **PROPOSAL ≠ DECISION** — se a decisão for outra, ajustar TASK-200/202
- [ ] [H][LOW] Definir ferramenta de gerenciamento de pacotes do projeto — status quo: pip + setuptools (sem lockfile). Alternativa: uv/poetry com lockfile. **PROPOSAL:** permanecer pip+setuptools no V1 e revisar quando houver CI (TASK-005)

## Agent

- [x] [A][MECHANICAL] Criar estrutura de docs (ai/, specs/, decisions/, research/, diagrams/)
- [x] [A][MECHANICAL] Criar `docs/ai/STATE.md` atualizado
- [x] [A][MECHANICAL] Criar `docs/doc.md` — documentação técnica consolidada
- [x] [A][MECHANICAL] Mover `docs/coffee-application-runtime.md` para `docs/architecture/runtime.md`
- [x] [A][MECHANICAL] Criar ADRs em `docs/decisions/` para decisões chave
  - [x] ADR 001: Runtime lifecycle boundary
  - [x] ADR 002: Plugin-oriented architecture (PROPOSAL)
  - [x] ADR 003: Python as CLI V1 language
  - [x] ADR 004: C++ engine isolation + protocol (PROPOSAL)
  - [x] ADR 005: Coffee Server as central API
- [x] [A][MECHANICAL] Criar spec inicial `docs/specs/coffee-cli-v1.md`
- [x] [A][MECHANICAL] Criar diagramas em `docs/diagrams/architecture.mmd`
- [x] [A][MECHANICAL] Criar research placeholder `docs/research/cli-framework-comparison.md`
- [ ] [A][MECHANICAL] Documentar domain models (Task, Project, Repository, Machine, Context) — parcialmente em spec
- [ ] [A][MECHANICAL] Mapear código atual para doc (gaps conceito vs implementação) — em `docs/doc.md` §17
- [x] [A][MECHANICAL] Saneamento de imports/IntelliSense (TASK-001..004)
  - [x] TASK-001: Criar `__init__.py` em 10 pacotes sem eles (`modules/`, `core/data/`, `core/runtime/`, `core/runtime/componets/`, `componets/base/`, `contener/`, `core/Services/`, `Services/module/`, `domain/exepiton/`, `domain/interface/`) — setuptools `packages.find` não os empacotava e o Pylance perdia a resolução de classe (`Expected class but received "SystemModule"`)
  - [x] TASK-002: Corrigir `IndentationError` + `TypeVar T` não definido em `core/runtime/componets/base/CoffeeRegistry.py`
  - [x] TASK-003: Declarar `dependencies = ["platformdirs"]` no `pyproject.toml` (usado em `core/data/Config.py`)
  - [x] TASK-004: Validação — `compileall -f` OK, 33/33 módulos importam, `pip install -e .` OK
  - [ ] TASK-005: CI/validação contínua — adicionar check de `python -m compileall src` ao workflow (quando houver CI)

- [x] [A][HIGH] TASK-100: Trocar tipos `SystemModule` → `CoffeeComponent` em `core/runtime/components/Component.py` (import, `TypeVar bound=`, assinatura; remover `TypeVar` morto + import `typing`) — `SystemModule` é contrato de módulos externos (`modules/`), não de componentes. DoD: grep `SystemModule` em `Component.py` = 0; `compileall` OK — **CUMPRIDO** (ver `doc.md` §16.11)
- [x] [A][HIGH] TASK-101: Remover dead code `T = TypeVar("T", bound=SystemModule)` + import `SystemModule` + `abstractmethod` unused em `components/base/CoffeeRegistry.py`. DoD: arquivo sem `SystemModule`; `compileall` OK — **CUMPRIDO**
- [x] [A][MEDIUM] TASK-102: Validar código pós-TASK-100/101 — `python -m compileall -f src` + import por módulo. DoD: exit 0; falhas apenas `CLI`/`ModuleManager` (bug `@Component` pré-existente, sem regressão) — **CUMPRIDO** (33/35 OK)
- [x] [A][MEDIUM] TASK-103: Ajustar documentação — `docs/doc.md` (front matter 0.3.1, §4.5 snippet/anomalias, §16.2, novo §16.11, Apêndice A, CONFLICT do report global inexistente) + finding L53. DoD: grep `Component(component: SystemModule)` = 0 fora de contexto histórico — **CUMPRIDO**
- [x] [A][MEDIUM] TASK-104: Ajustar caches — `.agents/state.json` (transição operacional) + `.agents/protocol/tasks/temp/docs-main-technical-context.md` (banner STALE apontando §16.10/§16.11). DoD: caches não contradizem o código novo — **CUMPRIDO**

- [x] [A][MED] TASK-026: Validar estado WIP vs HEAD para definição da versão de referência (import-check: HEAD `206f180` = 10/10 OK vs WIP = 13/18 FAIL por `CoffeeComponent.py:8` — `container = None | None`). DoD: versão de referência decidida + justificativa registrada — **CUMPRIDO** (DEV escolheu corrigir WIP; fix mínimo `Any | None = None` em `CoffeeComponent.py:8`; pós-fix 38/38 → 40/40 imports OK)
- [x] [A][MED] TASK-027: Criar interface `ApplicationRuntime` (ABC, padrão do projeto) seguindo padrão `SystemModule.py` e fazer `CoffeeApplicationRuntime` implementá-la — **somente interface + herança, zero mudança de lógica**. DoD: classe declara herança; diff contém só interface/herança; imports OK — **CUMPRIDO** (`core/domain/interface/ApplicationRuntime.py`; 6 membros: `__init__/init/getContainer/setConfig/stop/__call__`)
- [x] [A][MED] TASK-028: Avaliar demais candidatas a interface (`CoffeeApplicationContainer`, `RuntimeCLI`, `Config`, `ModuleManager`, `Host`, `tool`, completar `CoffeeRegistry` com `@abstractmethod`) — documentar membros derivados do código real e classificar: agora / futuro (ADR 007) / desnecessária. DoD: tabela decidida por candidata, sem membros inventados — **CUMPRIDO** (DEV definiu 1ª leva = ApplicationRuntime + ApplicationContainer + CoffeeRegistry completo; `Config`/`ModuleManager`/`Host`/`tool`/`RuntimeCLI` postergadas)
- [x] [A][MED] TASK-029: Após aprovação do DEV (TASK-031/032), criar interfaces restantes aprovadas + declaração de implementação nas classes concretas, sem alterar lógica/wiring/container. DoD: imports OK; zero mudança de comportamento — **CUMPRIDO** (`ApplicationContainer` + `CoffeeApplicationContainer` herda; `CoffeeRegistry` completado com 6 `@abstractmethod` + `DefaultCoffeeRegistry` já herdava; smoke test: `issubclass` OK, todas as classes instanciáveis, `__abstractmethods__` vazio)
- [x] [A][MED] TASK-030: Registrar alinhamento com ADR 007 (composition root injection) — criação de interfaces é extensão natural ou divergência. DoD: nota no TODO.md — **CUMPRIDO**: criação de interfaces **alinha-se** à direção DIP da ADR 007 (Opção C ACCEPTED) — a ADR decide *onde* a injeção acontece (composition root), as interfaces habilitam *substituições* futuras; nenhuma mudança de wiring foi feita. **PROPOSAL futuro (não decidido):** usar as interfaces nas anotações do Runtime (`_container: ApplicationContainer`) e ligar o ctor injection do ModuleManager da ADR 007

- [x] [A][HIGH] TASK-035 (AGENT) Expor o registry via Runtime: criar `getRegistry()` em `CoffeeApplicationRuntime` (retorna `_registry` criado no `init()`, `RuntimeError` se None) anotado com a abstração `CoffeeRegistry`; limpar imports mortos do arquivo (`encodings.punycode.selective_find`, `re`, `selectors.SelectorKey` — não usados). ⚠️ Arquivo tem WIP unstaged do DEV — preservar. — **CUMPRIDO 2026-11-19**: `getRegistry()` (instância, com flush idempotente) + WIP do DEV preservado; `compileall` OK
  - Learning Value: LOW · Agent Suitability: PREFERRED
  - Scope: apenas `src/coffee/core/runtime/CoffeeApplicationRuntime.py`
  - Depends on: None (paralela)
  - Done when: `getRegistry()` existe e tipa para `CoffeeRegistry`; `python -m compileall -f src` OK; diff não remove o WIP do DEV (remoção do import `registry` mantida)
- [x] [A][HIGH] TASK-036 (AGENT) DIP no Container: remover `from coffee.core.container.register.DefaultCoffeeRegistry import DefaultCoffeeRegistry` e a chamada concreta `DefaultCoffeeRegistry.get(component)` em `CoffeeApplicationContainer.get()`; receber a abstração `CoffeeRegistry` via ctor (injection montada em `Runtime.init()`, alinhada à direção de composition root da ADR 007 — alternativa via `CoffeeApplicationContext` = PROPOSAL). — **CUMPRIDO 2026-11-19**: ctor `(config, registry)` (ABC `ApplicationContainer` atualizada com anotação `TYPE_CHECKING`, sem ciclo de import); concreta `DefaultCoffeeRegistry` referencia só o composition root (Runtime.init); import morto `Host` removido do Container; smoke `container.get(ModuleManager)` OK
  - Learning Value: MEDIUM (exemplo prático de DIP) · Agent Suitability: ALLOWED
  - Scope: `src/coffee/core/container/CoffeeApplicationContainer.py` + chamada de wiring em `CoffeeApplicationRuntime.init()`
  - Depends on: TASK-035
  - Done when: container não referencia `DefaultCoffeeRegistry` em lugar nenhum; `container.get(T)` continua resolvendo `registry.get(T)` → `T()`; `compileall` OK
- [x] [A][HIGH] TASK-034 (AGENT) Decorators: remover os imports de singleton quebrados — `Component.py:3` (`coffee.core.container.register.registry`, módulo apagado pelo DEV) e `Module.py:4` (`coffee.core.container.registry`, path nunca existente) — e trocar `registry.register(component)`/`registry.packageRegister(module)` pela fila pendente + flush (mecanismo A da TASK-033). — **CUMPRIDO 2026-11-19**: `_pending` + `flushPendingComponents`/`flushPendingModules` nos decorators; grep `register.registry|container.registry` em `src/` = 0; 40/40 módulos importam (baseline 33/35)
  - Learning Value: MEDIUM · Agent Suitability: ALLOWED (decisão tomada na TASK-033)
  - Scope: `src/coffee/core/components/decorators/Component.py` + `src/coffee/core/components/decorators/Module.py`
  - Depends on: TASK-033 (DECIDIDO) + TASK-035 + TASK-039
  - Forbidden: recriar `register/registry.py`/`container/registry.py` ou qualquer singleton global novo
  - Done when: zero referências a `...register.registry`/`container.registry` em `src/`; `python -c "from coffee.core.services.module.ModuleManager import ModuleManager"` OK; registro preservado (classe entra no registry via flush)
- [x] [A][HIGH] TASK-039 (AGENT) Migrar registry para instância (decisão TASK-033): `CoffeeRegistry` (ABC) — remover `@classmethod` dos 6 abstractmethods; `DefaultCoffeeRegistry` — métodos de instância + `dependencies`/`systemModules` movidos de atributos de classe para `__init__` (estado por instância). — **CUMPRIDO 2026-11-19**: zero `@classmethod`/`cls` nos dois arquivos; callers atualizados (Container/Runtime/decorators); smoke idempotente (2º `init()` → `all()` = 2, sem duplicatas)
  - Learning Value: MEDIUM · Agent Suitability: ALLOWED (decisão tomada na TASK-033)
  - Scope: `src/coffee/core/container/register/CoffeeRegistry.py` + `DefaultCoffeeRegistry.py` + callers (Container, Runtime, decorators — resolvido nas tasks 034/035/036)
  - Depends on: None (paralela com TASK-035)
  - Done when: zero `@classmethod`/`cls` nos dois arquivos; `compileall` OK; callers atualizados

## Shared

- [x] [S][REVIEW] TASK-037 (AGENT executa / DEV valida) Validação pós-implementação: `python -m compileall -f src` + import check módulo a módulo (foco: `Component`, `ModuleManager`, `CLI`, `main` — falham hoje). — **EXECUTADO 2026-11-19**: `compileall` exit 0; **40/40** módulos importam (baseline 33/35); smoke: fila=2 → flush registra `ModuleManager`+`RuntimeCLI` → `container.get()` instancia → 2º `init()` sem duplicatas → `@Module` registra `SSHModule`. Revisão final do DEV via resumo
  - Depends on: TASK-034, TASK-035, TASK-036
  - Done when: `compileall` exit 0; 0 falhas de import em `src/` (baseline TASK-102: 33/35, CLI/ModuleManager quebrados por `@Component`)
- [ ] [S][REVIEW] TASK-038 (AGENT via doc-writer / DEV revisa) Sincronizar docs com o novo fluxo: `docs/architecture/components-aop.md` §4 e §5.1 (citam singleton em `container/registry.py` — arquivo apagado; paths `container/register/`), **ADR 006** (classmethods → instância decidido na TASK-033), `docs/doc.md` §17.x, espelho `.agents/specs/coffee-components-aop.md`.
  - Depends on: TASK-034, TASK-035, TASK-036
  - Done when: nenhuma doc referencia `registry.py` como arquivo existente; fluxo documentado = Runtime → `getRegistry()` → Container/Decorator
- [ ] [S][REVIEW] Revisar CoffeeApplicationRuntime: decorator, typo getContener, try/finally
- [ ] [S][REVIEW] Validar separação Runtime/Container/Config/Services
- [ ] [S][REVIEW] Confirmar que ModuleManager NÃO deve ter @CoffeeApplicationRuntime
- [ ] [S][REVIEW] Definir estrutura de pastas do CLI (plugins, domain, core, engine)
- [ ] [S][REVIEW] OUT-OF-SCOPE FINDING: `@Component` em `ModuleManager` (e `RuntimeCLI`) — defeito histórico de `packageRegister`/`.id`. **Status 2026-10-01:** o código passou a importar OK — `c60908d` trocou `Component.py` para `registry.register(component)` e o registry (reescrito) não exige mais `.id`; `@Module` continua em `packageRegister` (sem `.id` também). ⚠️ **DRIFT:** a DECISION registrada (DEV, 2026-09-29) dizia **MANTER `packageRegister`** no decorator — o código diverge da decisão (`doc.md` §17.9). **Ação DEV:** confirmar se `register()` em `@Component` é o comportamento oficial (e atualizar a DECISION) ou reverter. Enquanto isso, defeito segue registrado
- [ ] [S][REVIEW] OUT-OF-SCOPE FINDING: `main.py` — `Start()` tinha `tool.menu()` inexistente (**DEV substituiu por placeholder `print("coffe")` em 2026-10-01**); `tool.verify_modules()` é `async` e agora roda via `asyncio.create_task(...)` **sem aguardar o resultado** (substituiu a chamada direta sem `await`); arquivo em edição ativa pelo DEV
- [ ] [S][REVIEW] OUT-OF-SCOPE FINDING: diretórios vazios sem código (`core/domain/models/`, `modules/ssh/Adpiter/`, `modules/ssh/models/`, `modules/ssh/Services/`) — decidir se viram pacotes ou são removidos
- [ ] [S][REVIEW] Boot **exit 1** desde `628e772` (leak `resetApp` rota async → `Start()` → `RuntimeError: CoffeeApplicationRuntime is not initialized`) — verificado por execução 2026-10-03; corrigir exige decisão [H] (U-001 acima); docs já sincronizadas (`doc.md` §4.1/§6.2/§17.10)
- [ ] [S][REVIEW] Revisar frente de gestão de pacotes (TASK-200..202) com o DEV — confirmar que os comandos documentados no README batem com o fluxo real de trabalho (WSL e/ou Windows) e alinhar a decisão [H] de estratégia de venv/plataforma antes de qualquer consolidação de ambiente

## Blocked

- [ ] [H][BLOCKED] Implementação CLI V1 aguarda decisões de framework, plugins, config
- [ ] [H][BLOCKED] Engine C++ aguarda protocolo e responsabilidade concreta
- [ ] [H][BLOCKED] Coffee Server V2 aguarda especificação de API e Task Manager

## Completed

- [x] [A] Estrutura de docs criada (ai/, specs/, decisions/, research/, diagrams/)
- [x] [A] STATE.md atualizado
- [x] [A] Documentação técnica consolidada (doc.md)
- [x] [A] Runtime architecture documentada (architecture/runtime.md)
- [x] [A] ADRs criadas para 5 decisões chave
- [x] [A] Spec inicial Coffee CLI V1 (specs/coffee-cli-v1.md)
- [x] [A] Diagramas de arquitetura (diagrams/architecture.mmd)
- [x] [A] Research CLI framework iniciado
- [x] [H] CoffeeApplicationRuntime conceituado e documentado
- [x] [H] Decisões macro do ecossistema registradas
- [x] [H] Python como CLI V1, C++ como engine nativa isolada
- [x] [A] `__init__.py` criados em todos os pacotes com código (10 pacotes)
- [x] [A] `CoffeeRegistry.py` indentação/TypeVar corrigidos
- [x] [A] `platformdirs` declarado no pyproject; pacote instalado via `pip install -e .`
- [x] [A] Saneamento de imports (2026-10-01) — 5 instâncias `import-cleaner` (core-kernel, runtime/container, modules, shared/entry, grafo global) + verificação final: 61/61 imports resolvem, 0 paths históricos em `src/`, 0 imports relativos, 0 ciclos (DAG), 0 violações core→modules, `compileall` exit 0, 14/14 módulos importam; 1 fix (`abstractmethod` removido de `core/components/CoffeeComponent.py`); relatório global do explorer gerado (`.agents/protocol/docs/codebase-explorer.json`, `b9b15a8`); docs sincronizadas (doc.md 0.3.2, runtime.md, components-aop.md, `.agents/specs/coffee-components-aop.md`)
- [x] [A] `pip install -e .` no `.venv` (2026-10-01) — `coffee-cli 0.1.0` instalado; `import coffee` resolve de qualquer diretório; `platformdirs` 4.12.1 OK; script `coffee.exe` criado (entrypoint quebrado permanece — item [H]:14)
- [x] [A] Consolidação arquitetural Runtime + Application Context + DI + Components (2026-10-03) — `codebase-explorer` (report `628e772` + task context) → `runtime.md` §5.3/§5.4 + §13–§17, `doc.md` v0.3.3 (§4.1/§4.3/§4.10/§6.2/§17.10-12/§18.1), `components-aop.md` §5.1–§5.5, espelho `.agents/specs`, invariantes em `AGENTS.md`, `STATE.md`/`state.json` sincronizados; boot re-verificado (exit 1); sem alteração de comportamento em `src/`
