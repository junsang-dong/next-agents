# 🤖 Awesome Agents

Awesome Agents는 AI 에이전트를 구축하기 위한 오픈소스 도구와 제품을 엄선한 목록입니다.

> 🆕 **추천:** [ClaudeClaw](https://github.com/sbusso/claudeclaw) — Claude Code 플러그인으로 동작하는 지속형 에이전트 오케스트레이터. 멀티채널 라우팅(Slack, WhatsApp, Telegram), OS 수준 샌드박스 격리, 조합 가능한 확장 시스템. [자세히 보기 →](https://github.com/sbusso/claudeclaw)

## 목차

- [🤖 Awesome Agents](#-awesome-agents)
  - [목차](#목차)
  - [프레임워크](#프레임워크)
  - [테스트 및 평가](#테스트-및-평가)
  - [소프트웨어 개발](#소프트웨어-개발)
  - [리서치](#리서치)
  - [대화형 / 범용 에이전트](#대화형--범용-에이전트)
  - [게임 / 시뮬레이션](#게임--시뮬레이션)
  - [지식 관리](#지식-관리)
  - [자동화](#자동화)
    - [브라우저](#브라우저)
    - [멀티모달](#멀티모달)

## 프레임워크

- [OpenClaw](https://github.com/openclaw/openclaw): LLM을 지속적이고 선제적인 개인 AI 에이전트로 전환하는 오픈소스 AI 에이전트 프레임워크. 멀티채널 메시징(Signal, Telegram, Discord, WhatsApp), cron 스케줄링, 메모리 시스템, MCP 통합, 스킬 플러그인, 서브 에이전트 생성, 브라우저 자동화 지원. ![GitHub Repo stars](https://img.shields.io/github/stars/openclaw/openclaw?style=social)
- [Hermes Agent](https://github.com/nousresearch/hermes-agent): 사용자와 함께 성장하는 에이전트
- [llama-agentic-system](https://github.com/meta-llama/llama-agentic-system): Llama Stack API의 에이전틱 컴포넌트 ![GitHub Repo stars](https://img.shields.io/github/stars/meta-llama/llama-agentic-system?style=social)
- [Transformers Agents](https://huggingface.co/docs/transformers/transformers_agents): Transformers 위에 자연어 API를 제공
- [LlamaIndex](https://github.com/jerryjliu/llama_index): LLM과 외부 데이터를 연결하는 중앙 인터페이스 제공 ![GitHub Repo stars](https://img.shields.io/github/stars/jerryjliu/llama_index?style=social)
- [LangChain](https://github.com/hwchase17/langchain): 오리지널 🐍 ![GitHub Repo stars](https://img.shields.io/github/stars/hwchase17/langchain?style=social)
- [Botpress](https://github.com/botpress/botpress): 챗봇 구축을 위한 기본 구성 요소 ![GitHub Repo stars](https://img.shields.io/github/stars/botpress/botpress?style=social)
- [Haystack](https://github.com/deepset-ai/haystack): Transformer 모델과 LLM을 사용해 데이터와 상호작용하는 NLP 프레임워크 ![GitHub Repo stars](https://img.shields.io/github/stars/deepset-ai/haystack?style=social)
- [Semantic Kernel](https://github.com/microsoft/semantic-kernel): 최신 LLM 기술을 앱에 빠르고 쉽게 통합하는 Microsoft C# SDK ![GitHub Repo stars](https://img.shields.io/github/stars/microsoft/semantic-kernel?style=social)
- [Agent-LLM](https://github.com/Josh-XT/Agent-LLM): 인공지능 자동화 플랫폼 ![GitHub Repo stars](https://img.shields.io/github/stars/Josh-XT/Agent-LLM?style=social)
- [LLM Agents](https://github.com/mpaepper/llm_agents): LLM이 제어하는 에이전트 구축 ![GitHub Repo stars](https://img.shields.io/github/stars/mpaepper/llm_agents?style=social)
- [e2b](https://github.com/e2b-dev/e2b): 가상 개발자 에이전트를 구축하고 배포하는 오픈소스 플랫폼
- [Dust](https://github.com/dust-tt/dust): 대규모 언어 모델 앱 설계 및 배포 ![GitHub Repo stars](https://img.shields.io/github/stars/dust-tt/dust?style=social)
- [MetaGPT](https://github.com/geekan/MetaGPT): 멀티 에이전트 메타 프로그래밍 프레임워크: 한 줄의 요구사항을 입력하면 PRD, 설계, 작업, 저장소, CI를 반환 ![GitHub Repo stars](https://img.shields.io/github/stars/geekan/MetaGPT?style=social)
- [Lagent](https://github.com/InternLM/lagent): LLM 기반 에이전트 구축을 위한 경량 프레임워크 ![GitHub Repo stars](https://img.shields.io/github/stars/InternLM/lagent?style=social)
- [Autogen](https://github.com/microsoft/autogen): 차세대 대규모 언어 모델 애플리케이션 지원 ![GitHub Repo stars](https://img.shields.io/github/stars/microsoft/autogen?style=social)
- [AG2](https://github.com/ag2ai/ag2): AG2(AutoGen 제작자)는 AI 에이전트를 구축하고 여러 에이전트가 협력해 작업을 해결하도록 돕는 오픈소스 프로그래밍 프레임워크 ![GitHub Repo stars](https://img.shields.io/github/stars/ag2ai/ag2?style=social)
- [AgentVerse](https://github.com/openbmb/agentverse): LLM을 위한 맞춤형 멀티 에이전트 환경 구축 과정을 단순화하는 유연한 프레임워크 ![GitHub Repo stars](https://img.shields.io/github/stars/openbmb/agentverse?style=social)
- [Maestro](https://github.com/Doriandarko/maestro): Claude Opus가 서브 에이전트를 지능적으로 오케스트레이션하는 프레임워크 ![GitHub Repo stars](https://img.shields.io/github/stars/Doriandarko/maestro?style=social)
- [AgentScope](https://github.com/modelscope/agentscope): LLM 기반 멀티 에이전트 애플리케이션을 더 쉽게 구축 ![GitHub Repo stars](https://img.shields.io/github/stars/modelscope/agentscope?style=social)
- [CrewAI](https://github.com/joaomdmoura/crewai): 역할 기반 자율 AI 에이전트를 오케스트레이션하는 최첨단 프레임워크 ![GitHub Repo stars](https://img.shields.io/github/stars/joaomdmoura/crewai?style=social)
- [Swarm](https://github.com/openai/swarm): OpenAI의 인체공학적이고 경량화된 멀티 에이전트 오케스트레이션 탐구용 교육 프레임워크 ![GitHub Repo stars](https://img.shields.io/github/stars/openai/swarm?style=social)
- [agency-swarm](https://github.com/VRSEN/agency-swarm): 최신 OpenAI Assistants API 위에 구축된 안정적인 에이전트 프레임워크 ![GitHub Repo stars](https://img.shields.io/github/stars/VRSEN/agency-swarm?style=social)
- [Upsonic](https://github.com/upsonic/upsonic): MCP를 지원하는 안정적인 에이전트 프레임워크 ![GitHub Repo stars](https://img.shields.io/github/stars/upsonic/upsonic?style=social)
- [Mastra](https://github.com/mastra-ai/mastra): AI 애플리케이션과 기능을 빠르게 구축하는 의견이 반영된 TypeScript 프레임워크 ![GitHub Repo stars](https://img.shields.io/github/stars/mastra-ai/mastra?style=social)
- [Vectara-agentic](https://github.com/vectara/py-vectara-agentic): Vectara를 사용해 AI 어시스턴트와 에이전트를 만드는 프레임워크
- [AgentDock](https://github.com/AgentDock/AgentDock): 수많은 API와 복잡한 통합과 씨름하지 마세요. AgentDock은 프로덕션 준비가 된 AI 에이전트와 워크플로를 마찰 없이 구축, 관리, 배포할 수 있는 오픈소스 기반을 제공합니다. ![GitHub Repo stars](https://img.shields.io/github/stars/agentdock/agentdock?style=social)
- [Modus](https://github.com/hypermodeinc/modus): Go 또는 AssemblyScript(TypeScript 유사 언어)로 지능형 에이전트와 API를 구축하는 오픈소스 서버리스 프레임워크
- [Swarms Framework](https://github.com/kyegomez/swarms): 엔터프라이즈 애플리케이션을 위한 최첨단 멀티 에이전트 오케스트레이션 프레임워크 ![GitHub Repo stars](https://img.shields.io/github/stars/kyegomez/swarms?style=social)
- [Strands Agents SDK](https://github.com/strands-agents/sdk-python): 몇 줄의 코드로 AI 에이전트를 구축하는 모델 중심 접근 방식 ![GitHub Repo stars](https://img.shields.io/github/stars/strands-agents/sdk-python?style=social)
- [VoltAgent](https://github.com/VoltAgent/voltagent) - 내장 LLM 관측 가능성을 갖춘 AI 에이전트 구축용 오픈소스 TypeScript 프레임워크 ![GitHub Repo stars](https://img.shields.io/github/stars/voltagent/voltagent?style=social)
- [Agentic Context Engine](https://github.com/kayba-ai/agentic-context-engine): 실행 피드백으로 학습하는 자기 개선형 에이전트. 자체 컨텍스트를 큐레이션하는 에이전트를 위한 LangChain 통합 ![GitHub Repo stars](https://img.shields.io/github/stars/kayba-ai/agentic-context-engine?style=social)
- [Astron](https://github.com/iflytek/astron-agent): 차세대 SuperAgent 구축을 위한 엔터프라이즈급 상업 친화적 에이전틱 워크플로 플랫폼
- [Ailoy](https://github.com/brekkylab/ailoy): 어디서든 실행되는 AI 에이전트 구축을 위한 종합 프레임워크. 완전한 로컬 AI 및 WASM 지원
- [PraisonAI](https://github.com/MervinPraison/PraisonAI): 자기 성찰 기능을 갖춘 프로덕션 준비 멀티 AI 에이전트 프레임워크. 가장 빠른 에이전트 인스턴스화(3.77μs), 100개 이상 LLM 지원, MCP 통합, 워크플로, 메모리, Python 및 JavaScript SDK ![GitHub Repo stars](https://img.shields.io/github/stars/MervinPraison/PraisonAI?style=social)
- [AgentField](https://github.com/Agent-Field/agentfield): AI 백엔드를 위한 오픈소스 인프라. 오케스트레이션은 Kubernetes, 신원 관리는 Okta처럼—첫날부터 프로덕션 준비 ![GitHub Repo stars](https://img.shields.io/github/stars/Agent-Field/agentfield?style=social)
- [Cortex Memory](https://github.com/sopaco/cortex-mem): 추출 및 벡터 검색부터 자동 최적화까지 에이전트 메모리를 위한 완전한 솔루션. REST API, MCP, CLI, 인사이트 대시보드 기본 제공
- [Pipecat](https://github.com/pipecat-ai/pipecat): 음성 및 멀티모달 대화형 AI를 위한 오픈소스 프레임워크 ![GitHub Repo stars](https://img.shields.io/github/stars/pipecat-ai/pipecat?style=social)
- [LoongFlow](https://github.com/baidu-baige/LoongFlow): 진화형 에이전트 개발 프레임워크. 원자적 컴포넌트와 개발 프레임워크부터 핵심 시나리오 에이전트까지 ![GitHub Repo stars](https://img.shields.io/github/stars/baidu-baige/LoongFlow?style=social)
- [Agentset](https://github.com/agentset-ai/agentset): 내장 에이전틱 추론, 하이브리드 검색, 멀티모달 지원을 갖춘 오픈소스 프로덕션 준비 RAG 플랫폼 ![GitHub Repo stars](https://img.shields.io/github/stars/agentset-ai/agentset?style=social)
- [Pilot Protocol](https://github.com/TeoSlayer/pilotprotocol): AI 에이전트에 가상 주소, 암호화된 UDP 터널, NAT 통과, 상호 신뢰를 제공하는 오버레이 네트워크 스택. 의존성 없음, Go로 작성 ![GitHub Repo stars](https://img.shields.io/github/stars/TeoSlayer/pilotprotocol?style=social)
- [hcom](https://github.com/aannoo/hcom): 터미널 간에 AI 에이전트가 메시지를 주고받고, 감시하고, 서로 생성하도록 지원. Claude Code, Gemini CLI, Codex, OpenCode ![GitHub Repo stars](https://img.shields.io/github/stars/aannoo/hcom?style=social)
- [nanobot](https://github.com/HKUDS/nanobot): 초경량 개인 AI 어시스턴트 프레임워크(약 4,000줄 Python). MCP, 9개 이상 채팅 채널, 확장 가능한 스킬 시스템 지원 ![GitHub Repo stars](https://img.shields.io/github/stars/HKUDS/nanobot?style=social)
- [Hive](https://github.com/aden-hive/hive): 목표 지향적이고 자기 개선하는 자율 에이전트 구축을 위한 오픈소스 AI 에이전트 프레임워크. 자연어로 결과를 정의하고 내장 진화 루프, MCP 통합, 100개 이상 도구로 에이전트 그래프 자동 생성 ![GitHub Repo stars](https://img.shields.io/github/stars/aden-hive/hive?style=social)
- [ConnectOnion](https://github.com/openonion/connectonion): 프로덕션 준비 AI 에이전트를 위한 간단한 Python 프레임워크 — 2줄 생성, 함수를 도구로 사용, 12개 라이프사이클 훅, 플러그인 시스템, 신뢰 기반 멀티 에이전트 네트워킹 ![GitHub Repo stars](https://img.shields.io/github/stars/openonion/connectonion?style=social)
- [SwarmClaw](https://github.com/swarmclawai/swarmclaw): 하트비트, 스케줄, 위임, 메모리, 런타임 스킬을 갖춘 멀티 에이전트 오케스트레이션용 셀프 호스팅 AI 런타임. OpenClaw, Claude Code, Codex, Gemini CLI 및 주요 LLM 제공자 지원. 데스크톱 앱(Electron) 및 CLI 제공 ![GitHub Repo stars](https://img.shields.io/github/stars/swarmclawai/swarmclaw?style=social)
- [smolagents](https://github.com/huggingface/smolagents): 몇 줄의 코드만으로 에이전트를 매우 쉽게 구축하고 실행하도록 설계된 오픈소스 Python 라이브러리 ![GitHub Repo stars](https://img.shields.io/github/stars/huggingface/smolagents?style=social)
- [open-multi-agent](https://github.com/JackChen-me/open-multi-agent): TypeScript 멀티 에이전트 프레임워크. `runTeam()` 한 번 호출로 목표를 LLM 호출 한 번으로 작업 DAG로 분해하고 병렬 실행. 런타임 의존성 3개, Node.js 18+ ![GitHub Repo stars](https://img.shields.io/github/stars/JackChen-me/open-multi-agent?style=social)
- [Aeon](https://github.com/aaronjmars/aeon): GitHub Actions로 무인 실행되는 자율 에이전트 프레임워크. 자기 치유 스킬, 출력 품질 점수, 영구 메모리, 반응형 트리거. 90개 이상 내장 스킬(리서치, 개발, 암호화폐, 생산성, 소셜), MCP + A2A 통합, 포크 후 실행 모델 ![GitHub Repo stars](https://img.shields.io/github/stars/aaronjmars/aeon?style=social)
- [Cordum](https://github.com/cordum-io/cordum): 자율 AI 에이전트를 위한 프로세스 외 거버넌스 제어 플레인 — 사전 디스패치 정책 시행, 승인 게이트, 프로덕션 거버넌스를 위한 서명된 감사 추적 ![GitHub Repo stars](https://img.shields.io/github/stars/cordum-io/cordum?style=social)
- [trpc-agent-go](https://github.com/trpc-group/trpc-agent-go): 그래프 워크플로, 도구, 메모리, A2A, AG-UI, MCP, 평가, 관측 가능성을 갖춘 프로덕션 에이전트 시스템 구축용 Go 프레임워크 ![GitHub Repo stars](https://img.shields.io/github/stars/trpc-group/trpc-agent-go?style=social)

## 테스트 및 평가

- [Voice Lab](https://github.com/saharmor/voice-lab): 언어 모델, 프롬프트, 에이전트 페르소나 전반에 걸친 음성 에이전트 테스트 및 평가를 위한 종합 프레임워크 ![GitHub Repo stars](https://img.shields.io/github/stars/saharmor/voice-lab?style=social)
- [Open-RAG-Eval](https://github.com/vectara/open-rag-eval): 정답(golden answer)이 필요 없는 오픈소스 RAG 평가 프레임워크. AI 에이전트에 연결된 RAG 도구(Agentic RAG) 성능 평가에 사용 가능
- [EvoAgentX](https://github.com/EvoAgentX/EvoAgentX): EvoAgentX는 AI 에이전트의 자기 진화 생태계를 구축하며, 에이전틱 워크플로 평가 및 진화를 위한 자동화 프레임워크 제공 ![GitHub Repo stars](https://img.shields.io/github/stars/EvoAgentX/EvoAgentX?style=social)
- [Arize-Phoenix](https://github.com/Arize-ai/phoenix): 에이전트 테스트, 평가, 관측 가능성을 위한 오픈소스 라이브러리 ![GitHub Repo stars](https://img.shields.io/github/stars/Arize-ai/phoenix?style=social)
- [Manifest](https://github.com/mnfst/manifest): AI 에이전트를 위한 오픈소스 실시간 비용 관측 플랫폼. 로컬 우선 대시보드로 토큰, 비용, 메시지, 모델 사용량 추적. 28개 이상 LLM 모델, OTLP 수집, 셀프 호스팅 지원 ![GitHub Repo stars](https://img.shields.io/github/stars/mnfst/manifest?style=social)
- [agent-qa](https://github.com/vostride/agent-qa): 웹 및 모바일 테스트를 위한 자기 개선형 에이전틱 QA 하네스. 자연어로 테스트 작성, UI 변경에 적응하는 메모리 사용, 릴리스 전 회귀 버그 탐지 ![GitHub Repo stars](https://img.shields.io/github/stars/vostride/agent-qa?style=social)

## 소프트웨어 개발

- [MetaGPT](https://github.com/geekan/MetaGPT): 멀티 에이전트 프레임워크: 최초의 AI 소프트웨어 회사, 자연어 프로그래밍을 향해 ![GitHub Repo stars](https://img.shields.io/github/stars/geekan/MetaGPT?style=social)
- [OpenHands](https://github.com/All-Hands-AI/OpenHands): 🙌 OpenHands: 코드는 적게, 결과는 더 많이. (구 OpenDevin) AI 기반 소프트웨어 개발 에이전트 플랫폼 ![GitHub Repo stars](https://img.shields.io/github/stars/All-Hands-AI/OpenHands?style=social)
- [GPT Pilot](https://github.com/Pythagora-io/gpt-pilot): 최초의 진정한 AI 개발자 동반자를 목표로 하는 Pythagora VS Code 확장의 핵심 기술 ![GitHub Repo stars](https://img.shields.io/github/stars/Pythagora-io/gpt-pilot?style=social)
- [Aider](https://github.com/Aider-AI/aider): 터미널에서의 AI 페어 프로그래밍 ![GitHub Repo stars](https://img.shields.io/github/stars/Aider-AI/aider?style=social)
- [Devika](https://github.com/stitionai/devika): 고수준 인간 지시를 이해하고 단계로 분해하며 관련 정보를 조사하고 목표 달성을 위한 코드를 작성하는 에이전틱 AI 소프트웨어 엔지니어 ![GitHub Repo stars](https://img.shields.io/github/stars/stitionai/devika?style=social)
- [RepoAgent](https://github.com/OpenBMB/RepoAgent): 개발자와 팀이 문서를 생성하고 저장소를 빠르게 이해하도록 돕는 LLM 기반 저장소 에이전트 ![GitHub Repo stars](https://img.shields.io/github/stars/OpenBMB/RepoAgent?style=social)
- [DSPy](https://github.com/stanfordnlp/dspy): 기반 모델을 프롬프팅이 아닌 프로그래밍하는 프레임워크 ![GitHub Repo stars](https://img.shields.io/github/stars/stanfordnlp/dspy?style=social)
- [ThinkGPT](https://github.com/alaeddine-13/thinkgpt): LLM을 강화하고 한계를 넘어서게 하는 에이전트 기법 ![GitHub Repo stars](https://img.shields.io/github/stars/alaeddine-13/thinkgpt?style=social)
- [PyCodeAGI](https://github.com/chakkaradeep/pyCodeAGI): 사용자가 원하는 앱을 입력하면 Python 앱을 생성하는 소규모 AGI 실험 ![GitHub Repo stars](https://img.shields.io/github/stars/chakkaradeep/pyCodeAGI?style=social)
- [SuperAGI](https://github.com/TransformerOptimus/SuperAGI): SuperAGI - 개발자 우선 오픈소스 자율 AI 에이전트 프레임워크 ![GitHub Repo stars](https://img.shields.io/github/stars/TransformerOptimus/SuperAGI?style=social)
- [Plandex](https://github.com/plandex-ai/plandex): 복잡한 작업을 위한 AI 코딩 엔진 ![GitHub Repo stars](https://img.shields.io/github/stars/plandex-ai/plandex?style=social)
- [Codel](https://github.com/semanser/codel): ✨ 터미널, 브라우저, 에디터를 사용해 복잡한 작업과 프로젝트를 수행하는 완전 자율 AI 에이전트 ![GitHub Repo stars](https://img.shields.io/github/stars/semanser/codel?style=social)
- [DB GPT](https://github.com/csunny/DB-GPT): 로컬 GPT로 데이터와 환경과 상호작용. 데이터 유출 없음, 100% 프라이빗, 100% 보안 ![GitHub Repo stars](https://img.shields.io/github/stars/csunny/DB-GPT?style=social)
- [Agency](https://github.com/neurocult/agency): 🕵️‍♂️ 깔끔하고 효과적이며 Go 관용적인 방식으로 대규모 언어 모델(LLM) 및 기타 생성형 AI의 잠재력을 탐구하려는 개발자를 위한 라이브러리 ![GitHub Repo stars](https://img.shields.io/github/stars/neurocult/agency?style=social)
- [TaskWeaver](https://github.com/microsoft/TaskWeaver): 데이터 분석 작업을 원활하게 계획하고 실행하는 코드 우선 에이전트 프레임워크 ![GitHub Repo stars](https://img.shields.io/github/stars/microsoft/TaskWeaver?style=social)
- [MicroAgent](https://github.com/aymenfurter/microagents): 프롬프트 / Python 코드를 자기 편집할 수 있는 에이전트 ![GitHub Repo stars](https://img.shields.io/github/stars/aymenfurter/microagents?style=social)
- [SWE Agent](https://github.com/princeton-nlp/swe-agent): GitHub 이슈를 받아 GPT-4 또는 선택한 LM으로 자동 수정을 시도 ![GitHub Repo stars](https://img.shields.io/github/stars/princeton-nlp/swe-agent?style=social)
- [AgentRun](https://github.com/Jonathan-Adly/AgentRun): AI 생성 Python 코드를 안전하게 실행하는 가장 쉽고 빠른 방법 ![GitHub Repo stars](https://img.shields.io/github/stars/Jonathan-Adly/AgentRun?style=social)
- [Claude Engineer](https://github.com/Doriandarko/claude-engineer): Anthropic의 Claude-3.5-Sonnet 모델을 활용해 소프트웨어 개발 작업을 지원하는 대화형 CLI
- [Vision agent](https://github.com/landing-ai/vision-agent): 에이전트 프레임워크를 활용해 비전 작업 해결 코드를 생성하는 라이브러리 ![GitHub Repo stars](https://img.shields.io/github/stars/landing-ai/vision-agent?style=social)
- [Nous](https://github.com/TrafficGuard/nous): 자율 에이전트, 소프트웨어 개발자 에이전트, AI 코드 리뷰 에이전트 등을 갖춘 TypeScript AI 에이전트 플랫폼 ![GitHub Repo stars](https://img.shields.io/github/stars/TrafficGuard/nous?style=social)
- [Cline](https://github.com/cline/cline): 개발자에게 최신 모델에 대한 직접 접근과 완전한 투명성을 제공하는 오픈소스 AI 코딩 에이전트 ![GitHub Repo stars](https://img.shields.io/github/stars/cline/cline?style=social)
- [OpenCode](https://github.com/sst/opencode): 터미널을 위해 만들어진 AI 코딩 에이전트 ![GitHub Repo stars](https://img.shields.io/github/stars/sst/opencode?style=social)
- [Stakpak](https://github.com/stakpak/agent): 프로덕션 준비 인프라를 보안, 배포, 유지보수하도록 돕는 오픈소스 DevOps 에이전트 ![GitHub Repo stars](https://img.shields.io/github/stars/stakpak/agent?style=social)
- [ReviewCerberus](https://github.com/Kirill89/reviewcerberus) - Git 브랜치 차이를 분석하는 100% 무료 오픈소스 AI 코드 리뷰 도구. 보안, 성능, 품질 종합 분석
- [Dorothy](https://github.com/Charlie85270/Dorothy): 자동화, 칸반 관리, 원격 제어, MCP 서버로 여러 AI CLI 에이전트(Claude Code, Codex, Gemini)를 동시에 오케스트레이션하는 오픈소스 데스크톱 앱 ![GitHub Repo stars](https://img.shields.io/github/stars/Charlie85270/Dorothy?style=social)
- [Greywall](https://github.com/GreyhavenHQ/greywall): 파일시스템 격리, 투명 프록시를 통한 네트워크 제어, Claude Code·OpenCode 등 에이전트용 내장 프로필, 설정 자동 생성 학습 모드를 갖춘 AI 코딩 에이전트용 기본 거부(deny-by-default) 명령 샌드박스 ![GitHub Repo stars](https://img.shields.io/github/stars/GreyhavenHQ/greywall?style=social)
- [Maestro Orchestrate](https://github.com/josstei/maestro-orchestrate): 22개 전문 AI 에이전트를 4단계 워크플로로 조율하는 멀티 에이전트 개발 오케스트레이션 플랫폼. 네이티브 병렬 실행, 영구 세션, 최소 권한 보안 계층. Gemini CLI, Claude Code, Codex에서 실행 ![GitHub Repo stars](https://img.shields.io/github/stars/josstei/maestro-orchestrate?style=social)
- [amux](https://github.com/mixpeek/amux): 웹 대시보드, 자기 치유 워치독, 칸반 보드, 에이전트 간 REST API, 모바일 PWA로 수십 개의 병렬 Claude Code 세션을 실행하는 에이전트 멀티플렉서. Python 3 + tmux ![GitHub Repo stars](https://img.shields.io/github/stars/mixpeek/amux?style=social)
- [AgentsMesh](https://github.com/AgentsMesh/AgentsMesh): AI 에이전트 워크포스 플랫폼. PTY 샌드박스 + git worktree 격리를 갖춘 원격 AI 워크스테이션(AgentPods), 채널 및 Pod 바인딩을 통한 멀티 에이전트 협업, MR/PR 통합 내장 칸반 ![GitHub Repo stars](https://img.shields.io/github/stars/AgentsMesh/AgentsMesh?style=social)
- [KubeStellar Console](https://github.com/kubestellar/console): 엣지 및 클라우드 클러스터 전반의 워크로드를 관리하는 MCP 도구를 제공하는 AI 기반 운영 에이전트(kc-agent)를 갖춘 멀티 클러스터 Kubernetes 대시보드. CNCF 프로젝트 ![GitHub Repo stars](https://img.shields.io/github/stars/kubestellar/console?style=social)
- [Bernstein](https://github.com/sipyourdrink-ltd/bernstein): 40개 이상 CLI 코딩 에이전트(Claude Code, Codex, Gemini CLI, Cursor, Aider)용 Python 오케스트레이터. 사전 LLM 계획 호출 한 번 후 결정론적 스케줄링, 작업별 git worktree 격리, 품질 게이트, 모든 단계의 HMAC 체인 감사 로그. Apache-2.0 ![GitHub Repo stars](https://img.shields.io/github/stars/sipyourdrink-ltd/bernstein?style=social)
- [ctop](https://github.com/aakashadesara/ctop): AI 코딩 에이전트용 htop. 실시간 CPU, 메모리, 토큰 사용량, 컨텍스트 윈도우 추적, 비용 추정으로 Claude Code 및 Codex CLI 세션 모니터링. 의존성 없음, 순수 Node.js ![GitHub Repo stars](https://img.shields.io/github/stars/aakashadesara/ctop?style=social)
- [Frontman](https://www.github.com/frontman-ai/frontman): 브라우저에 상주하는 코딩 에이전트. 개발 서버에 연결해 라이브 DOM, 컴포넌트 트리, CSS, 라우트, 로그를 확인하고 즉시 핫 리로드로 실제 소스 파일을 편집 ![GitHub Repo stars](https://img.shields.io/github/stars/frontman-ai/frontman?style=social)
- [Maestro](https://github.com/RunMaestro/Maestro): Cue 이벤트 자동화, Auto Run 플레이북, 로컬·원격 에이전트 간 그룹 채팅, 에이전트가 직접 구동할 수 있는 maestro-cli로 여러 AI 코딩 에이전트(Claude Code, Codex, Gemini CLI 등)를 병렬 실행하는 데스크톱 커맨드 센터 ![GitHub Repo stars](https://img.shields.io/github/stars/RunMaestro/Maestro?style=social)
- [Cate](https://github.com/0-AI-UG/cate): 무한 확대 가능 캔버스 위의 데스크톱 IDE. 에디터, 터미널, 브라우저, Claude Code 에이전트 패널이 탭 대신 공간적 워크스페이스에 배치. 패널 도킹 또는 별도 창 분리 가능. Electron + React + TypeScript, 프로젝트별 레이아웃 유지 ![GitHub Repo stars](https://img.shields.io/github/stars/0-AI-UG/cate?style=social)
- [Nanocoder](https://github.com/Nano-Collective/nanocoder): React와 Ink로 구축된 로컬 우선 CLI 코딩 에이전트 ![GitHub Repo stars](https://img.shields.io/github/stars/Nano-Collective/nanocoder?style=social)
- [zeroshot](https://github.com/the-open-engine/zeroshot): 격리된 환경에서 플래너, 구현자, 독립 검증자를 오케스트레이션하는 CLI ![GitHub Repo stars](https://img.shields.io/github/stars/the-open-engine/zeroshot?style=social)

## 리서치

- [GPT Researcher](https://github.com/assafelovic/gpt-researcher): 다양한 작업에 대한 포괄적 온라인 리서치를 위해 설계된 자율 에이전트 ![GitHub Repo stars](https://img.shields.io/github/stars/assafelovic/gpt-researcher?style=social)
- [BlockAGI](https://github.com/blockpipe/blockagi): 반복적이고 도메인 특화 리서치를 수행하고 상세한 서술형 보고서로 결과를 제시 ![GitHub Repo stars](https://img.shields.io/github/stars/blockpipe/blockagi?style=social)
- [data-to-paper](https://github.com/Technion-Kishony-lab/data-to-paper): data-to-paper: 데이터에서 인간이 검증 가능한 연구 논문까지 AI 기반 리서치 ![GitHub Repo stars](https://img.shields.io/github/stars/Technion-Kishony-lab/data-to-paper?style=social)
- [AI Scientist](https://github.com/SakanaAI/AI-Scientist): The AI Scientist: 완전 자동화된 개방형 과학을 향해 ![GitHub Repo stars](https://img.shields.io/github/stars/SakanaAI/AI-Scientist?style=social)
- [Storm](https://github.com/stanford-oval/storm): 주제를 리서치하고 인용이 포함된 전체 길이 보고서를 생성하는 LLM 기반 지식 큐레이션 시스템 ![GitHub Repo stars](https://img.shields.io/github/stars/stanford-oval/storm?style=social)
- [OpenLens AI](https://github.com/jarrycyx/openlens-ai): 헬스 인포매틱스를 위한 완전 자율 리서치 에이전트 ![GitHub Repo stars](https://img.shields.io/github/stars/jarrycyx/openlens-ai?style=social)
- [DeepAnalyze](https://github.com/ruc-datalab/DeepAnalyze): 자율 데이터 사이언스를 위한 최초의 에이전틱 LLM. 특정 데이터 작업 및 데이터 중심 심층 리서치(분석가급 리서치 보고서 생성) 지원 [![GitHub Repo stars](https://img.shields.io/github/stars/ruc-datalab/DeepAnalyze?style=social&label=Code+Stars)](https://github.com/ruc-datalab/DeepAnalyze)
- [AIDE](https://github.com/WecoAI/aideml): AI 기반 탐색 — 트리 탐색으로 실험 설계, 코드 생성, 모든 지표에 대한 평가를 자동화하는 ML 엔지니어링 에이전트 ![GitHub Repo stars](https://img.shields.io/github/stars/WecoAI/aideml?style=social)

## 대화형 / 범용 에이전트

- [CollosalAI Chat](https://github.com/hpcaitech/ColossalAI/tree/main/applications/Chat): Colossal-AI 프로젝트 기반 RLHF로 LLM 구현 ![GitHub Repo stars](https://img.shields.io/github/stars/hpcaitech/ColossalAI?style=social)
- [RasaGPT](https://github.com/paulpierre/RasaGPT): Rasa와 Langchain 위에 구축된 최초의 헤드리스 LLM 챗봇 플랫폼 ![GitHub Repo stars](https://img.shields.io/github/stars/paulpierre/RasaGPT?style=social)
- [SuperAgent](https://github.com/homanp/superagent): LLM 에이전트를 프로덕션에 배포 ![GitHub Repo stars](https://img.shields.io/github/stars/homanp/superagent?style=social)
- [BabyAGI UI](https://github.com/miurla/babyagi-ui): ChatGPT처럼 웹 앱에서 babyagi 실행 및 개발을 더 쉽게 ![GitHub Repo stars](https://img.shields.io/github/stars/miurla/babyagi-ui?style=social)
- [ix](https://github.com/kreneskyp/ix): 자율 GPT-4 에이전트 플랫폼 ![GitHub Repo stars](https://img.shields.io/github/stars/kreneskyp/ix?style=social)
- [Multi-Modal LangChain agents in Production](https://github.com/steamship-packages/langchain-agent-production-starter): LangChain 에이전트를 배포하고 Telegram에 연결 ![GitHub Repo stars](https://img.shields.io/github/stars/steamship-packages/langchain-agent-production-starter?style=social)
- [Autonomous HR Chatbot](https://github.com/stepanogil/autonomous-hr-chatbot): 보유 도구를 사용해 HR 관련 질문에 자율적으로 답변하는 자율 에이전트 ![GitHub Repo stars](https://img.shields.io/github/stars/stepanogil/autonomous-hr-chatbot?style=social)
- [LLama Cpp Agent](https://github.com/Maximilian-Winter/llama-cpp-agent): 대규모 언어 모델과 쉽게 상호작용하도록 설계된 llama-cpp-agent 프레임워크 ![GitHub Repo stars](https://img.shields.io/github/stars/Maximilian-Winter/llama-cpp-agent?style=social)
- [Memgpt](https://github.com/cpacker/memgpt): 장기 메모리와 커스텀 도구를 갖춘 LLM 에이전트 생성 📚🦙 ![Github Repo stars](https://img.shields.io/github/stars/cpacker/memgpt?style=social)
- [joinly](https://github.com/joinly-ai/joinly): 온라인 회의에서 실시간으로 적극 참여하고 작업을 해결하는 음성 우선 AI 어시스턴트 ![GitHub Repo stars](https://img.shields.io/github/stars/joinly-ai/joinly?style=social)
- [Gobii](https://github.com/gobii-ai/gobii-platform): 대화형 인터페이스와 API로 브라우저 사용 에이전트를 대규모로 배포·관리하는 오픈소스 플랫폼 ![GitHub Repo stars](https://img.shields.io/github/stars/gobii-ai/gobii-platform?style=social)
- [ClaudeClaw](https://github.com/sbusso/claudeclaw): Claude Code용 지속형 에이전트 오케스트레이터 플러그인 — 멀티채널 라우팅(Slack, WhatsApp, Telegram), OS 수준 샌드박스 격리, 조합 가능한 확장, 구조화된 메모리, 웹훅 트리거 ![GitHub Repo stars](https://img.shields.io/github/stars/sbusso/claudeclaw?style=social)
- [OpenAgent](https://github.com/the-open-agent/openagent): LLM, RAG, 에이전트 루프로 구동되는 차세대 개인 AI 어시스턴트. computer-use, browser-use, 코딩 에이전트, 30개 이상 모델 제공자, 비주얼 워크플로 빌더, MCP 도구 지원. 관리 대시보드와 함께 셀프 호스팅 가능 ![GitHub Repo stars](https://img.shields.io/github/stars/the-open-agent/openagent?style=social)
- [MateClaw](https://github.com/matevip/mateclaw): Spring Boot + Spring AI Alibaba 기반 오픈소스 개인 AI 운영체제 — JAR 하나로 웹 관리, 데스크톱 앱(번들 JRE 21), 임베드 가능 위젯, 동일 에이전트를 공유하는 8개 IM 채널 제공 ![GitHub Repo stars](https://img.shields.io/github/stars/matevip/mateclaw?style=social)

## 게임 / 시뮬레이션

- [Camel-AutoGPT](https://github.com/SamurAIGPT/Camel-AutoGPT): BabyAGI & AutoGPT 같은 LLM 및 자동 에이전트를 위한 롤플레이 접근 방식 ![GitHub Repo stars](https://img.shields.io/github/stars/SamurAIGPT/Camel-AutoGPT?style=social)
- [SkyAGI](https://github.com/litanlitudan/skyagi): LLM 에이전트의 인간 행동 시뮬레이션 능력 발현 ![GitHub Repo stars](https://img.shields.io/github/stars/litanlitudan/skyagi?style=social)
- [Voyager](https://github.com/MineDojo/Voyager): 대규모 언어 모델을 갖춘 개방형 체화 에이전트 ![GitHub Repo stars](https://img.shields.io/github/stars/MineDojo/Voyager?style=social)
- [Enclave](https://github.com/yuanzui0728/enclave): 셀프 호스팅 단일 소유자 AI 소셜 월드. 각 인스턴스는 성격, 일정, 관계를 가진 자율 AI 주민으로 구성되며 채팅, 그룹 대화 형성, 소셜 피드 게시, 소유자에게 선제적 메시지 전송 ![GitHub Repo stars](https://img.shields.io/github/stars/yuanzui0728/enclave?style=social)
- [MiroShark](https://github.com/aaronjmars/MiroShark): 범용 군집 지능 엔진 — 시나리오를 넣으면 수백 개의 그라운디드 LLM 에이전트가 Twitter, Reddit, 예측 시장을 시간 단위로 시뮬레이션. 반사실 분기, 에이전트별 MCP 도구, 완료된 실행 공개 갤러리 ![GitHub Repo stars](https://img.shields.io/github/stars/aaronjmars/MiroShark?style=social)

## 지식 관리

- [Private GPT](https://github.com/imartinez/privateGPT): GPT의 힘으로 문서와 프라이빗하게 상호작용. 100% 프라이빗, 데이터 유출 없음 ![GitHub Repo stars](https://img.shields.io/github/stars/imartinez/privateGPT?style=social)
- [Local GPT](https://github.com/PromtEngineer/localGPT): Private GPT에서 영감을 받아 GPT4ALL 모델을 Vicuna-7B로 교체하고 LlamaEmbeddings 대신 InstructorEmbeddings 사용 ![GitHub Repo stars](https://img.shields.io/github/stars/PromtEngineer/localGPT?style=social)
- [LLocalSearch](https://github.com/nilsherzig/LLocalSearch): LLM 에이전트를 사용하는 완전 로컬 실행 검색 애그리게이터. 사용자가 질문하면 시스템이 LLM 체인으로 답을 찾음. 에이전트 진행 상황과 최종 답변 확인 가능. OpenAI 또는 Google API 키 불필요 ![GitHub Repo stars](https://img.shields.io/github/stars/nilsherzig/LLocalSearch?style=social)
- [Second Brain AI Agent](https://github.com/flepied/second-brain-agent): OpenAI와 ChromaDB를 로컬에서 사용해 세컨드 브레인 노트와 대화하는 Streamlit 앱 ![GitHub Repo stars](https://img.shields.io/github/stars/flepied/second-brain-agent?style=social)
- [SAGE](https://github.com/l33tdawg/sage): AI 에이전트를 위한 기관 메모리 — 모든 메모리는 커밋 전 BFT 합의를 거침. 4개 애플리케이션 검증자, 13개 MCP 도구, 로컬 실행 ![GitHub Repo stars](https://img.shields.io/github/stars/l33tdawg/sage?style=social)
- [Hindsight](https://github.com/vectorize-io/hindsight): Vectorize의 AI 에이전트를 위한 최첨단 장기 메모리. 오픈소스, 셀프 호스팅 가능. LangChain, CrewAI, LlamaIndex, Vercel AI SDK, MCP 등 통합 ![GitHub Repo stars](https://img.shields.io/github/stars/vectorize-io/hindsight?style=social)
- [Screenpipe](https://github.com/screenpipe/screenpipe): OCR, 오디오 전사, 시맨틱 검색을 갖춘 24/7 로컬 화면 + 마이크 녹화. AI 에이전트에 본 것, 말한 것, 들은 것의 장기 컨텍스트 제공. Claude용 MCP 서버. 100% 로컬, MIT 라이선스 ![GitHub Repo stars](https://img.shields.io/github/stars/screenpipe/screenpipe?style=social)
- [piia-engram](https://github.com/Patdolitse/piia-engram): AI 에이전트를 위한 크로스 도구 영구 메모리. Claude Code, Cursor, Codex 및 MCP 호환 클라이언트 전반에서 동작하는 로컬 우선 신원 및 지식 레이어 ![GitHub Repo stars](https://img.shields.io/github/stars/Patdolitse/piia-engram?style=social)
- [MemClaw](https://github.com/caura-ai/caura-memclaw): 크로스 에이전트 회상, 권한, 감사 추적, 영구 메모리를 갖춘 AI 에이전트 플릿용 오픈소스 거버넌스 공유 메모리
- [Statewave](https://github.com/smaramwbc/statewave): 이벤트를 구조화된 메모리로 변환하는 AI 에이전트용 오픈소스 메모리 런타임. 메모리 진화, 통합, 대체, 에이전트 워크플로 전반의 장기 컨텍스트 관리 지원 ![GitHub Repo stars](https://img.shields.io/github/stars/smaramwbc/statewave?style=social)

## 자동화

- [DemoGPT](https://github.com/melih-unsal/DemoGPT): 프롬프트만으로 빠른 데모 생성. Langchain 문서 트리에 ToT 접근 방식 적용 ![GitHub Repo stars](https://img.shields.io/github/stars/melih-unsal/DemoGPT?style=social)
- [RestGPT](https://github.com/Yifan-Song793/RestGPT): RESTful API를 통해 실제 애플리케이션을 제어하는 LLM 기반 자율 에이전트 ![GitHub Repo stars](https://img.shields.io/github/stars/Yifan-Song793/RestGPT?style=social)
- [XAgent](https://github.com/OpenBMB/XAgent): 복잡한 작업 해결을 위한 자율 LLM 에이전트 ![GitHub Repo stars](https://img.shields.io/github/stars/OpenBMB/XAgent?style=social)
- [LLM Agents](https://github.com/mpaepper/llm_agents): LLM이 제어하는 에이전트 구축 ![GitHub Repo stars](https://img.shields.io/github/stars/mpaepper/llm_agents?style=social)
- [uAgents](https://github.com/fetchai/uAgents): 분산 에이전트를 쉽게 만드는 빠르고 경량 프레임워크 ![GitHub Repo stars](https://img.shields.io/github/stars/fetchai/uAgents?style=social)
- [Maestro](https://github.com/Doriandarko/maestro): Claude Opus가 서브 에이전트를 지능적으로 오케스트레이션하는 프레임워크 ![GitHub Repo stars](https://img.shields.io/github/stars/Doriandarko/maestro?style=social)
- [llama-agents](https://github.com/run-llama/llama-agents): 멀티 에이전트 통신, 분산 도구 실행, 휴먼 인 더 루프 등을 포함해 멀티 에이전트 시스템을 구축, 반복, 프로덕션화하는 async-first 프레임워크 ![GitHub Repo stars](https://img.shields.io/github/stars/run-llama/llama-agents?style=social)
- [Phidata](https://github.com/phidatahq/phidata): 메모리, 지식, 도구를 갖춘 AI 어시스턴트 구축 ![GitHub Repo stars](https://img.shields.io/github/stars/phidatahq/phidata?style=social)
- [AgentK](https://github.com/mikekelly/AgentK): 자기 진화하고 모듈화된 오토에이전틱 AGI ![GitHub Repo stars](https://img.shields.io/github/stars/mikekelly/AgentK?style=social)
- [ADAS](https://github.com/ShengranHu/ADAS): 에이전틱 시스템의 자동 설계 ![GitHub Repo stars](https://img.shields.io/github/stars/ShengranHu/ADAS?style=social)
- [Giselle](https://github.com/giselles-ai/giselle): AI 기반 솔루션을 쉽게 만드는 에이전틱 워크플로 빌더 ![Github Repo stars](https://img.shields.io/github/stars/giselles-ai/giselle?style=social)

### 브라우저

- [AgentGPT](https://github.com/reworkd/AgentGPT): Langchain & OpenAI 기반 AI 에이전트 (Vercel / Nextjs) ![GitHub Repo stars](https://img.shields.io/github/stars/reworkd/AgentGPT?style=social)
- [OpenAgents](https://github.com/xlang-ai/OpenAgents): 실전 언어 에이전트를 위한 오픈 플랫폼 ![GitHub Repo stars](https://img.shields.io/github/stars/xlang-ai/OpenAgents?style=social)
- [Steel Browser](https://github.com/steel-dev/steel-browser): 세션 기반 자동화, 추출, 스크린샷/PDF, AI 네이티브 CLI, 재사용 가능한 steel-browser 스킬을 갖춘 AI 에이전트용 오픈소스 브라우저 인프라 ![GitHub Repo stars](https://img.shields.io/github/stars/steel-dev/steel-browser?style=social)
- [Actionbook](https://github.com/actionbook/actionbook): AI 에이전트용 병렬 Action CLI. 20개 사이트에서 50개 액션을 한 번에 실행 ![GitHub Repo stars](https://img.shields.io/github/stars/actionbook/actionbook?style=social)
- [invisible-playwright](https://github.com/feder-cr/invisible_playwright): 스텔스 패치 Firefox 150 바이너리용 Playwright 래퍼. 네이티브 Playwright Browser 객체를 반환하는 드롭인 대체. C++ 소스에서 핑거프린트 스푸핑 ![GitHub Repo stars](https://img.shields.io/github/stars/feder-cr/invisible_playwright?style=social)
