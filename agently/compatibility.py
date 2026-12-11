from __future__ import annotations

from copy import deepcopy
from typing import Any


CURRENT_COMPATIBILITY_SCHEMA_VERSION = 1
CURRENT_FRAMEWORK_VERSION = "4.1.4.13"
CURRENT_RELEASE_TRAIN = "2026-12-4.1.4.13"

DEVTOOLS_RUNTIME_PROTOCOL = "agently-devtools.observation-runtime.v1"
SKILLS_AUTHORING_PROTOCOL = "agently-skills.authoring.v3"
SKILLS_DEVTOOLS_GUIDANCE_PROTOCOL = "agently-skills.devtools-guidance.v1"
DOCS_PUBLIC_SURFACE_PROTOCOL = "agently-docs.public-surface.v2"

_CURRENT_RELEASE_MANIFEST: dict[str, Any] = {'schema_version': 1,
 'framework': 'agently',
 'model_capabilities': {'status': 'in_development',
                        'configuration': ['llm', 'vlm', 'embeddings', 'stt', 'tts', 'ocr'],
                        'profile': 'independent inline provider/model or model_key; provider defaults only; no '
                                   'cross-role credentials/options inheritance',
                        'image': 'append groups; mode=vlm|llm|ocr; configuration selects single producer or VLM/OCR -> '
                                 'LLM',
                        'direct': 'vlm_only(bool) before start; to_text selects direct image processing and respects '
                                  'output; max_retries controls the shared retry budget (default 3)',
                        'audio': 'input(file=..., type=audio) -> STT -> Execution; say(scope=final|all); stream_say '
                                 'yields SpeechResult segments',
                        'embeddings': 'embed/async_embed returns ordered finite equal-dimension vector rows',
                        'compatibility': '4.1 legacy provider settings remain fallback; 4.2 follows canonical APIs',
                        'observation': 'existing Execution/TriggerFlow lineage; additive media stage metadata; no '
                                       'unified audio token billing'},
 'system_one': {'status': 'in_development',
                'configuration': 'system_one: inline model profile or model_key',
                'activation': 'configured by default; unconfigured off; explicit use_system_one(bool) overrides per '
                              'execution',
                'owner': 'AgentExecution model selection; existing TriggerFlow composition',
                'scope': 'OutputTemplate producers; ordinary fields retain the ordinary ModelRequester',
                'isolation': 'dedicated provider defaults/profile; no ordinary credentials or generation-option '
                             'inheritance',
                'fallback': 'disabled uses ordinary LLM; active provider failures do not switch models',
                'evidence': 'template description/JSON Schema and actual stage provider/model, role, latency, '
                            'reasoning length',
                'timing': 'no universal latency or calibration guarantee',
                'instant': 'Structured LLM-backed stages forward provisional instant fields. Only actual SystemOne '
                           'stages suppress replay after a complete field is observed; final validation may still '
                           'fail. Ordinary ModelRequest, AgentExecution and ordinary LLM composition stages retain '
                           'bounded validation retry and accepted replacement streams.'},
 'jev_output': {'status': 'in_development',
                'declarations': ['OutputTemplate', 'Probability', 'Choice', 'Score'],
                'binding': 'from_output: string or path array',
                'configuration': 'system_one.provider=Jev; Jev / plugins.ModelRequester.Jev credentials',
                'owner': 'AgentExecution; atomic Jev ModelRequester',
                'fallback': 'unconfigured/disabled SystemOne or explicitly disabled Jev uses ordinary LLM; selected '
                            'Jev requires valid credentials; provider failures do not fall back',
                'retry': 'shared composition max_retries; child provider retries and key failover disabled',
                'details': 'execution.get_meta().judgment',
                'forward_line': '4.2 uses canonical interfaces without deprecated compatibility layers',
                'prerequisite': 'after_output'},
 'skill_applicability_input': {'status': 'in_development',
                               'since': '4.1.4.9',
                               'owner': 'AgentExecution / SkillsExtension',
                               'task_fields': ['all declared goals',
                                               'success_criteria',
                                               'input',
                                               'system',
                                               'info',
                                               'instruct',
                                               'output'],
                               'selection_output': 'selected_keys: ordered unique subset of offered keys, including '
                                                   'empty',
                               'additional_model_requests': False,
                               'scope_or_execution_authorization_changed': False},
 'context_supply': {'immutable_content_projection': 'Mapping content is recursively serialized as structured data '
                                                    'without mutating ContextPackage; no Python mappingproxy repr in '
                                                    'model input',
                    'status': 'in_development',
                    'since': '4.1.4.9',
                    'owner': 'TaskWorkspaceContextSource / ContextReader / SkillContextSource',
                    'source_reuse': 'local-stat-validated per-file observations and bounded complete UTF-8 bodies; '
                                    'source revision digest composition changes; refresh pinned readers across upgrade',
                    'model_projection': 'complete task at AgentExecution and long_task consumer reads, plus current '
                                        'intent/phase and relevant candidate facts; budgets and identity remain '
                                        'Host-owned',
                    'skill_catalog': 'resource-index omitted from default descriptors; direct source exact read '
                                     'retained',
                    'taskboard_planning': 'preparation hands its package to the initial planner; context/source '
                                          'revision changes trigger reread; attachments and successful-request '
                                          'consumption preserved',
                    'public_signatures_changed': False,
                    'runtime_event_protocol_changed': False},
 'shell_capability': {'status': 'in_development',
                      'entry': 'Agent.enable_shell',
                      'language': ['bash', 'powershell'],
                      'environment': ['offline', 'online', 'host'],
                      'approval': ['all', 'write', 'delete', 'none'],
                      'defaults': {'environment': 'offline', 'approval': 'all', 'action_id': 'run_shell'},
                      'resource': 'shell / ShellResource',
                      'legacy': 'Explicit commands or sandbox retain argv semantics; Cmd delegates to Shell, for '
                                'removal in 4.2.',
                      'soft_risk': 'Isolated ModelRequest or Host risk_handler; unknown/failed analysis requires '
                                   'approval. Not a security proof.',
                      'windows_evidence': 'CrossOver with Windows Python 3.14.7 and PowerShell 7.6.6; native Windows '
                                          'users should test and report issues.',
                      'native_windows_isolation': 'Windows Sandbox CLI backend; native VM isolation unverified, '
                                                  'CrossOver controller tested. Missing capability fails closed '
                                                  'without host fallback.'},
 'audio_capability': {'status': 'in_development',
                      'owner': 'AudioModelRequest',
                      'driver_protocol': 'AudioModelRequester',
                      'agent_binding': 'explicit use_audio',
                      'text_prompt_pipeline': False,
                      'builtin_drivers': ['OpenAICompatible', 'OMLX'],
                      'builtin_realtime_stt_input': False,
                      'composed_continuous_input': 'text to speech; PCM to transcript via bounded base requests',
                      'output_modes': ['continuous_pcm',
                                       'independent_speech_segments',
                                       'transcript_blocks',
                                       'punctuation_segments'],
                      'native_stream_access': 'AudioModelRequest.driver; no native realtime input adapter in builtins',
                      'extra_agent_dependencies': 'required_agent_capabilities; bound references; snapshots '
                                                  'unsupported',
                      'observation_protocol_changed': False,
                      'input_preprocessing': {'since': '4.1.4.9',
                                              'activation': 'TranscriptionOptions.input_options / AudioInputOptions; '
                                                            'default None',
                                              'detector': 'SpeechDetector.open per-stream session; optional explicit '
                                                          'local SileroVAD ONNX adapter',
                                              'formats': 'declared PCM s16le async stream; single complete PCM s16le '
                                                         'WAV; no implicit compressed decoding',
                                              'timeline': 'original PCM sample offsets; optional '
                                                          'TranscriptBlock.speech_index and reason',
                                              'events': 'awaited AudioInputEvent callback; transcript before pause; no '
                                                        'RuntimeEvent/ObservationEvent schema change',
                                              'short_speech': 'min_speech_seconds=0; speech probability and duration '
                                                              'are separate controls',
                                              'limits': 'bounded segments, framing buffers, source packets and single '
                                                        'files; no retries or cancellation flush',
                                              'quality': 'VAD is acoustic, not semantic; no universal '
                                                         'cough/music/noise rejection or low-volume recall guarantee'}},
 'release_train': '2026-12-4.1.4.13',
 'notes': '4.1.4.13 preserves final typed structured results after streaming; fixes YAML list loss through '
          'AgentExecution and reconciles hybrid/XML/YAML completions. Public APIs, defaults, JSON continuation and '
          'companion protocols are unchanged. 4.1.4.12 optimizes YAML parsing (#377), reuses evidence anchors (#378), '
          'and preserves MCP schemas (#380). Existing APIs and protocols remain unchanged. 4.1.4.11 adds the Python '
          '3.10 support notice and optimizes StateData copying (#370) and nested data sanitization (#371). Python 3.10 '
          'remains supported in this release. Agently 4.2 and later require Python 3.11 or newer. Carries forward the '
          'following compatibility contracts. 4.1.4.10 candidate: repair long_task file observation, exact selection, '
          'terminal retention and implicit native file Action execution identity. Preserve published 4.1 '
          'compatibility; do not include 4.2 removals. File lifecycle verification is separate from model semantic '
          'quality. FastMCP 4.1.0 / MCP SDK v2 field, metadata and content adapters are covered while FastMCP 3.x '
          'remains compatible. Carries forward the published baseline: 4.1.4.9 development target; optional '
          'AudioInputOptions provides replaceable acoustic speech detection for PCM streams and complete PCM WAV, '
          'original sample timestamps and ordered application events; defaults preserve short detected answers, with '
          'no semantic cleanup or extra LLM calls. Released 4.1.4.8 remains the baseline; default ContextReader '
          'resource selection receives current-read instruction content and completeness without preloading optional '
          'bodies or changing selector signatures, budgets, Skill scope or permissions; complete resource roots also '
          'suppress already-read child delivery independent of selection order, without refunding read budgets; '
          'Cmd-backed local commands use non-blocking async subprocess waiting and settle owned processes on '
          'timeout/cancellation (POSIX process groups, Windows Job Objects), preserving argv, policy, result envelopes '
          'and full output artifacts; committed DeepSeek examples standardize their fallback on deepseek-v4-flash with '
          'thinking explicitly disabled, while environment overrides and intentional thinking-stream demonstrations '
          'remain supported; explicit model keys fail before provider dispatch when a configured non-empty model_pool '
          'does not contain the alias, while pool-free single-model inheritance remains compatible; '
          'resolve_model_profile provides a non-secret read-only preflight. It carries forward the 4.1.4.7 contract '
          'requiring Agently-Stage >=0.3.8,<0.4.0. Stage 0.3.7 supplies physically safe carrier routing across mixed '
          'sync/async boundaries and excludes every upstream carrier in a transitive synchronous wait chain; 0.3.8 '
          'preserves that contract while forwarding Python 3.14 task-factory keyword arguments. A synchronous '
          'TriggerFlow chunk may call a provider-owned sync wrapper that uses with Stage() for an async tool and may '
          "then re-enter TriggerFlow's synchronous state facade without knowing that the framework already uses Stage. "
          'The deprecated syncify/asyncify adapters retain their compatibility names and warnings but now delegate to '
          'Stage.as_sync/as_async; internal lightweight default_stage_call_bridge usage remains unchanged. Stage is '
          'the required-runtime companion and remains a private Agently mechanism dependency: TriggerFlowExecution '
          'remains the semantic lifecycle owner, and Stage types or carrier state do not enter public execution state. '
          'Built-in inactive gvisor, seatbelt, and landlock candidates use the existing provider-neutral '
          'code_execution contract and probe external mechanisms only when explicitly selected; they add no '
          'third-party Python dependency and fail closed without implicit fallback. Provider reasoning and explicit '
          'reasoning-token usage remain observation-only facts, and validation console output exposes bounded '
          'failure/retry diagnostics without changing validation authority. The 4.1.4.6 contracts remain intact: '
          'agently.__version__ and Agently.__version__ are the standard package version surfaces, provider reasoning '
          'and compatible SSE retry boundaries remain normalized, and live TriggerFlow sub-flow resources preserve '
          'identity. The 4.1.4.5 runtime line also remains intact: AgentExecution ensure_long_output() uses '
          'TriggerFlow-visible continuation and TaskWorkspace owns staged file truth. The 4.1.4.2 owner split remains '
          'intact: TaskContext owns bounded disclosure, TaskWorkspace owns files and artifacts, RecordStore owns '
          'durable runtime state including opt-in record_store_recovery, and SkillLibrary owns immutable Skill '
          'revisions.',
 'runtime_support': {'agently_stage': {'repository': 'Agently-Stage',
                                       'package': 'agently-stage',
                                       'role': 'required_runtime_dependency',
                                       'version_specifier': '>=0.3.8,<0.4.0',
                                       'release_order': 'publish_and_verify_stage_before_raising_agently_minimum',
                                       'skills_guidance_required': True,
                                       'public_runtime_surface': False,
                                       'task_mechanism_owners': ['TriggerFlowExecution'],
                                       'stream_mechanism_owner': 'TriggerFlow execution stream',
                                       'rejected_mechanism_replacements': ['EventCenter background task settlement',
                                                                           'EventCenter and SignalNet event dispatch'],
                                       'semantic_owners_unchanged': True,
                                       'persistence_contract': 'Stage task inventory, Tunnel cursors, handles, and '
                                                               'carrier state are process-local and are not '
                                                               'serialized.'},
                     'python': {'requires_python': '>=3.10',
                                'python_310_end_of_life': '2026-10-01',
                                'python_310_notice': 'Once per Python 3.10 process on first import; set '
                                                     'AGENTLY_PYTHON_310_NOTICE=0 before import to disable.',
                                'requires_python_since_4_2': '>=3.11'}},
 'companions': {'devtools': {'companion_package': 'agently-devtools',
                             'runtime_protocol': 'agently-devtools.observation-runtime.v1',
                             'event_naming': {'preferred_event_type': 'RuntimeEvent',
                                              'devtools_projection_type': 'ObservationEvent',
                                              'event_center_dispatch': 'RuntimeEvent',
                                              'compatibility_input_type': 'ObservationEvent'},
                             'runtime_control': {'runtime_event_ownership': {'official_event_producer': 'core',
                                                                             'plugin_contract': 'plugins return '
                                                                                                'observations/errors/decisions; '
                                                                                                'core maps them to '
                                                                                                'official RuntimeEvent '
                                                                                                'records',
                                                                             'builtin_direct_emitters_for_official_events': False,
                                                                             'agent_execution_stream_owner': 'agently.core.application.AgentExecution.AgentExecutionStream'},
                                                 'record_store_contract': 'RecordStore may persist canonical '
                                                                          'RuntimeEvent records when explicitly bound '
                                                                          'as runtime_event_store; TaskWorkspace is '
                                                                          'never an event store.',
                                                 'task_context_contract': 'ContextPackage and ContextConsumption '
                                                                          'projections are bounded observation facts '
                                                                          'only and never drive route selection, '
                                                                          'verification, or task acceptance.',
                                                 'model_request_telemetry_contract': 'Existing model RuntimeEvents may '
                                                                                     'carry '
                                                                                     'payload.model_request_telemetry '
                                                                                     'observation facts. '
                                                                                     'usage_summary.provider may add '
                                                                                     'nullable reasoning_tokens only '
                                                                                     'when provider usage explicitly '
                                                                                     'reports reasoning/thinking token '
                                                                                     'detail; completion/output/total '
                                                                                     'values retain provider semantics '
                                                                                     'and reasoning_tokens is not '
                                                                                     'added again. Telemetry remains '
                                                                                     'observation-only.',
                                                 'model_reasoning_observation_contract': 'Provider-supplied reasoning '
                                                                                         'is preserved in '
                                                                                         'ModelRequestResult type=all '
                                                                                         'as reasoning_delta plus '
                                                                                         'nullable reasoning, and '
                                                                                         'projected through '
                                                                                         'high-frequency '
                                                                                         'model.reasoning.delta plus '
                                                                                         'terminal '
                                                                                         'model.reasoning.completed '
                                                                                         'RuntimeEvents. Missing '
                                                                                         'content and usage remain '
                                                                                         'unknown/null; the framework '
                                                                                         'does not infer hidden '
                                                                                         'chain-of-thought or estimate '
                                                                                         'reasoning tokens from text.',
                                                 'model_validation_diagnostics_contract': 'model.validation_failed and '
                                                                                          'model.validation_error '
                                                                                          'retain validator, reason, '
                                                                                          'attempt, bounded validation '
                                                                                          'context, and structured '
                                                                                          'error facts; model.retrying '
                                                                                          'records the retry '
                                                                                          'transition. Simple console '
                                                                                          'projection shows the '
                                                                                          'concise failure and '
                                                                                          'transition, detail may add '
                                                                                          'bounded context and '
                                                                                          'traceback tails, and '
                                                                                          'adjacent events do not '
                                                                                          'repeat the model response '
                                                                                          'or validation reason. These '
                                                                                          'facts remain '
                                                                                          'observation-only and do not '
                                                                                          'change deterministic '
                                                                                          'validation or retry '
                                                                                          'authority.',
                                                 'local_console_streaming_contract': 'debug=True is exactly the simple '
                                                                                     'human-readable console profile: '
                                                                                     'readable Prompt, compact '
                                                                                     'provider/model request summary, '
                                                                                     'one response stream, Action '
                                                                                     'target/result preview, '
                                                                                     'ExecutionResource environment '
                                                                                     'self-check/preparation progress, '
                                                                                     'and meaningful process or '
                                                                                     'failure states. Simple '
                                                                                     'ExecutionResource milestones use '
                                                                                     'product-language labels rather '
                                                                                     'than provider=/phase= field '
                                                                                     'dumps, and repeated Docker '
                                                                                     'image-layer progress uses '
                                                                                     'compact translated lines while '
                                                                                     'start/completion/failure/readiness '
                                                                                     'retain stage blocks. '
                                                                                     'debug=detail is a selected '
                                                                                     'high-information diagnostic '
                                                                                     'profile, not an all-events dump: '
                                                                                     'it leads with the same readable '
                                                                                     'explanation, then adds labeled '
                                                                                     'sanitized provider request JSON, '
                                                                                     'attempt/validation/telemetry, '
                                                                                     'Action arguments/results, '
                                                                                     'bounded ExecutionResource '
                                                                                     'probe/preparation payloads, '
                                                                                     'route/stage metadata, and final '
                                                                                     'materialization while '
                                                                                     'suppressing compatibility '
                                                                                     'aliases, runtime.progress '
                                                                                     'mirrors, and duplicate '
                                                                                     'AgentExecution model '
                                                                                     'projections. EventCenter and '
                                                                                     'DevTools remain the complete '
                                                                                     'audit/storage/replay surfaces. '
                                                                                     'RuntimeConsoleSink consumes '
                                                                                     'ordered raw delivery; '
                                                                                     'ModelRequestResult rebinds '
                                                                                     'immutable settings and run '
                                                                                     'contexts while emitting parser '
                                                                                     'observations. In both profiles, '
                                                                                     'native normalized '
                                                                                     'model.streaming owns direct '
                                                                                     'response characters, all '
                                                                                     'characters render before '
                                                                                     'model.completed, and later '
                                                                                     'AgentExecution projections with '
                                                                                     'source=model_request are hidden '
                                                                                     'only from the duplicate console '
                                                                                     'display; null-delta controls '
                                                                                     'remain Process notifications. In '
                                                                                     'simple, AgentTask progress uses '
                                                                                     'the xml_field projection so '
                                                                                     'progress_delta updates one '
                                                                                     'streaming block and its matching '
                                                                                     'completed progress record is not '
                                                                                     'printed again.',
                                                 'local_console_concurrent_stream_display_contract': 'Concurrent '
                                                                                                     'ModelRequests '
                                                                                                     'keep their '
                                                                                                     'original '
                                                                                                     'execution '
                                                                                                     'scheduling and '
                                                                                                     'EventCenter '
                                                                                                     'order. '
                                                                                                     'ConsoleSink '
                                                                                                     'alone assigns '
                                                                                                     'foreground '
                                                                                                     'display '
                                                                                                     'ownership to the '
                                                                                                     'first response '
                                                                                                     'that emits a '
                                                                                                     'delta, emits one '
                                                                                                     'human-readable '
                                                                                                     'notice for each '
                                                                                                     'later background '
                                                                                                     'stream, keeps '
                                                                                                     'bounded '
                                                                                                     'response-local '
                                                                                                     'and diagnostic '
                                                                                                     'presentation '
                                                                                                     'buffers, and '
                                                                                                     'promotes waiting '
                                                                                                     'responses in '
                                                                                                     'first-delta FIFO '
                                                                                                     'order after the '
                                                                                                     'foreground '
                                                                                                     'terminal event. '
                                                                                                     'While a '
                                                                                                     'foreground '
                                                                                                     'response owns '
                                                                                                     'the console, '
                                                                                                     'ordinary Prompt, '
                                                                                                     'provider '
                                                                                                     'request, '
                                                                                                     'process, and '
                                                                                                     'successful '
                                                                                                     'lifecycle '
                                                                                                     'diagnostics are '
                                                                                                     'retained for a '
                                                                                                     'labeled deferred '
                                                                                                     'section after '
                                                                                                     'every FIFO '
                                                                                                     'response display '
                                                                                                     'finishes; '
                                                                                                     'warning, '
                                                                                                     'failure, '
                                                                                                     'cancellation, '
                                                                                                     'blocked, '
                                                                                                     'unhealthy, '
                                                                                                     'interrupt, and '
                                                                                                     'approval-required '
                                                                                                     'facts remain '
                                                                                                     'immediately '
                                                                                                     'visible. Simple '
                                                                                                     'mode preserves '
                                                                                                     'at least one '
                                                                                                     'complete '
                                                                                                     'successful '
                                                                                                     'response '
                                                                                                     'projection: a '
                                                                                                     'fully rendered '
                                                                                                     'live stream, a '
                                                                                                     'complete result '
                                                                                                     'when no stream '
                                                                                                     'was rendered, or '
                                                                                                     'a complete '
                                                                                                     'authoritative '
                                                                                                     'terminal-result '
                                                                                                     'fallback when a '
                                                                                                     'concurrent '
                                                                                                     'replay buffer '
                                                                                                     'overflows. A '
                                                                                                     'queued response '
                                                                                                     'that already '
                                                                                                     'completed '
                                                                                                     'renders its '
                                                                                                     'authoritative '
                                                                                                     'final '
                                                                                                     'materialized '
                                                                                                     'result. Display '
                                                                                                     'buffering never '
                                                                                                     'blocks, '
                                                                                                     'throttles, '
                                                                                                     'cancels, '
                                                                                                     'retries, '
                                                                                                     'serializes, or '
                                                                                                     'otherwise '
                                                                                                     'changes '
                                                                                                     'ModelRequest, '
                                                                                                     'AgentExecution, '
                                                                                                     'EventCenter, or '
                                                                                                     'DevTools facts.',
                                                 'action_planning_console_projection_contract': 'Default '
                                                                                                'Action-or-Response '
                                                                                                'ModelRequests add '
                                                                                                'run.meta.model_request_role=action_planning '
                                                                                                'as an '
                                                                                                'observation-only '
                                                                                                'role. Simple console '
                                                                                                'suppresses normal '
                                                                                                'Prompt/request/stream/completion '
                                                                                                'rendering for that '
                                                                                                'internal role so the '
                                                                                                'accepted outer '
                                                                                                'response is displayed '
                                                                                                'once, while warnings '
                                                                                                'remain visible; '
                                                                                                'detail and '
                                                                                                'EventCenter retain '
                                                                                                'the internal planning '
                                                                                                'evidence. This '
                                                                                                'additive run metadata '
                                                                                                'does not change the '
                                                                                                'agently-devtools.observation-runtime.v1 '
                                                                                                'envelope.',
                                                 'action_planning_projection_contract': 'The default structured Action '
                                                                                        'planner receives a compact '
                                                                                        'model-visible projection '
                                                                                        'containing action_id, '
                                                                                        'description, callable kwargs, '
                                                                                        'required inputs, and '
                                                                                        'non-default planning '
                                                                                        'constraints. Host-only '
                                                                                        'execution_resources, '
                                                                                        'provider/executor mechanics, '
                                                                                        'empty round defaults, and '
                                                                                        'duplicate latest-round '
                                                                                        'records stay outside the '
                                                                                        'Prompt. Repairable '
                                                                                        'argument/code/runtime '
                                                                                        'failures request a corrected '
                                                                                        'call; provider/environment '
                                                                                        'unavailability may choose '
                                                                                        'another eligible Action or '
                                                                                        'return an explicit '
                                                                                        'blocker/remedy but never a '
                                                                                        'fabricated execution result.',
                                                 'model_request_result_stream_status_contract': 'ModelRequestResult '
                                                                                                'reserves $status for '
                                                                                                'completed, failed, '
                                                                                                'and cancelled '
                                                                                                'outcomes.',
                                                 'agent_execution_stream_completion_provenance': 'StreamingData and '
                                                                                                 'AgentExecutionStreamData '
                                                                                                 'may add optional '
                                                                                                 'completion_source '
                                                                                                 'values '
                                                                                                 'observed_boundary, '
                                                                                                 'final_reconciliation, '
                                                                                                 'or synthetic_repair. '
                                                                                                 'The field is '
                                                                                                 'observation-only and '
                                                                                                 'additive.',
                                                 'agent_execution_limits': ['max_seconds', 'max_no_progress_seconds'],
                                                 'provider_stream_idle_timeout': ['OpenAICompatible.stream_idle_timeout',
                                                                                  'OpenAIResponsesCompatible.stream_idle_timeout',
                                                                                  'AnthropicCompatible.stream_idle_timeout'],
                                                 'response_materialization_idle_timeout': 'response.materialization_idle_timeout',
                                                 'typed_stall_error': 'RuntimeStageStallError',
                                                 'typed_provider_stall_stages': ['response_first_event',
                                                                                 'response_stream',
                                                                                 'response_materialization'],
                                                 'action_runtime_stall_stages': ['action_planning',
                                                                                 'tool_call_selection',
                                                                                 'action_execution',
                                                                                 'action_loop_close'],
                                                 'event_center_delivery_policy': {'register_hook_parameter': 'delivery_policy',
                                                                                  'hooker_attribute': 'delivery_policy',
                                                                                  'fields': ['mode',
                                                                                             'dispatch',
                                                                                             'emit_interval',
                                                                                             'max_items',
                                                                                             'high_frequency_only',
                                                                                             'max_summary_items'],
                                                                                  'background_reclaim': 'idle_flush_and_explicit_flush',
                                                                                  'default_delivery': 'raw',
                                                                                  'summary_marker': 'meta.coalesced'}},
                             'recommended_version_specifier': '>=0.2.0,<0.3.0'},
                'skills': {'repository': 'Agently-Skills',
                           'authoring_protocol': 'agently-skills.authoring.v3',
                           'authoring_format': 'standard SKILL.md only',
                           'runtime_contract': {'installed_truth_owner': 'SkillLibrary immutable content-addressed '
                                                                         'revisions',
                                                'selection_and_binding_owner': 'AgentExecution structured semantic '
                                                                               'selection with host-issued keys and '
                                                                               'fail-closed validation',
                                                'composition_contract': 'Skills use the same agent.use_*(..., '
                                                                        'always=True) default plus '
                                                                        'execution.use_*(...) one-run composition '
                                                                        'grammar as Actions; no second public Skill '
                                                                        'collection manager is introduced',
                                                'execution_scope_contract': 'Agent defaults plus current '
                                                                            'AgentExecution declarations resolve to '
                                                                            'one frozen exact-revision scope; each '
                                                                            'later user request creates a fresh '
                                                                            'execution and re-evaluates the current '
                                                                            'task while Session carries only '
                                                                            'conversation/memory; empty declarations '
                                                                            'do not expose the global SkillLibrary; '
                                                                            'unchanged preparation is idempotent',
                                                'disclosure_owner': 'TaskContext plus SkillContextSource plus '
                                                                    'consumer-bound ContextReader',
                                                'root_disclosure_contract': 'A complete SKILL.md root suppresses '
                                                                            'duplicate selection and delivery of its '
                                                                            'indexed child sections; child sections '
                                                                            'remain eligible only for lossy-parent or '
                                                                            'later bounded reads',
                                                'compatibility_facade': 'Agently.skills_executor supports local '
                                                                        'configure/install/list/inspect/read/context-pack '
                                                                        'projection. Its legacy TaskDAG skill resolver '
                                                                        'helper is not executor-ready until host code '
                                                                        'adapts the real TaskDAGContext into the '
                                                                        "helper's mapping input.",
                                                'execution_policy': 'No Skills route, Skill-local strategy, stage '
                                                                    'engine, implicit script actionization, per-script '
                                                                    'Action discovery, capability inference, or '
                                                                    'capability mounting; actionize_scripts is a '
                                                                    'compatibility-only ignored projection flag and '
                                                                    'scripts remain resource descriptors; after '
                                                                    'explicit host authorization, '
                                                                    'enable_skill_script_exec reuses one stable '
                                                                    'ordinary Workspace-backed code_execution Action '
                                                                    'definition per Agent/language, binds permission '
                                                                    'only in the current execution, preserves the '
                                                                    'prepared Skill selection, and resolves a unique '
                                                                    "script_path against that execution's frozen "
                                                                    'exact-revision Skill bindings; the released '
                                                                    'explicit binder remains compatible for exact-path '
                                                                    'binding',
                                                'revision_binding_event': 'skills.revisions.bound records exact '
                                                                          'revision availability without claiming '
                                                                          'activation',
                                                'context_consumption_event': 'skills.context.bound records concrete '
                                                                             'ModelRequest response-bound context '
                                                                             'consumption; availability alone is not '
                                                                             'consumption or Action evidence',
                                                'remote_source_policy': 'Registered SkillSourceProvider plugins '
                                                                        'materialize authorized local or Git sources '
                                                                        'to immutable local snapshots; SkillLibrary '
                                                                        'installs exact snapshots and records redacted '
                                                                        'provenance; remote compatibility installs '
                                                                        'default to untrusted and selected subpaths '
                                                                        'reject symlink escape'},
                           'devtools_guidance_protocol': 'agently-skills.devtools-guidance.v1',
                           'catalog_generation': 'v3',
                           'recommended_bundle': 'app',
                           'recommended_ref': 'main',
                           'runtime_dependency_guidance': {'agently_stage': {'skill': 'agently-stage',
                                                                             'version_specifier': '>=0.3.8,<0.4.0'}},
                           'archived_catalog_generations': [{'generation': 'v2',
                                                             'branch': 'update/archive-v2-catalog',
                                                             'last_supported_framework_version': '4.1.4.7',
                                                             'status': 'frozen'},
                                                            {'generation': 'v1',
                                                             'branch': 'update/archive-legacy-v1-catalog',
                                                             'last_supported_framework_version': '4.1.1',
                                                             'status': 'frozen'}]},
                'blocks': {'lifecycle_contract': 'Blocks lowers validated ExecutionPlan data to TriggerFlow-backed '
                                                 'ExecutionBlockGraph and maps results/evidence; it is not a Skill '
                                                 'engine or persistence owner.',
                           'context_read_contract': 'context_read consumes one caller-bound ContextReader and permits '
                                                    'read/search/scoped_search only.',
                           'removed_block_kinds': ['skill_activation', 'workspace_operation'],
                           'task_dag_contract': 'TaskDAGExecutor validates submitted DAG data before direct '
                                                'TriggerFlow execution; compile_blocks and async_run_blocks are '
                                                'explicit opt-in carriers.'},
                'docs': {'repository': 'docs', 'public_surface_protocol': 'agently-docs.public-surface.v2'},
                'action_runtime': {'task_workspace_contract': 'TaskWorkspace Actions own bounded file '
                                                              'read/search/write/edit/patch/export operations. A '
                                                              'TaskWorkspace-bound shell resolves relative workdir '
                                                              'values inside the injected root and consumes an already '
                                                              'root-prefixed logical .agently/files/<execution-id> '
                                                              'locator exactly once; paths outside the root fail '
                                                              'closed.',
                                   'record_store_contract': 'Action persistence is explicit and does not follow from a '
                                                            'TaskWorkspace binding.',
                                   'response_delivery_contract': 'Default ActionLoop planning is an Action-or-Response '
                                                                 'contract derived from the complete request-local '
                                                                 'Prompt. execute carries non-empty Action calls and '
                                                                 'no response; response carries no Action calls and a '
                                                                 'non-empty final carrier. An accepted response is '
                                                                 'projected through the existing outer Request parser, '
                                                                 'validation, stream, AgentExecution result, and '
                                                                 'Session finalization without another provider '
                                                                 'request. Legacy/custom handlers or ActionFlow '
                                                                 'plugins without terminal response delivery and '
                                                                 'ensure_long_output retain the independent '
                                                                 'final-request fallback.',
                                   'fluent_capability_chain_contract': 'Calling an Agent method with an always '
                                                                       'configuration switch through an unstarted '
                                                                       'AgentExecution keeps the same execution-local '
                                                                       'fluent chain; '
                                                                       'input(...).info(...).use_action(...) cannot '
                                                                       'silently replace the execution or discard its '
                                                                       'Prompt.',
                                   'programmatic_action_calling': {'surface': ['Agent.set_action_loop(planning_protocol=programmatic)',
                                                                               'Agent.get_action_result(planning_protocol=programmatic)',
                                                                               'Agent.async_get_action_result(planning_protocol=programmatic)',
                                                                               'Agent.release_programmatic_action_calls',
                                                                               'Agent.register_action(concurrency_mode=parallel|exclusive)'],
                                                                   'default_protocol': 'structured_plan remains the '
                                                                                       'default Action planning '
                                                                                       'protocol',
                                                                   'scope_contract': 'programmatic may replace one '
                                                                                     'bounded ephemeral read-only '
                                                                                     'Action micro-DAG; stable '
                                                                                     'business stages, approval, '
                                                                                     'external waits, irreversible '
                                                                                     'effects, compensation, '
                                                                                     'persistence, restart recovery, '
                                                                                     'and submitted DAG data remain '
                                                                                     'TriggerFlow or TaskDAG concerns',
                                                                   'eligibility_contract': 'Only scoped model-visible '
                                                                                           'Actions with '
                                                                                           'side_effect_level=read, '
                                                                                           'replay_safe=true, no '
                                                                                           'static approval '
                                                                                           'requirement, and an '
                                                                                           'explicit lossless-JSON '
                                                                                           'returns contract enter the '
                                                                                           'generated SDK; unknown ids '
                                                                                           'and stale registration '
                                                                                           'generations fail closed',
                                                                   'execution_contract': 'The framework-reserved '
                                                                                         'run_action_program transport '
                                                                                         'requires an isolated '
                                                                                         'code_execution provider with '
                                                                                         'observed host_async_bindings '
                                                                                         'support; generated programs '
                                                                                         'have no direct network or '
                                                                                         'host environment access; '
                                                                                         'nested Actions default to '
                                                                                         'exclusive execution, '
                                                                                         'explicitly declared '
                                                                                         'concurrency_mode=parallel '
                                                                                         'Actions overlap up to '
                                                                                         'action.programmatic.max_parallel_subcalls, '
                                                                                         'exclusive Actions form '
                                                                                         'ordering barriers, and every '
                                                                                         'nested call re-enters '
                                                                                         'ActionDispatcher policy, '
                                                                                         'resource, validation, '
                                                                                         'artifact, and evidence '
                                                                                         'boundaries',
                                                                   'catalog_lifecycle_contract': 'Each model decision '
                                                                                                 'receives host-owned '
                                                                                                 'semantic lineage '
                                                                                                 'plus an exact '
                                                                                                 'catalog revision and '
                                                                                                 'lease; execution, '
                                                                                                 'approval rejection, '
                                                                                                 'and ActionFlow '
                                                                                                 'settlement release '
                                                                                                 'automatically, while '
                                                                                                 'callers that discard '
                                                                                                 'low-level generated '
                                                                                                 'calls use '
                                                                                                 'Agent.release_programmatic_action_calls',
                                                                   'observation_contract': 'Program source, streamed '
                                                                                           'source fragments, and '
                                                                                           'validation-failure source '
                                                                                           'text are sensitive model '
                                                                                           'output: model '
                                                                                           'RuntimeEvents retain '
                                                                                           'bounded redaction '
                                                                                           'digest/byte facts and '
                                                                                           'non-sensitive decision '
                                                                                           'fields, while exact '
                                                                                           'source, SDK, catalog, '
                                                                                           'subcall records, and '
                                                                                           'provider logs remain cold '
                                                                                           'artifacts. '
                                                                                           'action.plan_ready '
                                                                                           'decision.planning_observation '
                                                                                           'exposes primitive-only '
                                                                                           'renderer/action-count/sdk_bytes/contract_bytes/program_bytes '
                                                                                           'facts; settled Action '
                                                                                           'result '
                                                                                           'meta.programmatic_observation '
                                                                                           'adds wrapper and observed '
                                                                                           'binding-call/peak_active_binding_calls '
                                                                                           'facts when reported, while '
                                                                                           'unavailable facts remain '
                                                                                           'absent rather than '
                                                                                           'inferred as zero. These '
                                                                                           'accounting fields are '
                                                                                           'observation-only, stay out '
                                                                                           'of model-hot Action '
                                                                                           'records, and remain '
                                                                                           'fail-open for DevTools '
                                                                                           'consumers; additive nested '
                                                                                           'Action lineage also '
                                                                                           'remains fail-open.',
                                                                   'performance_contract': 'Model-round reduction, '
                                                                                           'input/output tokens, '
                                                                                           'Action calls, and elapsed '
                                                                                           'time are independent '
                                                                                           'observed effects. SDK '
                                                                                           'renderer v3 keeps one '
                                                                                           'canonical exact JSON '
                                                                                           'contract per Action, '
                                                                                           'removes the duplicate '
                                                                                           'expanded input TypedDict '
                                                                                           'projection, and retains '
                                                                                           'callable/return typing; '
                                                                                           'deterministic byte '
                                                                                           'reduction is not '
                                                                                           'model-quality evidence. '
                                                                                           'programmatic is a '
                                                                                           'runtime-control and '
                                                                                           'intermediate-value '
                                                                                           'boundary and does not '
                                                                                           'promise universal cost or '
                                                                                           'latency improvement'},
                                   'code_execution_contract': 'TaskWorkspace grant -> ordered provider '
                                                              'selection/binding -> immutable CodeExecutionBundle '
                                                              'materialization -> adapter-owned argv execution -> '
                                                              'declared-output readback -> provider release -> grant '
                                                              'close',
                                   'code_execution_languages': ['python>=3.10', 'nodejs>=18', 'go>=1.25', 'cpp20'],
                                   'provider_selection_contract': 'code_execution is the resource kind; provider '
                                                                  'candidates have stable provider_id values and '
                                                                  'optional candidate-local config; actual '
                                                                  'availability, normalized toolchain-version, '
                                                                  'TaskWorkspace access, safety, and typed '
                                                                  'isolation-axis probes select an eligible candidate; '
                                                                  'preferred capabilities are satisfied across the '
                                                                  'ordered set before an explicit fallback and '
                                                                  'selected facts remain in Action result metadata',
                                   'provider_protocol_contract': 'Directly registered ActionExecutor and '
                                                                 'ExecutionResourceProvider implementations satisfy '
                                                                 'runtime behavior protocols only. '
                                                                 'PluginManager-loaded implementations additionally '
                                                                 'satisfy the separate Agently plugin lifecycle '
                                                                 'contract at that boundary.',
                                   'code_execution_output_contract': 'expected_outputs contains at most 128 bounded '
                                                                     'normalized output/ paths; missing declared '
                                                                     'outputs fail the Action; retained stdout/stderr '
                                                                     'is bounded and timeout/cancellation stops the '
                                                                     'owned process or container',
                                   'release_failure_contract': 'provider release failures quarantine the handle and '
                                                               'turn an otherwise successful Action into an error',
                                   'unsafe_fallback_contract': 'trusted_local is explicit unsafe host execution, '
                                                               'requires allow_unsafe_local authorization and snapshot '
                                                               'access, and cannot satisfy isolation=required',
                                   'builtin_provider_contract': 'Built-in gVisor, macOS Seatbelt, and Linux Landlock '
                                                                'candidates use the existing provider-neutral '
                                                                'code_execution selection contract, declare concrete '
                                                                'isolation-axis capabilities, consume only '
                                                                'host-authorized TaskWorkspace grants and '
                                                                'provider-owned configuration, expose observed '
                                                                'selection facts in handle/result metadata, and fail '
                                                                'closed without implicit fallback to Docker or '
                                                                'trusted_local.',
                                   'builtin_provider_candidates': [{'provider_id': 'gvisor',
                                                                    'platform': 'linux_docker_runsc',
                                                                    'isolation_policy': 'required',
                                                                    'fallback': 'fail_closed'},
                                                                   {'provider_id': 'seatbelt',
                                                                    'platform': 'macos',
                                                                    'isolation_policy': 'preferred',
                                                                    'fallback': 'fail_closed'},
                                                                   {'provider_id': 'landlock',
                                                                    'platform': 'linux',
                                                                    'isolation_policy': 'preferred',
                                                                    'fallback': 'fail_closed'}],
                                   'chat_completions_native_tools': 'OpenAICompatible forwards prompt tool definitions '
                                                                    'to Chat Completions. Explicit functions override '
                                                                    'matching names. Streaming and non-streaming tool '
                                                                    'events are supported.'},
                'triggerflow': {'record_store_resource': 'flow.create_execution(record_store=...); record_store=False '
                                                         'opts out',
                                'task_workspace_contract': 'TriggerFlow does not create or infer a TaskWorkspace.',
                                'durability_contract': 'RecordStore or another explicit provider supplies snapshot, '
                                                       'runtime-event, lease, and artifact-ref ports.',
                                'snapshot_projection_contract': 'Execution snapshots use schema v2 and load full '
                                                                'schema-v1 snapshots. Full values remain the default; '
                                                                'set_snapshot_projection_policy(...) opts into '
                                                                'idle-only digest projection for eligible terminal '
                                                                'interrupt values and completed SignalNet resume '
                                                                'metadata while pending recovery state remains '
                                                                'complete. Canonical SHA-256 digest plus encoded size '
                                                                'preserves duplicate/conflicting resume_request_id '
                                                                'checks. This projection is separate from RuntimeEvent '
                                                                'compaction and does not promise a whole-snapshot byte '
                                                                'limit.',
                                'snapshot_retention_contract': 'The built-in local RecordStore keeps the latest three '
                                                               'execution snapshot versions per run_id by default; '
                                                               'RecordStore(snapshot_retention={"keep_last": N|None}) '
                                                               'configures or disables provider pruning, while '
                                                               'execution.set_snapshot_retention_policy(...) is the '
                                                               'persisted higher-precedence override. '
                                                               'execution.async_prune_recovery_snapshots(keep_last=...) '
                                                               'uses execution.run_id and preserves recovery; '
                                                               'store.prune_snapshots(run_id, keep_last=...) is the '
                                                               'explicit provider boundary. Generic '
                                                               'put_checkpoint(...) writes are not automatically '
                                                               'pruned. Providers declaring supports_retention for '
                                                               'distributed recovery must expose prune_snapshots. This '
                                                               'is an intentional in-development default behavior '
                                                               'change and is separate from snapshot projection, '
                                                               'RuntimeEvent compaction, business-state persistence, '
                                                               'and full delete_snapshot(run_id) cleanup.',
                                'active_sub_flow_control': 'Running to_sub_flow children register serializable frames '
                                                           'before start. Explicit parent executions may signal or '
                                                           'cancel one live child by frame id; cancelled children skip '
                                                           'write-back and continuation. Live child handles are '
                                                           'process-local, so active-frame snapshots fail closed on '
                                                           'load while waiting interrupt frames remain resumable.'},
                'task_context': {'owner': 'TaskContext',
                                 'reader': 'ContextReader',
                                 'package': 'ContextPackage',
                                 'derived_index_owner': 'TaskContext internal ContextIndex',
                                 'source_protocol': 'ContextSource async_enumerate_descriptors plus async_read_exact, '
                                                    'with optional ContextSourceScopedRead for deterministic bounded '
                                                    'location only after one canonical ref is selected; sources own '
                                                    'canonical truth while TaskContext owns disposable derived '
                                                    'partitions',
                                 'source_kinds': 'open adapter vocabulary',
                                 'source_adapters': ['SkillContextSource',
                                                     'TaskWorkspaceContextSource',
                                                     'RecordStoreContextSource',
                                                     'AgentlyMemoryContextSource'],
                                 'selection_contract': 'ContextIndex owns structural, lexical, and optional hybrid '
                                                       'candidate retrieval; ContextReader owns consumer-local '
                                                       'offsets, exact or selected-ref scoped readback, budgets, and '
                                                       'optional ModelRequest structured selection with host-issued '
                                                       'keys. An exact non-wildcard path with one authorized candidate '
                                                       'is host-selected without another semantic request. Required '
                                                       'and explicit blocks cannot be silently dropped; unknown source '
                                                       'kinds fail before enumeration.',
                                 'model_hot_projection_contract': 'ContextPackage retains full omission and diagnostic '
                                                                  'facts for audit. AgentTask joins every scoped body '
                                                                  'one-to-one against host-side execution-block, '
                                                                  'ContextBlock, source-revision, binding, and '
                                                                  'canonical-ref identity before disclosure; missing '
                                                                  'or ambiguous joins exclude the body with '
                                                                  'diagnostics. Model-hot projections expose one '
                                                                  'host-issued reference_id plus task-relevant source '
                                                                  'labels, omit opaque host identities, bound '
                                                                  'repetitive optional omission details with aggregate '
                                                                  'reason counts, and do not duplicate the same body '
                                                                  'in the evidence ledger. A scoped plan may reserve '
                                                                  'at most 64 model-visible results per execution '
                                                                  'batch across query-group max_results; an otherwise '
                                                                  'valid larger TaskBoard plan is deterministically '
                                                                  'split into bounded Context-owned batches plus a '
                                                                  'dependent continuation without changing source '
                                                                  'kinds or silently truncating, while an individually '
                                                                  'over-capacity or invalid group fails closed for '
                                                                  'structured replanning.'},
                'task_workspace': {'surface': ['TaskWorkspace',
                                               'TaskWorkspace.register_file_io_handler',
                                               'Agent.use_task_workspace',
                                               'Agent.enable_task_workspace_file_actions'],
                                   'default_root': '<entry-directory>/.agently/task_workspaces/<agent-id>',
                                   'ownership': 'Task files, path policy, physical readback, digest, file refs, scoped '
                                                'execution grants, immutable bundle materialization, and '
                                                'declared-output collection',
                                   'terminal_artifact_contract': 'Required AgentTask deliverables remain digest-pinned '
                                                                 'staged candidates through verifier acceptance, then '
                                                                 'use atomic target promotion and complete '
                                                                 'post-promotion readback; failure blocks delivery '
                                                                 'without overwriting the prior accepted target. A '
                                                                 'sufficient completed control result with a draftable '
                                                                 'manifest but no body enters the dedicated '
                                                                 'artifact-draft stage with the same bounded canonical '
                                                                 'evidence ledger; framework-owned materialization is '
                                                                 'not semantic remaining work. Initial TaskBoard cards '
                                                                 'with a final delivery path and no fixed Action '
                                                                 'commands preserve their declared execution shape; '
                                                                 'the delivery path alone does not select control '
                                                                 'execution.'},
                'record_store': {'surface': ['RecordStore',
                                             'RecordStoreRegistry',
                                             'Agent.use_record_store',
                                             'TriggerFlow.create_execution(record_store=...)'],
                                 'local_state': '<root>/.agently/records/records.db',
                                 'ownership': 'Records, indexes, links, checkpoints, snapshots, snapshot version '
                                              'retention and cleanup, runtime events, leases, and memory persistence'},
                'session_memory': {'storage_owner': 'RecordStore',
                                   'strategy_owner': 'SessionMemory plugin',
                                   'recall_owner': 'TaskContext via AgentlyMemoryContextSource',
                                   'task_file_dependency': False}},
 'request_input': {'agent_execution_plugins_and_terminal_policies': {'surface': ['Agent.create_execution',
                                                                                 'Agent.goal',
                                                                                 'Agent.interact',
                                                                                 'Agent.review',
                                                                                 'Agent.artifact',
                                                                                 'AgentExecution.run',
                                                                                 'AgentExecution.async_run',
                                                                                 'AgentExecution.goal',
                                                                                 'AgentExecution.interact',
                                                                                 'AgentExecution.review',
                                                                                 'AgentExecution.artifact',
                                                                                 'AgentExecution.validate',
                                                                                 'AgentExecution',
                                                                                 'RequestExecution',
                                                                                 'LongTaskExecution',
                                                                                 'PlanExecution',
                                                                                 'LongContentExecution'],
                                                                     'standard_methods_stability': 'interact, review, '
                                                                                                   'and artifact are '
                                                                                                   'stable '
                                                                                                   'AgentExecution '
                                                                                                   'methods; explicit '
                                                                                                   'create_execution(name) '
                                                                                                   'selects the actual '
                                                                                                   'registered '
                                                                                                   'AgentExecution '
                                                                                                   'plugin instance',
                                                                     'builtin_plugins': ['auto',
                                                                                         'request',
                                                                                         'long_task',
                                                                                         'plan',
                                                                                         'long_content'],
                                                                     'creation_contract': 'Agent owns reusable '
                                                                                          'defaults and capabilities; '
                                                                                          'its factory directly '
                                                                                          'constructs the selected '
                                                                                          'registered execution class. '
                                                                                          'That same instance owns '
                                                                                          'draft, production, terminal '
                                                                                          'policies and readers. '
                                                                                          'Explicit name overrides '
                                                                                          'AgentExecution.activate; '
                                                                                          'absent selection uses auto. '
                                                                                          'Only absent selection with '
                                                                                          'auto retains released '
                                                                                          'non-default '
                                                                                          'AgentOrchestrator '
                                                                                          'activation. Released '
                                                                                          'AgentTask imports delegate '
                                                                                          'to execution-owned '
                                                                                          'long_task components. '
                                                                                          'Unreleased AgentPattern and '
                                                                                          'pattern() are replaced, not '
                                                                                          'parallel owners.',
                                                                     'goal_contract': 'goal(..., '
                                                                                      'turn_on_long_task=True) '
                                                                                      'declares semantic goals and '
                                                                                      'criteria and enables the auto '
                                                                                      "producer's long-task "
                                                                                      'convenience path. False '
                                                                                      'contributes the same Prompt '
                                                                                      'fields without enabling that '
                                                                                      'switch or vetoing an '
                                                                                      'independently selected '
                                                                                      'producer/strategy. If an '
                                                                                      'already selected long_task '
                                                                                      'producer lacks goals or '
                                                                                      'criteria, one budgeted model '
                                                                                      'preparation fills only missing '
                                                                                      'fields from the original '
                                                                                      'request before task '
                                                                                      'construction. Explicit and '
                                                                                      'restored fields remain '
                                                                                      'unchanged; provenance is '
                                                                                      'retained for production/review. '
                                                                                      'Missing facts block; inferred '
                                                                                      'criteria cannot invent '
                                                                                      'thresholds or authorize work. '
                                                                                      'Ordinary request, review, plan '
                                                                                      'and long_content do not gain a '
                                                                                      'global goal preflight.',
                                                                     'interaction_contract': 'Agent.interact(handler) '
                                                                                             'and '
                                                                                             'AgentExecution.interact(handler) '
                                                                                             'bind one synchronous or '
                                                                                             'asynchronous connected '
                                                                                             'response handler to one '
                                                                                             'execution without '
                                                                                             'forcing HITL or mutating '
                                                                                             'the global '
                                                                                             'ExecutionExchange '
                                                                                             'registry. The handler '
                                                                                             'receives a complete '
                                                                                             'normalized '
                                                                                             'ExecutionExchangeView '
                                                                                             'and returns the response '
                                                                                             'payload interpreted by '
                                                                                             'the existing exchange '
                                                                                             'consumer. TriggerFlow '
                                                                                             'remains the only '
                                                                                             'pause/resume owner for '
                                                                                             'connected plan '
                                                                                             'clarification; '
                                                                                             'registered '
                                                                                             'ExecutionExchange '
                                                                                             'providers and routing '
                                                                                             'settings remain advanced '
                                                                                             'durable integration '
                                                                                             'surfaces.',
                                                                     'contract': 'One execution owns the business '
                                                                                 'result and lifecycle. validate '
                                                                                 'hard-checks only the final business '
                                                                                 'output, including the agent_task '
                                                                                 'final_result projection rather than '
                                                                                 'its lifecycle envelope; '
                                                                                 'get_full_data/run/start retain the '
                                                                                 'released full envelope. Direct '
                                                                                 'ModelRequest and ensure_long_output '
                                                                                 'retain request-owned repair; '
                                                                                 'assembled/custom producer final '
                                                                                 'checks do not replay production. '
                                                                                 'artifact materializes that business '
                                                                                 'value through TaskWorkspace '
                                                                                 'containment, physical digest '
                                                                                 'readback and trusted identity. '
                                                                                 'review accepts rules and a '
                                                                                 'replacement handler with host-only '
                                                                                 'on_fail=warn or block and no '
                                                                                 'implicit retry or separate verify '
                                                                                 'method. The default evaluator reads '
                                                                                 'complete trusted text artifacts and '
                                                                                 'evaluates original requirements and '
                                                                                 'content with descriptive quality '
                                                                                 'levels, per-rule checks, issue-local '
                                                                                 'suggestions and overall suggestions; '
                                                                                 'absent/non-text evidence is '
                                                                                 'not_assessable.',
                                                                     'producer_contract': 'Built-ins share the '
                                                                                          'once-only run lifecycle and '
                                                                                          'specialize a typed '
                                                                                          'production hook on the '
                                                                                          'returned instance. request '
                                                                                          'preserves direct request '
                                                                                          'behavior; long_task owns '
                                                                                          'existing task '
                                                                                          'planning/evidence/execution; '
                                                                                          'plan performs readiness, '
                                                                                          'connected clarification and '
                                                                                          'terminal plan generation; '
                                                                                          'long_content plans ordered '
                                                                                          'sections, writes '
                                                                                          'sequentially with bounded '
                                                                                          'continuity and '
                                                                                          'host-assembles text without '
                                                                                          'final model recopy. '
                                                                                          'Incompatible explicit '
                                                                                          'producer/strategy/policy or '
                                                                                          'delivery combinations fail '
                                                                                          'before dispatch. Plan '
                                                                                          'rejects auto_continue '
                                                                                          'mixing. Long_content uses '
                                                                                          'request-local conditional '
                                                                                          'continuation for chapter '
                                                                                          'bodies and does not '
                                                                                          're-request the assembled '
                                                                                          'root; the explicit '
                                                                                          'whole-document plugin '
                                                                                          'rejects a structured root '
                                                                                          'contract, while the direct '
                                                                                          'producer supports '
                                                                                          'LongContent-marked string '
                                                                                          'fields through the same '
                                                                                          'long-form producer. '
                                                                                          'Disconnected plan '
                                                                                          'clarification fails closed.',
                                                                     'typing_contract': 'Ordinary fluent calls retain '
                                                                                        'AgentExecution without type '
                                                                                        'imports. create_execution, '
                                                                                        'effort and strategy expose '
                                                                                        'built-in Literal choices '
                                                                                        'while registered plugin names '
                                                                                        'remain open strings. Public '
                                                                                        'protocol methods have '
                                                                                        'explicit readable signatures '
                                                                                        'rather than __getattr__ -> '
                                                                                        'Any. Specialized handlers and '
                                                                                        'production option types '
                                                                                        'remain available in their '
                                                                                        'owning namespaces.',
                                                                     'flat_action_argument_readiness_contract': 'Known '
                                                                                                                'required '
                                                                                                                'Action '
                                                                                                                'ids '
                                                                                                                'do '
                                                                                                                'not '
                                                                                                                'imply '
                                                                                                                'ready '
                                                                                                                'arguments. '
                                                                                                                'The '
                                                                                                                'existing '
                                                                                                                'narrow '
                                                                                                                'Flat '
                                                                                                                'command '
                                                                                                                'request '
                                                                                                                'returns '
                                                                                                                'a '
                                                                                                                'mandatory '
                                                                                                                'boolean '
                                                                                                                'requires_observation '
                                                                                                                'plus '
                                                                                                                'action_commands. '
                                                                                                                'Ready '
                                                                                                                'batches '
                                                                                                                'retain '
                                                                                                                'validated '
                                                                                                                'serial '
                                                                                                                'dispatch; '
                                                                                                                'new-result '
                                                                                                                'dependencies '
                                                                                                                'return '
                                                                                                                'an '
                                                                                                                'empty '
                                                                                                                'batch '
                                                                                                                'and '
                                                                                                                'use '
                                                                                                                'the '
                                                                                                                'existing '
                                                                                                                'bounded '
                                                                                                                'child '
                                                                                                                'ActionLoop '
                                                                                                                'before '
                                                                                                                'planning '
                                                                                                                'later '
                                                                                                                'inputs. '
                                                                                                                'Invalid '
                                                                                                                'or '
                                                                                                                'contradictory '
                                                                                                                'readiness '
                                                                                                                'fails '
                                                                                                                'before '
                                                                                                                'Action '
                                                                                                                'dispatch. '
                                                                                                                'Explicit '
                                                                                                                'preplanned '
                                                                                                                'commands '
                                                                                                                'remain '
                                                                                                                'fixed '
                                                                                                                'kwargs, '
                                                                                                                'not '
                                                                                                                'result '
                                                                                                                'substitution. '
                                                                                                                'Handoff '
                                                                                                                'preserves '
                                                                                                                'child '
                                                                                                                'scope, '
                                                                                                                'policy, '
                                                                                                                'deadlines '
                                                                                                                'and '
                                                                                                                'terminal '
                                                                                                                'verification, '
                                                                                                                'binds '
                                                                                                                'batch-required '
                                                                                                                'ids '
                                                                                                                'through '
                                                                                                                'child '
                                                                                                                'require_actions '
                                                                                                                'rather '
                                                                                                                'than '
                                                                                                                'visibility '
                                                                                                                'alone, '
                                                                                                                'and '
                                                                                                                'records '
                                                                                                                'its '
                                                                                                                'one '
                                                                                                                'narrow '
                                                                                                                'request '
                                                                                                                'under '
                                                                                                                'execution_meta.action_command_planning. '
                                                                                                                'Only '
                                                                                                                'this '
                                                                                                                'adaptive '
                                                                                                                'handoff '
                                                                                                                'removes '
                                                                                                                'the '
                                                                                                                'generic '
                                                                                                                'implicit '
                                                                                                                'two-round '
                                                                                                                'cap; '
                                                                                                                'explicit '
                                                                                                                'task '
                                                                                                                'round '
                                                                                                                'limits '
                                                                                                                'and '
                                                                                                                'parent '
                                                                                                                'budgets '
                                                                                                                'remain '
                                                                                                                'effective. '
                                                                                                                'Successful-call '
                                                                                                                'evidence '
                                                                                                                'does '
                                                                                                                'not '
                                                                                                                'prove '
                                                                                                                'argument '
                                                                                                                'semantics '
                                                                                                                'or '
                                                                                                                'repetition '
                                                                                                                'counts.',
                                                                     'control_contract': 'Explicit sync/async cancel '
                                                                                         'and close settle owned work; '
                                                                                         'timeout never proves '
                                                                                         'cleanup. Pause/resume use '
                                                                                         'TriggerFlow at '
                                                                                         'before_production or '
                                                                                         'candidate_ready boundaries, '
                                                                                         'with AgentExecutionPaused '
                                                                                         'for nonterminal readers. '
                                                                                         'interrupt supplies future '
                                                                                         'TaskContext information and '
                                                                                         'reports consumption '
                                                                                         'separately. JSON save/load '
                                                                                         'at settled safe pauses '
                                                                                         'requires matching draft, '
                                                                                         'policy and resource '
                                                                                         'rebinding, preserves '
                                                                                         'model-call and elapsed '
                                                                                         'budgets, and never '
                                                                                         'dispatches on load. '
                                                                                         'control_capabilities reports '
                                                                                         'supported boundaries. '
                                                                                         'Request rework retains '
                                                                                         'original info/instruct and '
                                                                                         'appends only the current '
                                                                                         'feedback and previous '
                                                                                         'candidate. Rework advances '
                                                                                         'the same execution revision '
                                                                                         'and preserves captured '
                                                                                         'readers; Request, Plan, '
                                                                                         'LongContent and LongTask own '
                                                                                         'producer re-entry. Revision '
                                                                                         'caps, model/time and task '
                                                                                         'iteration/tick budgets '
                                                                                         'remain cumulative. '
                                                                                         'Dispatcher protection blocks '
                                                                                         'unauthorized Action replay '
                                                                                         'including uncertain effects '
                                                                                         'and ancestor restrictions. '
                                                                                         'Safe-pause snapshots retain '
                                                                                         'revision history, settled '
                                                                                         'producer resources and '
                                                                                         'replay protection. Restored '
                                                                                         'typed readers lazily '
                                                                                         'validate each saved '
                                                                                         'candidate against its '
                                                                                         'rebound original schema, '
                                                                                         'cache the result, and never '
                                                                                         'rerun production or final '
                                                                                         'policies. Annotated output '
                                                                                         'declarations use JSON-schema '
                                                                                         'fingerprints; load does not '
                                                                                         'run output-model validators.',
                                                                     'pending_control_contract': 'Active child or '
                                                                                                 'inner-task '
                                                                                                 'snapshots, '
                                                                                                 'disconnected plan '
                                                                                                 'clarification, and '
                                                                                                 'nested parent-budget '
                                                                                                 'restoration remain '
                                                                                                 'unsupported. Method '
                                                                                                 'presence or legacy '
                                                                                                 'task resume must not '
                                                                                                 'be advertised as '
                                                                                                 'these capabilities.'},
                   'structured_output': {'surface': ['ModelRequest.output',
                                                     'AgentExecution.output',
                                                     'ModelRequestResult.get_data_object'],
                                         'contract': 'Pydantic v2 BaseModel classes are recursively projected into '
                                                     'prompt schemas; required, nullability, length, count, numeric '
                                                     'range, pattern, enum, and format constraints are rendered as '
                                                     'output requirements. RootModel retains its JSON root shape '
                                                     'instead of an artificial root object wrapper; root strings are '
                                                     'parsed as complete JSON scalar values. Missing or invalid '
                                                     'Pydantic result objects enter the existing bounded failure/retry '
                                                     'path, and accepted typed results remain reusable through object, '
                                                     'data, and text readers.'},
                   'agent_execution_request_scope': {'preferred_continuation_surface': 'AgentExecution.auto_continue',
                                                     'continuation_naming_contract': 'auto_continue(enabled=True) is '
                                                                                     'the preferred 4.1.4.8 spelling; '
                                                                                     'released ensure_long_output '
                                                                                     'delegates to the same '
                                                                                     'implementation without a new '
                                                                                     'warning. Both share one '
                                                                                     'default-off draft policy and '
                                                                                     'preserve lifecycle guards, '
                                                                                     'snapshot fingerprints, '
                                                                                     'long_output metadata/events and '
                                                                                     'the historical '
                                                                                     'selected_by=ensure_long_output '
                                                                                     'route marker. This controls '
                                                                                     'conditional request '
                                                                                     'continuation, not long_content '
                                                                                     'production, task resume, '
                                                                                     'semantic expansion or rework. '
                                                                                     'LongContent is an Annotated[str] '
                                                                                     'output production declaration, '
                                                                                     'with exact string compatibility '
                                                                                     'in the declaration type '
                                                                                     'position; it does not select a '
                                                                                     'carrier format or replace '
                                                                                     'auto_continue.',
                                                     'complete_carrier_contract': 'auto_continue requires one complete '
                                                                                  'raw JSON carrier on normal '
                                                                                  'completion and on accepted '
                                                                                  'validation replacements. Multiple '
                                                                                  'roots, duplicate keys, trailing '
                                                                                  'material and unfinished JSON fail '
                                                                                  'explicitly rather than discarding '
                                                                                  'content or triggering forced '
                                                                                  'continuation. Ordinary dict parsing '
                                                                                  'without this policy remains '
                                                                                  'unchanged.',
                                                     'continuation_scope': "Continuation retains the current request's "
                                                                           'model settings and completes only that '
                                                                           'request, not later workflow stages. '
                                                                           'Original instructions are '
                                                                           'deliverable-reference context; plain-text '
                                                                           'continuation uses exact JSON-carried '
                                                                           'context and bounded append-only blocks '
                                                                           'without a minimum or fixed target length. '
                                                                           'Structured slots retain list-level '
                                                                           'descriptions and item schemas. Explicit '
                                                                           'failed, cancelled, filtered, unknown or '
                                                                           'conflicting terminal facts fail closed; '
                                                                           'Responses metadata preserves '
                                                                           'incomplete_details. Planned long-content '
                                                                           'production remains a separate owner.',
                                                     'surface': ['AgentExecution',
                                                                 'AgentExecutionResult',
                                                                 'AgentExecution.auto_continue',
                                                                 'AgentExecution.ensure_long_output'],
                                                     'contract': 'Each call owns an isolated AgentExecution draft. '
                                                                 'Completed executions are immutable run records; '
                                                                 'prompt/config mutation after start fails fast. '
                                                                 'auto_continue(enabled=True) is a per-draft '
                                                                 'direct-delivery policy: the first request keeps its '
                                                                 'original contract, observed length termination '
                                                                 'enters TriggerFlow continuation with private '
                                                                 'TaskWorkspace staging, model-visible slot contracts '
                                                                 'preserve nested containers from the original output '
                                                                 'declaration, structured values pass an independent '
                                                                 'local slot-schema validator before append-only '
                                                                 'commit, explicitly observed empty lists and empty '
                                                                 'text are retained without synthesizing missing '
                                                                 'paths, and successful completion requires final '
                                                                 'manifest replay plus the original validation '
                                                                 'contracts. Initially open JSON strings retain '
                                                                 'decoded prefixes, pending escapes and nested '
                                                                 'positions through Host-correlated field increments. '
                                                                 'Plaintext and legacy-slot continuation close the '
                                                                 'base_revision/base_digest/anchor control header '
                                                                 'before business updates; a length terminal before '
                                                                 'header closure is observable bounded no progress '
                                                                 'that leaves the manifest unchanged, and three '
                                                                 'consecutive no-progress continuations terminate. A '
                                                                 'full unique correlated packet with '
                                                                 'completion=complete may enter original replay and '
                                                                 'validation without filler or prior continuation '
                                                                 'units, including missing/length terminal metadata; '
                                                                 'partial or malformed packets cannot authorize '
                                                                 'finality. completion=incomplete continues under '
                                                                 'existing bounds; undetermined stops explicitly '
                                                                 'without blind retry. Missing initial metadata uses '
                                                                 'complete raw JSON evidence or one combined '
                                                                 'tail-check/continuation request, never a separate '
                                                                 'judge. Continuation finality is accepted only after '
                                                                 'declared ensure paths have manifest facts; this '
                                                                 "delivery barrier does not consume the caller's "
                                                                 'final-validation retry allowance. A valid contiguous '
                                                                 'prefix survives a rejected tail, and '
                                                                 'model-repairable final validation failures retain '
                                                                 'every accepted unit while using the bounded '
                                                                 'validation-retry allowance for missing or additional '
                                                                 'units. It currently supports plain text and JSON, '
                                                                 'does not inherit Actions/tools into continuation '
                                                                 'requests, fails closed on unsafe or unsupported '
                                                                 'nonempty terminal facts, invalid assembly, or '
                                                                 'integrity mismatches, and cannot be combined with an '
                                                                 'explicit AgentTask strategy.'},
                   'agent_execution_task_loop': {'surface': ['Agent.goal',
                                                             'Agent.goals',
                                                             'Agent.create_task',
                                                             'Agent.resume',
                                                             'Agent.async_resume',
                                                             'AgentExecution.strategy("auto"|"direct"|"flat"|"taskboard")'],
                                                 'context_contract': 'AgentExecution and AgentTask share one '
                                                                     'TaskContext and one execution-scoped '
                                                                     'TaskWorkspace view.',
                                                 'durability_contract': 'Process state stays in memory/logs by '
                                                                        'default; record_store_recovery is opt-in.',
                                                 'resume_contract': 'AgentExecutionResult.resume()/async_resume() '
                                                                    'delegates only when task_refs identify a '
                                                                    'resumable task: the explicit resumable flag '
                                                                    'covers recovery-enabled original runs, while the '
                                                                    'released resume flag remains a compatibility '
                                                                    'fallback for restored executions; ordinary task '
                                                                    'refs return an unsupported response. TaskBoard '
                                                                    'checkpoints carry the board tick separately from '
                                                                    'the outer iteration.',
                                                 'evidence_replan_contract': 'A material-evidence replan_segment '
                                                                             'without an unresolved mounted capability '
                                                                             'first uses a dedicated ModelRequest to '
                                                                             'choose bounded semantic queries from '
                                                                             'host-offered TaskContext source kinds, '
                                                                             'then creates one or more Context-owned '
                                                                             'evidence-reacquisition cards before a '
                                                                             'dependent artifact-repair card. The host '
                                                                             'requires evidence_use to bind the exact '
                                                                             'new body-bearing '
                                                                             'owner/locator/content_version/range '
                                                                             'identities added to EvidenceLedger, '
                                                                             'excludes final-artifact self-readback '
                                                                             'from progress, and permits another '
                                                                             'repair only when a newly acquired '
                                                                             'reference is consumed by the original '
                                                                             'failed criterion or stable exact '
                                                                             'material-claim subject.',
                                                 'taskboard_live_evidence_contract': 'Dependency readback evidence is '
                                                                                     'canonicalized before prompt '
                                                                                     'construction; prompt projection, '
                                                                                     'host binding validation, '
                                                                                     'acceptance indexing, result '
                                                                                     'persistence, and a dedicated '
                                                                                     'manifest-to-body artifact draft '
                                                                                     'share one live ledger identity '
                                                                                     'domain. A control result with '
                                                                                     'sufficient=false cannot become '
                                                                                     'completed through '
                                                                                     'next_board_action=finalize; a '
                                                                                     'sufficient completed draftable '
                                                                                     'manifest may hand '
                                                                                     'framework-owned materialization '
                                                                                     'to the artifact-draft stage '
                                                                                     'without being blocked by '
                                                                                     'semantic remaining_work. '
                                                                                     'Ordinary TaskBoard completion '
                                                                                     'uses the loop finalization '
                                                                                     'decision; a completed leaf-card '
                                                                                     'candidate is not semantic proof '
                                                                                     'by itself and candidate '
                                                                                     'promotion is reserved for an '
                                                                                     'explicit final TaskWorkspace '
                                                                                     'delivery contract; terminal '
                                                                                     'semantic verification is '
                                                                                     'reserved for explicit '
                                                                                     'delivery/capability contracts '
                                                                                     'and deterministic integrity or '
                                                                                     'lifecycle blocks. Ordinary '
                                                                                     'finalizer replan_signal resumes '
                                                                                     'existing repair/evidence cards '
                                                                                     'without a second semantic '
                                                                                     'verdict; blocked/clarify stop, '
                                                                                     'invalid signals cannot accept or '
                                                                                     'schedule work, and inline '
                                                                                     'repairs preserve their output '
                                                                                     'form. Public final answer bodies '
                                                                                     'preserve their full value '
                                                                                     'instead of applying metadata '
                                                                                     'preview truncation. TaskBoard '
                                                                                     'model/control requests expose '
                                                                                     'one complete-body slot, '
                                                                                     'candidate_final_result, and '
                                                                                     'expose artifact_manifest only '
                                                                                     'for a declared final file '
                                                                                     'contract. Ordinary first-card '
                                                                                     'text stays inline even when a '
                                                                                     'legacy response repeats it in '
                                                                                     'artifact_markdown/final_result; '
                                                                                     'field names do not authorize '
                                                                                     'materialization. A planner may '
                                                                                     'choose a relative path when the '
                                                                                     'task requests a file without an '
                                                                                     'exact name; a declared target '
                                                                                     'stages existing complete text '
                                                                                     'without redrafting. Readback '
                                                                                     'cards execute declared scoped '
                                                                                     'Context retrieval and retain '
                                                                                     'locator/body completeness in the '
                                                                                     'existing evidence ledger. '
                                                                                     'Artifact drafting consumes the '
                                                                                     'same settled text result when a '
                                                                                     'non-streaming response supplied '
                                                                                     'no delta; it neither repeats the '
                                                                                     'model request nor revives a '
                                                                                     'discarded partial delta attempt. '
                                                                                     'Shared evidence-binding repair '
                                                                                     'skips model dispatch when its '
                                                                                     'offered-reference projection is '
                                                                                     'empty, preserving existing '
                                                                                     'binding errors and terminal '
                                                                                     'policy.',
                                                 'unified_loop_contract': 'New long_task executions use one mutable '
                                                                          'Markdown checklist and real ActionRuntime '
                                                                          'observations, with no default shape '
                                                                          'planner, card judge or finalizer. Original '
                                                                          'output, final policies, cumulative limits, '
                                                                          'settled long_task_step pause/save/load, '
                                                                          'cancellation and retained-state rework '
                                                                          'remain execution-owned. Explicit required '
                                                                          'Actions and exact deliverable paths are '
                                                                          'checked by Host; failures return to the '
                                                                          'same decision. 4.1.x explicit '
                                                                          'Flat/TaskBoard and legacy task-id recovery '
                                                                          'remain compatibility-only; 4.2 removes '
                                                                          'these entrypoints.'},
                   'skills': {'surface': ['AgentExecution.use_skills',
                                          'AgentExecution.require_skills',
                                          'AgentExecution.use_skills_packs',
                                          'AgentExecution.async_prepare_task_context',
                                          'AgentExecution.async_read_task_context',
                                          'Agent.enable_skill_script_exec',
                                          'Agent.bind_skill_script_action',
                                          'Agent.run_skills_task',
                                          'Agently.skills_executor'],
                              'contract': 'Skills mirror Actions composition: agent.use_skills(..., always=True) '
                                          'declares defaults and AgentExecution.use_skills(...) declares one-run '
                                          'additions. AgentExecution freezes only that exact-revision scope, with '
                                          'empty declarations exposing no global catalog. async_read_task_context '
                                          'binds consumer/phase and accepts an optional string or ContextReadIntent '
                                          'override; run_skills_task is a result-shaped adapter and '
                                          'Agently.skills_executor is management/context compatibility only.'}},
 'public_typing': {'status': 'required',
                   'surface': 'compatibility/public-typing-allowlist.json',
                   'contract': 'New public methods default to typed parameters and returns; Any boundaries require '
                               'explicit allowlist reasons.',
                   'compatibility_policy': 'The allowlist records deliberate Any boundaries; it is not a public-method '
                                           'allowlist.'},
 'long_task_artifact_delivery': {'status': 'implemented',
                                 'release_baseline': '4.1.4.9',
                                 'public_signatures_changed': False,
                                 'contract': 'Action file observations bind physical TaskWorkspace identities; exact '
                                             'final result values select unchanged files for terminal retention. '
                                             'Missing or changed selected files return to the same Loop; unselected '
                                             'private intermediates are cleaned. Native bounded model observations and '
                                             'explicit artifact recall are reused.',
                                 'observation_event_protocol_changed': False,
                                 'forward_line': '4.2 canonical long_task APIs',
                                 'implicit_file_actions': 'Resolve current execution TaskWorkspace at call time; '
                                                          'preserve explicit root/workspace and isolated bindings.',
                                 'quality_boundary': 'File reachability, identity and retention are Host-checked. '
                                                     'Semantic completion, factual quality and visual quality remain '
                                                     'model-dependent; no new automatic semantic judge or guaranteed '
                                                     'quality improvement.'},
 'mcp_compatibility': {'fastmcp_optional': True,
                       'verified_fastmcp_versions': ['3.4.7', '4.1.0'],
                       'schema_fields': 'SDK v2 snake_case with SDK v1 fallback; no camelCase bridge required',
                       'tags': 'Preserve server fastmcp/_fastmcp metadata tags and host tags',
                       'results': 'Preserve empty structured objects, MCP errors and content wire aliases',
                       'managed_client': 'ExecutionResource owns agent-scoped client health and release',
                       'new_interactive_or_background_workflows': False,
                       'public_signatures_changed': False,
                       'observation_event_protocol_changed': False},
 'rerank_capability': {'status': 'in_development',
                       'since': '4.1.4.11',
                       'model_type': 'OpenAICompatible model_type="rerank" targets path_mapping.rerank (default '
                                     '"/rerank")',
                       'protocol': 'Cohere/Jina-shaped /rerank body; not an official OpenAI endpoint, and not '
                                   'available on AnthropicCompatible because the Anthropic Messages API has no rerank '
                                   'endpoint',
                       'request_input': 'prompt input {"query": str, "documents": [str | {"text": str}]}; mixed lists '
                                        'normalize to one shape; invalid input and a missing model fail before '
                                        'dispatch',
                       'default_model': 'none; default_model.rerank stays empty and an explicit model is required',
                       'stream': False,
                       'result': 'get_data() returns the provider results array; original_done carries the full record '
                                 'including usage',
                       'retrieval_seam': 'RecordStore RerankProvider.rank(query, documents, *, top_n); rerank_provider '
                                         '/ rerank_options creation options and '
                                         'RecordStoreRegistry.register_rerank_provider',
                       'builtin_providers': ['callable', 'agent'],
                       'engine_precedence': ['handler', 'provider', 'model'],
                       'drop_policy': 'provider engine reorders only; drops require an explicit budget '
                                      'rerank_score_floor and are reported as rerank_drop',
                       'unscored_candidates': 'keep their original relative order behind scored candidates; never '
                                              'dropped on absent evidence',
                       'degrade': 'provider failure degrades to deterministic order with diagnostics and never falls '
                                  'back to the model engine',
                       'score_semantics': 'provider-owned scale; comparable within one response only, never a '
                                          'cross-model confidence',
                       'observation_protocol_changed': False},
 'maintenance_4_1_4_12': {'yaml_parser': 'Optional safe LibYAML acceleration; Python fallback preserves error '
                                         'diagnostics and installs without LibYAML.',
                          'evidence_validation': 'Anchor normalization is cached within one validation call; evidence '
                                                 'and diagnostics semantics are unchanged.',
                          'mcp_schema': 'Schema conversion preserves caller-owned properties and schema-valued '
                                        'additionalProperties, including shared input/output schemas.',
                          'public_api_changed': False,
                          'runtime_event_protocol_changed': False},
 'maintenance_4_1_4_13': {'structured_stream_final_result': 'Final non-JSON parsing remains authoritative; provisional '
                                                            'field boundaries never overwrite cached parsed data or '
                                                            'output models.',
                          'typed_completion': 'Hybrid, XML and YAML fields reconcile typed final values using existing '
                                              'final_reconciliation metadata; raw boundaries remain provisional.',
                          'json_continuation': 'Existing observed-boundary and synthetic-repair behavior remains '
                                               'unchanged.',
                          'public_api_changed': False,
                          'runtime_event_protocol_changed': False},
 'framework_version': '4.1.4.13'}

def get_current_release_manifest() -> dict[str, Any]:
    return deepcopy(_CURRENT_RELEASE_MANIFEST)


def get_devtools_compatibility_manifest() -> dict[str, Any]:
    manifest = get_current_release_manifest()
    devtools = deepcopy(manifest["companions"]["devtools"])
    devtools["framework_version"] = manifest["framework_version"]
    devtools["release_train"] = manifest["release_train"]
    return devtools


def get_skills_compatibility_manifest() -> dict[str, Any]:
    manifest = get_current_release_manifest()
    skills = deepcopy(manifest["companions"]["skills"])
    skills["framework_version"] = manifest["framework_version"]
    skills["release_train"] = manifest["release_train"]
    return skills


__all__ = [
    "CURRENT_COMPATIBILITY_SCHEMA_VERSION",
    "CURRENT_FRAMEWORK_VERSION",
    "CURRENT_RELEASE_TRAIN",
    "DEVTOOLS_RUNTIME_PROTOCOL",
    "SKILLS_AUTHORING_PROTOCOL",
    "SKILLS_DEVTOOLS_GUIDANCE_PROTOCOL",
    "DOCS_PUBLIC_SURFACE_PROTOCOL",
    "get_current_release_manifest",
    "get_devtools_compatibility_manifest",
    "get_skills_compatibility_manifest",
]
