4.6s	1	0.00s - Debugger warning: It seems that frozen modules are being used, which may
4.6s	2	0.00s - make the debugger miss breakpoints. Please pass -Xfrozen_modules=off
4.6s	3	0.00s - to python to disable frozen modules.
4.6s	4	0.00s - Note: Debugging will proceed. Set PYDEVD_DISABLE_FILE_VALIDATION=1 to disable this validation.
4.9s	5	0.00s - Debugger warning: It seems that frozen modules are being used, which may
4.9s	6	0.00s - make the debugger miss breakpoints. Please pass -Xfrozen_modules=off
4.9s	7	0.00s - to python to disable frozen modules.
4.9s	8	0.00s - Note: Debugging will proceed. Set PYDEVD_DISABLE_FILE_VALIDATION=1 to disable this validation.
5.9s	9	g2p=/kaggle/input/models/bigbag1983/game2player-4b/transformers/default/1
5.9s	10	rerun=False
5.9s	11	wheelhouse=/kaggle/input/datasets/dfranzen/pennyroyal-v253
5.9s	12	flash=/kaggle/input/models/dfranzen/intel-qwen3.8-flash-next-w4a16-autoround/transformers/default/1
5.9s	13	draft=/kaggle/input/models/dfranzen/albucino-qwen3-8-flash-next-drafter/transformers/default/1
8.6s	14	common setup done at 3s
8.8s	15	server interpreter: /usr/bin/python3.12 (3, 12, True)
8.8s	16	Precaching: Started...
17.6s	17	Precaching: loaded 211 files (6.70 GB) in 8.65 seconds.
17.6s	18	
23.3s	19	=== extracting prebuilt SGLang + SM120 cache from /kaggle/input/notebooks/ozertuu/gga-0-397-sglang-cache-builder/sgl-intel-prebuilt.tar.gz ===
108.1s	20	=== extracted in 84.8s ===
109.9s	21	Matching offline bundle already installed at /tmp/sgl-intel/venv
109.9s	22	$ /tmp/sgl-intel/venv/lib/python3.12/site-packages/nvidia/cu13/bin/nvcc --version
109.9s	23	nvcc: NVIDIA (R) Cuda compiler driver
109.9s	24	Copyright (c) 2005-2025 NVIDIA Corporation
109.9s	25	Built on Wed_Aug_20_01:58:59_PM_PDT_2025
109.9s	26	Cuda compilation tools, release 13.0, V13.0.88
109.9s	27	Build cuda_13.0.r13.0/compiler.36424714_0
109.9s	28	Host compiler: g++-13
109.9s	29	$ /tmp/sgl-intel/venv/bin/python -c 'import sglang, torch; print('"'"'sglang'"'"', sglang.__version__, '"'"'| torch'"'"', torch.__version__); assert torch.cuda.is_available(), '"'"'CUDA unavailable'"'"'; print('"'"'GPU:'"'"', torch.cuda.get_device_name(0), '"'"'capability:'"'"', torch.cuda.get_device_capability(0))'
130.0s	30	sglang 0.5.19+gd00d88efc8d6 | torch 2.13.0+cu130
130.0s	31	GPU: NVIDIA RTX PRO 6000 Blackwell Server Edition capability: (12, 0)
130.7s	32	Target: /kaggle/input/models/dfranzen/intel-qwen3.8-flash-next-w4a16-autoround/transformers/default/1 | shards: 38 | PLE dtype: checkpoint default (typically BF16)
130.7s	33	Draft source: /kaggle/input/models/dfranzen/albucino-qwen3-8-flash-next-drafter/transformers/default/1
130.7s	34	SGLang draft view: /tmp/sgl-intel/draft-view-746747f37bf36968 (2 linked weight shards)
131.0s	35	
131.0s	36	/tmp/sgl-intel/venv/bin/sglang serve --model-path /kaggle/input/models/dfranzen/intel-qwen3.8-flash-next-w4a16-autoround/transformers/default/1 --load-format safetensors --model-loader-extra-config '{"enable_multithread_load":false}' --served-model-name flashnext --host 127.0.0.1 --port 8001 --tensor-parallel-size 1 --dtype bfloat16 --quantization auto-round --kv-cache-dtype fp8_e4m3 --mem-fraction-static 0.84 --context-length 32768 --page-size 64 --max-running-requests 2 --chunked-prefill-size 8192 --max-prefill-tokens 16384 --cuda-graph-max-bs-decode 2 --cuda-graph-bs-decode 1 2 --mamba-ssm-dtype bfloat16 --max-mamba-cache-size 16 --mamba-radix-cache-strategy extra_buffer --mamba-track-interval 64 --mamba-backend flashinfer --linear-attn-decode-backend flashinfer --linear-attn-prefill-backend flashinfer --moe-runner-backend auto --ple-offload-embedding --trust-remote-code --mm-feature-transport cpu --image-processor-backend pil --reasoning-parser qwen3 --tool-call-parser qwen3_coder --default-chat-template-kwargs '{"preserve_thinking":true}' --watchdog-timeout 1800 --schedule-policy lpm --warmups structured_output --enable-cache-report --enable-metrics --enable-request-time-stats-logging --weight-loader-prefetch-checkpoints --weight-loader-drop-cache-after-load --chat-template /kaggle/input/models/dfranzen/intel-qwen3.8-flash-next-w4a16-autoround/transformers/default/1/chat_template.jinja --gdn-mtp-cache-mode none --speculative-algorithm NEXTN --speculative-num-steps 3 --speculative-eagle-topk 1 --speculative-num-draft-tokens 4 --speculative-draft-model-path /tmp/sgl-intel/draft-view-746747f37bf36968 --speculative-draft-model-quantization compressed-tensors --speculative-moe-runner-backend auto --speculative-draft-kv-cache-dtype fp8_e4m3 --speculative-accept-threshold-single 1.0 --speculative-accept-threshold-acc 1.0 --speculative-token-map /kaggle/input/datasets/dfranzen/pennyroyal-v253/hot_tokens_64k.pt
131.0s	37	Precaching: Started...
131.0s	38	
131.0s	39	SGLang pid 438 -> /kaggle/working/serve.log (launched at 125s)
131.7s	40	Writing /kaggle/working/o1/o1_perception.py
131.7s	41	Writing /kaggle/working/o1/o1_actions.py
131.7s	42	Writing /kaggle/working/o1/o1_pickers.py
131.7s	43	Writing /kaggle/working/o1/o1_agent.py
131.8s	44	Writing /kaggle/working/solvers/dispatch.py
131.8s	45	Writing /kaggle/working/solvers/__init__.py
131.8s	46	Writing /kaggle/working/solvers/asteroid_capitalist.py
131.8s	47	Writing /kaggle/working/solvers/blarglike.py
131.8s	48	Writing /kaggle/working/solvers/cavebots.py
131.8s	49	Writing /kaggle/working/solvers/generic.py
131.8s	50	Writing /kaggle/working/solvers/off_line.py
131.9s	51	Writing /kaggle/working/scripted_agent.py
576.1s	52	Precaching: loaded 62 files (185.40 GB) in 444.81 seconds.
576.1s	53	
607.8s	54	Flash-Next ready at notebook 600s
607.8s	55	serving at 602s, model=ready
607.8s	56	coach thinking so far: {'calls': 0, 'fallbacks': 0, 'think_chars': 0, 'seconds': 0.0, 'prompt_tokens': 0, 'cached_tokens': 0, 'trims': 0, 'errors': 0, 'think_in_content': 0} | ours: {'reflect': 0, 'ctl_resume': 0, 'ctl_scene_stop': 0, 'fields_rescued': 0}
607.8s	57	[GGA InferenceServer] Loaded agent: Agent
607.8s	58	[GGA InferenceServer] Not a rerun; wrote placeholder /kaggle/working/submission.parquet so this notebook version can be submitted. The scored submission is written by the gateway during the competition rerun.
607.9s	59	Launching G2P-4B async: /tmp/sgl-intel/venv/bin/sglang serve --model-path /kaggle/input/models/bigbag1983/game2player-4b/transformers/default/1 --load-format safetensors --model-loader-extra-config '{"enable_multithread_load":false}' --served-model-name game2player-4b --host 127.0.0.1 --port 8002 --tensor-parallel-size 1 --dtype bfloat16 --kv-cache-dtype fp8_e4m3 --mem-fraction-static 0.7 --context-length 8192 --page-size 64 --max-running-requests 1 --chunked-prefill-size 4096 --max-prefill-tokens 8192 --cuda-graph-max-bs-decode 1 --cuda-graph-bs-decode 1 --mamba-ssm-dtype bfloat16 --max-mamba-cache-size 8 --mamba-radix-cache-strategy extra_buffer --mamba-track-interval 64 --mamba-backend flashinfer --linear-attn-decode-backend flashinfer --linear-attn-prefill-backend flashinfer --trust-remote-code --mm-feature-transport cpu --image-processor-backend pil --reasoning-parser qwen3 --watchdog-timeout 1800 --schedule-policy lpm --enable-cache-report --enable-metrics --enable-request-time-stats-logging --weight-loader-prefetch-checkpoints --weight-loader-drop-cache-after-load --max-total-tokens 16384 --quantization fp8 --chat-template /kaggle/input/models/bigbag1983/game2player-4b/transformers/default/1/chat_template.jinja
607.9s	60	G2P-4B pid 758 -> /kaggle/working/serve_g2p.log (launched at 602s)
759.0s	61	G2P-4B ready at notebook 753s
759.9s	62	bench: g2p state=ready ready_at_s=753.3363182544708
759.9s	63	HW_SNAP: {"tag": "after_servers_ready", "gpu": "NVIDIA RTX PRO 6000 Blackwell Server Edition, 97887, 89335, 7916, 0, 2287, 12481, 108.75, 600.00", "free_mem_gb": 1.33}
759.9s	64	HW_INFO: NVIDIA RTX PRO 6000 Blackwell Server Edition, 5, 16, 38, 580.178.04
759.9s	65	  SMI: ==============NVSMI LOG==============
759.9s	66	  SMI: FB Memory Usage
759.9s	67	  SMI: Total                                          : 97887 MiB
759.9s	68	  SMI: Used                                           : 89335 MiB
759.9s	69	  SMI: Free                                           : 7916 MiB
759.9s	70	  SMI: BAR1 Memory Usage
759.9s	71	  SMI: Total                                          : 131072 MiB
759.9s	72	  SMI: Used                                           : 89336 MiB
759.9s	73	  SMI: Free                                           : 41736 MiB
759.9s	74	  SMI: Conf Compute Protected Memory Usage
759.9s	75	  SMI: Total                                          : 0 MiB
759.9s	76	  SMI: Used                                           : 0 MiB
759.9s	77	  SMI: Free                                           : 0 MiB
759.9s	78	  SMI: Default Power Limit                            : 600.00 W
759.9s	79	  SMI: GPU Memory Power Readings
759.9s	80	  SMI: Default Power Limit                            : N/A
759.9s	81	  SMI: SM                                             : 2287 MHz
759.9s	82	  SMI: Memory                                         : 12481 MHz
759.9s	83	  SMI: Memory                                         : 12481 MHz
759.9s	84	  SMI: Memory                                         : 12481 MHz
759.9s	85	  SMI: Memory                                         : N/A
759.9s	86	  SMI: Max Clocks
759.9s	87	  SMI: SM                                             : 2430 MHz
759.9s	88	  SMI: Memory                                         : 12481 MHz
759.9s	89	  SMI: SM Clock Samples
759.9s	90	  SMI: Memory Clock Samples
763.6s	91	HW_SNAP: {"tag": "after_same_port_overlap", "gpu": "NVIDIA RTX PRO 6000 Blackwell Server Edition, 97887, 89337, 7914, 100, 2287, 12481, 319.02, 600.00", "free_mem_gb": 1.34}
763.6s	92	SAME_PORT_CONC: {"coach": {"s": 3.683, "usage": {"prompt_tokens": 90, "total_tokens": 602, "completion_tokens": 512, "prompt_tokens_details": null, "reasoning_tokens": 515}}, "actors": [{"i": 0, "s": 0.399, "usage": {"prompt_tokens": 29, "total_tokens": 33, "completion_tokens": 4, "prompt_tokens_details": null, "reasoning_tokens": 0}}, {"i": 1, "s": 0.126, "usage": {"prompt_tokens": 29, "total_tokens": 33, "completion_tokens": 4, "prompt_tokens_details": null, "reasoning_tokens": 0}}, {"i": 2, "s": 0.126, "usage": {"prompt_tokens": 29, "total_tokens": 33, "completion_tokens": 4, "prompt_tokens_details": null, "reasoning_tokens": 0}}], "errors": []}
793.9s	93	coach thinking so far: {'calls': 0, 'fallbacks': 0, 'think_chars': 0, 'seconds': 0.0, 'prompt_tokens': 0, 'cached_tokens': 0, 'trims': 0, 'errors': 0, 'think_in_content': 0} | ours: {'reflect': 0, 'ctl_resume': 0, 'ctl_scene_stop': 0, 'fields_rescued': 0}
812.7s	94	coach thinking so far: {'calls': 0, 'fallbacks': 0, 'think_chars': 0, 'seconds': 0.0, 'prompt_tokens': 0, 'cached_tokens': 0, 'trims': 0, 'errors': 0, 'think_in_content': 0} | ours: {'reflect': 0, 'ctl_resume': 0, 'ctl_scene_stop': 0, 'fields_rescued': 0}
812.7s	95	coach thinking so far: {'calls': 0, 'fallbacks': 0, 'think_chars': 0, 'seconds': 0.0, 'prompt_tokens': 0, 'cached_tokens': 0, 'trims': 0, 'errors': 0, 'think_in_content': 0} | ours: {'reflect': 0, 'ctl_resume': 0, 'ctl_scene_stop': 0, 'fields_rescued': 0}
813.0s	96	coach thinking so far: {'calls': 0, 'fallbacks': 0, 'think_chars': 0, 'seconds': 0.0, 'prompt_tokens': 0, 'cached_tokens': 0, 'trims': 0, 'errors': 0, 'think_in_content': 0} | ours: {'reflect': 0, 'ctl_resume': 0, 'ctl_scene_stop': 0, 'fields_rescued': 0}
872.6s	97	bench roads score= 1.0 steps= 152 wall_s= 78.9 ok
888.9s	98	coach thinking so far: {'calls': 3, 'fallbacks': 1, 'think_chars': 19528, 'seconds': 53.18249845504761, 'prompt_tokens': 23674, 'cached_tokens': 0, 'trims': 0, 'errors': 0, 'think_in_content': 0} | ours: {'reflect': 0, 'ctl_resume': 0, 'ctl_scene_stop': 0, 'fields_rescued': 0}
888.9s	99	coach thinking so far: {'calls': 3, 'fallbacks': 1, 'think_chars': 19528, 'seconds': 53.18249845504761, 'prompt_tokens': 23674, 'cached_tokens': 0, 'trims': 0, 'errors': 0, 'think_in_content': 0} | ours: {'reflect': 0, 'ctl_resume': 0, 'ctl_scene_stop': 0, 'fields_rescued': 0}
890.1s	100	coach thinking so far: {'calls': 3, 'fallbacks': 1, 'think_chars': 19528, 'seconds': 53.18249845504761, 'prompt_tokens': 23674, 'cached_tokens': 0, 'trims': 0, 'errors': 0, 'think_in_content': 0} | ours: {'reflect': 0, 'ctl_resume': 0, 'ctl_scene_stop': 0, 'fields_rescued': 0}
948.5s	101	bench pulse score= 0.0625 steps= 249 wall_s= 75.8 ok
964.2s	102	coach thinking so far: {'calls': 11, 'fallbacks': 1, 'think_chars': 38932, 'seconds': 112.53183460235596, 'prompt_tokens': 133818, 'cached_tokens': 19392, 'trims': 0, 'errors': 0, 'think_in_content': 0} | ours: {'reflect': 2, 'ctl_resume': 0, 'ctl_scene_stop': 0, 'fields_rescued': 0, 'stall_frame': 1}
964.2s	103	coach thinking so far: {'calls': 11, 'fallbacks': 1, 'think_chars': 38932, 'seconds': 112.53183460235596, 'prompt_tokens': 133818, 'cached_tokens': 19392, 'trims': 0, 'errors': 0, 'think_in_content': 0} | ours: {'reflect': 2, 'ctl_resume': 0, 'ctl_scene_stop': 0, 'fields_rescued': 0, 'stall_frame': 1}
964.8s	104	coach thinking so far: {'calls': 11, 'fallbacks': 1, 'think_chars': 38932, 'seconds': 112.53183460235596, 'prompt_tokens': 133818, 'cached_tokens': 19392, 'trims': 0, 'errors': 0, 'think_in_content': 0} | ours: {'reflect': 2, 'ctl_resume': 0, 'ctl_scene_stop': 0, 'fields_rescued': 0, 'stall_frame': 1}
1024.8s	105	bench cat_out score= 0.7586206896551724 steps= 51 wall_s= 76.4 ok
1024.8s	106	BENCH_MEAN 0.6070 over 3 games
1029.1s	107	/usr/local/lib/python3.13/dist-packages/mistune.py:435: SyntaxWarning: invalid escape sequence '\|'
1029.1s	108	  cells[i][c] = re.sub('\\\\\|', '|', cell)
1029.3s	109	/usr/local/lib/python3.13/dist-packages/nbconvert/filters/filter_links.py:36: SyntaxWarning: invalid escape sequence '\_'
1029.3s	110	  text = re.sub(r'_', '\_', text) # Escape underscores in display text
1030.5s	111	[NbConvertApp] Converting notebook __notebook__.ipynb to notebook
1030.5s	112	[NbConvertApp] Writing 470285 bytes to __notebook__.ipynb
1032.1s	113	[NbConvertApp] Converting notebook __notebook__.ipynb to html
1033.2s	114	[NbConvertApp] Writing 2179755 bytes to __results__.html 
