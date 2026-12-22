 
4.4s	1	0.00s - Debugger warning: It seems that frozen modules are being used, which may
4.4s	2	0.00s - make the debugger miss breakpoints. Please pass -Xfrozen_modules=off
4.4s	3	0.00s - to python to disable frozen modules.
4.4s	4	0.00s - Note: Debugging will proceed. Set PYDEVD_DISABLE_FILE_VALIDATION=1 to disable this validation.
4.6s	5	0.00s - Debugger warning: It seems that frozen modules are being used, which may
4.6s	6	0.00s - make the debugger miss breakpoints. Please pass -Xfrozen_modules=off
4.6s	7	0.00s - to python to disable frozen modules.
4.6s	8	0.00s - Note: Debugging will proceed. Set PYDEVD_DISABLE_FILE_VALIDATION=1 to disable this validation.
5.6s	9	g2p=/kaggle/input/models/bigbag1983/game2player-4b/transformers/default/1
14.7s	10	rerun=False
14.7s	11	wheelhouse=/kaggle/input/datasets/dfranzen/pennyroyal-v253
14.7s	12	flash=/kaggle/input/models/dfranzen/intel-qwen3.8-flash-next-w4a16-autoround/transformers/default/1
14.7s	13	draft=/kaggle/input/models/dfranzen/albucino-qwen3-8-flash-next-drafter/transformers/default/1
17.0s	14	common setup done at 12s
17.2s	15	server interpreter: /usr/bin/python3.12 (3, 12, True)
17.2s	16	Precaching: Started...
20.1s	17	Precaching: loaded 211 files (6.70 GB) in 2.81 seconds.
20.1s	18	
21.3s	19	=== extracting prebuilt SGLang + SM120 cache from /kaggle/input/notebooks/ozertuu/gga-0-397-sglang-cache-builder/sgl-intel-prebuilt.tar.gz ===
102.8s	20	=== extracted in 81.5s ===
102.8s	21	Matching offline bundle already installed at /tmp/sgl-intel/venv
102.8s	22	$ /tmp/sgl-intel/venv/lib/python3.12/site-packages/nvidia/cu13/bin/nvcc --version
102.8s	23	nvcc: NVIDIA (R) Cuda compiler driver
102.8s	24	Copyright (c) 2005-2025 NVIDIA Corporation
102.8s	25	Built on Wed_Aug_20_01:58:59_PM_PDT_2025
102.8s	26	Cuda compilation tools, release 13.0, V13.0.88
102.8s	27	Build cuda_13.0.r13.0/compiler.36424714_0
102.8s	28	Host compiler: g++-13
102.8s	29	$ /tmp/sgl-intel/venv/bin/python -c 'import sglang, torch; print('"'"'sglang'"'"', sglang.__version__, '"'"'| torch'"'"', torch.__version__); assert torch.cuda.is_available(), '"'"'CUDA unavailable'"'"'; print('"'"'GPU:'"'"', torch.cuda.get_device_name(0), '"'"'capability:'"'"', torch.cuda.get_device_capability(0))'
111.6s	30	sglang 0.5.19+gd00d88efc8d6 | torch 2.13.0+cu130
111.6s	31	GPU: NVIDIA RTX PRO 6000 Blackwell Server Edition capability: (12, 0)
112.1s	32	Target: /kaggle/input/models/dfranzen/intel-qwen3.8-flash-next-w4a16-autoround/transformers/default/1 | shards: 38 | PLE dtype: checkpoint default (typically BF16)
112.1s	33	Draft source: /kaggle/input/models/dfranzen/albucino-qwen3-8-flash-next-drafter/transformers/default/1
112.1s	34	SGLang draft view: /tmp/sgl-intel/draft-view-746747f37bf36968 (2 linked weight shards)
112.1s	35	
112.1s	36	/tmp/sgl-intel/venv/bin/sglang serve --model-path /kaggle/input/models/dfranzen/intel-qwen3.8-flash-next-w4a16-autoround/transformers/default/1 --load-format safetensors --model-loader-extra-config '{"enable_multithread_load":false}' --served-model-name flashnext --host 127.0.0.1 --port 8001 --tensor-parallel-size 1 --dtype bfloat16 --quantization auto-round --kv-cache-dtype fp8_e4m3 --mem-fraction-static 0.84 --context-length 32768 --page-size 64 --max-running-requests 1 --chunked-prefill-size 8192 --max-prefill-tokens 16384 --cuda-graph-max-bs-decode 1 --cuda-graph-bs-decode 1 --mamba-ssm-dtype bfloat16 --max-mamba-cache-size 8 --mamba-radix-cache-strategy extra_buffer --mamba-track-interval 64 --mamba-backend flashinfer --linear-attn-decode-backend flashinfer --linear-attn-prefill-backend flashinfer --moe-runner-backend auto --ple-offload-embedding --trust-remote-code --mm-feature-transport cpu --image-processor-backend pil --reasoning-parser qwen3 --tool-call-parser qwen3_coder --default-chat-template-kwargs '{"preserve_thinking":true}' --watchdog-timeout 1800 --schedule-policy lpm --warmups structured_output --enable-cache-report --enable-metrics --enable-request-time-stats-logging --weight-loader-prefetch-checkpoints --weight-loader-drop-cache-after-load --chat-template /kaggle/input/models/dfranzen/intel-qwen3.8-flash-next-w4a16-autoround/transformers/default/1/chat_template.jinja --gdn-mtp-cache-mode none --speculative-algorithm NEXTN --speculative-num-steps 3 --speculative-eagle-topk 1 --speculative-num-draft-tokens 4 --speculative-draft-model-path /tmp/sgl-intel/draft-view-746747f37bf36968 --speculative-draft-model-quantization compressed-tensors --speculative-moe-runner-backend auto --speculative-draft-kv-cache-dtype fp8_e4m3 --speculative-accept-threshold-single 1.0 --speculative-accept-threshold-acc 1.0 --speculative-token-map /kaggle/input/datasets/dfranzen/pennyroyal-v253/hot_tokens_64k.pt
112.1s	37	Precaching: Started...
112.1s	38	
112.1s	39	SGLang pid 438 -> /kaggle/working/serve.log (launched at 107s)
112.7s	40	Writing /kaggle/working/o1/o1_perception.py
112.7s	41	Writing /kaggle/working/o1/o1_actions.py
112.7s	42	Writing /kaggle/working/o1/o1_pickers.py
112.7s	43	Writing /kaggle/working/o1/o1_agent.py
112.7s	44	Writing /kaggle/working/solvers/dispatch.py
112.8s	45	Writing /kaggle/working/solvers/__init__.py
112.8s	46	Writing /kaggle/working/solvers/asteroid_capitalist.py
112.8s	47	Writing /kaggle/working/solvers/blarglike.py
112.8s	48	Writing /kaggle/working/solvers/cavebots.py
112.8s	49	Writing /kaggle/working/solvers/generic.py
112.8s	50	Writing /kaggle/working/solvers/off_line.py
112.8s	51	Writing /kaggle/working/scripted_agent.py
396.5s	52	Precaching: loaded 62 files (185.40 GB) in 284.17 seconds.
396.5s	53	
428.3s	54	Flash-Next ready at notebook 421s
428.3s	55	serving at 423s, model=ready
428.3s	56	coach thinking so far: {'calls': 0, 'fallbacks': 0, 'think_chars': 0, 'seconds': 0.0, 'prompt_tokens': 0, 'cached_tokens': 0, 'trims': 0, 'errors': 0, 'think_in_content': 0} | ours: {'reflect': 0, 'ctl_resume': 0, 'ctl_scene_stop': 0, 'fields_rescued': 0}
428.3s	57	[GGA InferenceServer] Loaded agent: Agent
428.3s	58	[GGA InferenceServer] Not a rerun; wrote placeholder /kaggle/working/submission.parquet so this notebook version can be submitted. The scored submission is written by the gateway during the competition rerun.
428.3s	59	Launching G2P-4B async: /tmp/sgl-intel/venv/bin/sglang serve --model-path /kaggle/input/models/bigbag1983/game2player-4b/transformers/default/1 --load-format safetensors --model-loader-extra-config '{"enable_multithread_load":false}' --served-model-name game2player-4b --host 127.0.0.1 --port 8002 --tensor-parallel-size 1 --dtype bfloat16 --kv-cache-dtype fp8_e4m3 --mem-fraction-static 0.7 --context-length 8192 --page-size 64 --max-running-requests 1 --chunked-prefill-size 4096 --max-prefill-tokens 8192 --cuda-graph-max-bs-decode 1 --cuda-graph-bs-decode 1 --mamba-ssm-dtype bfloat16 --max-mamba-cache-size 8 --mamba-radix-cache-strategy extra_buffer --mamba-track-interval 64 --mamba-backend flashinfer --linear-attn-decode-backend flashinfer --linear-attn-prefill-backend flashinfer --trust-remote-code --mm-feature-transport cpu --image-processor-backend pil --reasoning-parser qwen3 --watchdog-timeout 1800 --schedule-policy lpm --enable-cache-report --enable-metrics --enable-request-time-stats-logging --weight-loader-prefetch-checkpoints --weight-loader-drop-cache-after-load --quantization fp8 --chat-template /kaggle/input/models/bigbag1983/game2player-4b/transformers/default/1/chat_template.jinja
428.3s	60	G2P-4B pid 762 -> /kaggle/working/serve_g2p.log (launched at 423s)
611.5s	61	G2P-4B ready at notebook 606s
612.3s	62	bench: g2p state=ready ready_at_s=606.0561668872833
634.8s	63	coach thinking so far: {'calls': 0, 'fallbacks': 0, 'think_chars': 0, 'seconds': 0.0, 'prompt_tokens': 0, 'cached_tokens': 0, 'trims': 0, 'errors': 0, 'think_in_content': 0} | ours: {'reflect': 0, 'ctl_resume': 0, 'ctl_scene_stop': 0, 'fields_rescued': 0}
654.4s	64	coach thinking so far: {'calls': 0, 'fallbacks': 0, 'think_chars': 0, 'seconds': 0.0, 'prompt_tokens': 0, 'cached_tokens': 0, 'trims': 0, 'errors': 0, 'think_in_content': 0} | ours: {'reflect': 0, 'ctl_resume': 0, 'ctl_scene_stop': 0, 'fields_rescued': 0}
654.4s	65	coach thinking so far: {'calls': 0, 'fallbacks': 0, 'think_chars': 0, 'seconds': 0.0, 'prompt_tokens': 0, 'cached_tokens': 0, 'trims': 0, 'errors': 0, 'think_in_content': 0} | ours: {'reflect': 0, 'ctl_resume': 0, 'ctl_scene_stop': 0, 'fields_rescued': 0}
657.9s	66	coach thinking so far: {'calls': 0, 'fallbacks': 0, 'think_chars': 0, 'seconds': 0.0, 'prompt_tokens': 0, 'cached_tokens': 0, 'trims': 0, 'errors': 0, 'think_in_content': 0} | ours: {'reflect': 0, 'ctl_resume': 0, 'ctl_scene_stop': 0, 'fields_rescued': 0}
774.5s	67	bench lovely_drive score= 0.5882352941176471 steps= 410 wall_s= 139.9 ok
791.1s	68	coach thinking so far: {'calls': 7, 'fallbacks': 2, 'think_chars': 38251, 'seconds': 119.62304162979126, 'prompt_tokens': 119001, 'cached_tokens': 20672, 'trims': 1, 'errors': 0, 'think_in_content': 0} | ours: {'reflect': 1, 'ctl_resume': 0, 'ctl_scene_stop': 0, 'fields_rescued': 0}
791.1s	69	coach thinking so far: {'calls': 7, 'fallbacks': 2, 'think_chars': 38251, 'seconds': 119.62304162979126, 'prompt_tokens': 119001, 'cached_tokens': 20672, 'trims': 1, 'errors': 0, 'think_in_content': 0} | ours: {'reflect': 1, 'ctl_resume': 0, 'ctl_scene_stop': 0, 'fields_rescued': 0}
791.3s	70	coach thinking so far: {'calls': 7, 'fallbacks': 2, 'think_chars': 38251, 'seconds': 119.62304162979126, 'prompt_tokens': 119001, 'cached_tokens': 20672, 'trims': 1, 'errors': 0, 'think_in_content': 0} | ours: {'reflect': 1, 'ctl_resume': 0, 'ctl_scene_stop': 0, 'fields_rescued': 0}
822.1s	71	actor error: TimeoutError('timed out')
910.9s	72	bench roads score= 1.0 steps= 409 wall_s= 136.4 ok
926.7s	73	coach thinking so far: {'calls': 15, 'fallbacks': 4, 'think_chars': 68412, 'seconds': 226.0696315765381, 'prompt_tokens': 253964, 'cached_tokens': 30976, 'trims': 2, 'errors': 0, 'think_in_content': 0} | ours: {'reflect': 4, 'ctl_resume': 0, 'ctl_scene_stop': 0, 'fields_rescued': 0}
926.7s	74	coach thinking so far: {'calls': 15, 'fallbacks': 4, 'think_chars': 68412, 'seconds': 226.0696315765381, 'prompt_tokens': 253964, 'cached_tokens': 30976, 'trims': 2, 'errors': 0, 'think_in_content': 0} | ours: {'reflect': 4, 'ctl_resume': 0, 'ctl_scene_stop': 0, 'fields_rescued': 0}
936.7s	75	coach thinking so far: {'calls': 15, 'fallbacks': 4, 'think_chars': 68412, 'seconds': 226.0696315765381, 'prompt_tokens': 253964, 'cached_tokens': 30976, 'trims': 2, 'errors': 0, 'think_in_content': 0} | ours: {'reflect': 4, 'ctl_resume': 0, 'ctl_scene_stop': 0, 'fields_rescued': 0}
984.3s	76	actor error: TimeoutError('timed out')
1004.1s	77	actor error: TimeoutError('timed out')
1024.7s	78	actor error: TimeoutError('timed out')
1046.8s	79	bench glitched_15 score= 0.0 steps= 79 wall_s= 135.9 ok
1064.5s	80	coach thinking so far: {'calls': 22, 'fallbacks': 7, 'think_chars': 106795, 'seconds': 327.3771028518677, 'prompt_tokens': 360897, 'cached_tokens': 34880, 'trims': 3, 'errors': 0, 'think_in_content': 0} | ours: {'reflect': 7, 'ctl_resume': 0, 'ctl_scene_stop': 0, 'fields_rescued': 0, 'stall_frame': 1}
1064.5s	81	coach thinking so far: {'calls': 22, 'fallbacks': 7, 'think_chars': 106795, 'seconds': 327.3771028518677, 'prompt_tokens': 360897, 'cached_tokens': 34880, 'trims': 3, 'errors': 0, 'think_in_content': 0} | ours: {'reflect': 7, 'ctl_resume': 0, 'ctl_scene_stop': 0, 'fields_rescued': 0, 'stall_frame': 1}
1066.9s	82	coach thinking so far: {'calls': 22, 'fallbacks': 7, 'think_chars': 106795, 'seconds': 327.3771028518677, 'prompt_tokens': 360897, 'cached_tokens': 34880, 'trims': 3, 'errors': 0, 'think_in_content': 0} | ours: {'reflect': 7, 'ctl_resume': 0, 'ctl_scene_stop': 0, 'fields_rescued': 0, 'stall_frame': 1}
1184.7s	83	bench terraform score= 0.7228915662650602 steps= 99 wall_s= 137.9 ok
1200.4s	84	coach thinking so far: {'calls': 32, 'fallbacks': 7, 'think_chars': 131556, 'seconds': 440.76975297927856, 'prompt_tokens': 529481, 'cached_tokens': 60928, 'trims': 3, 'errors': 0, 'think_in_content': 0} | ours: {'reflect': 8, 'ctl_resume': 0, 'ctl_scene_stop': 0, 'fields_rescued': 0, 'stall_frame': 1}
1200.4s	85	coach thinking so far: {'calls': 32, 'fallbacks': 7, 'think_chars': 131556, 'seconds': 440.76975297927856, 'prompt_tokens': 529481, 'cached_tokens': 60928, 'trims': 3, 'errors': 0, 'think_in_content': 0} | ours: {'reflect': 8, 'ctl_resume': 0, 'ctl_scene_stop': 0, 'fields_rescued': 0, 'stall_frame': 1}
1210.4s	86	coach thinking so far: {'calls': 32, 'fallbacks': 7, 'think_chars': 131556, 'seconds': 440.76975297927856, 'prompt_tokens': 529481, 'cached_tokens': 60928, 'trims': 3, 'errors': 0, 'think_in_content': 0} | ours: {'reflect': 8, 'ctl_resume': 0, 'ctl_scene_stop': 0, 'fields_rescued': 0, 'stall_frame': 1}
1226.5s	87	actor error: TimeoutError('timed out')
1252.5s	88	actor error: TimeoutError('timed out')
1279.3s	89	actor error: TimeoutError('timed out')
1307.3s	90	actor error: TimeoutError('timed out')
1320.6s	91	bench falling_down score= 0.3235294117647059 steps= 65 wall_s= 136.0 ok
1336.3s	92	coach thinking so far: {'calls': 36, 'fallbacks': 11, 'think_chars': 171141, 'seconds': 548.6684651374817, 'prompt_tokens': 580641, 'cached_tokens': 63488, 'trims': 3, 'errors': 0, 'think_in_content': 0} | ours: {'reflect': 9, 'ctl_resume': 0, 'ctl_scene_stop': 0, 'fields_rescued': 0, 'stall_frame': 1}
1336.3s	93	coach thinking so far: {'calls': 36, 'fallbacks': 11, 'think_chars': 171141, 'seconds': 548.6684651374817, 'prompt_tokens': 580641, 'cached_tokens': 63488, 'trims': 3, 'errors': 0, 'think_in_content': 0} | ours: {'reflect': 9, 'ctl_resume': 0, 'ctl_scene_stop': 0, 'fields_rescued': 0, 'stall_frame': 1}
1336.9s	94	coach thinking so far: {'calls': 36, 'fallbacks': 11, 'think_chars': 171141, 'seconds': 548.6684651374817, 'prompt_tokens': 580641, 'cached_tokens': 63488, 'trims': 3, 'errors': 0, 'think_in_content': 0} | ours: {'reflect': 9, 'ctl_resume': 0, 'ctl_scene_stop': 0, 'fields_rescued': 0, 'stall_frame': 1}
1352.4s	95	actor error: TimeoutError('timed out')
1456.6s	96	bench cat_out score= 1.0 steps= 223 wall_s= 135.9 ok
1472.3s	97	coach thinking so far: {'calls': 40, 'fallbacks': 14, 'think_chars': 206599, 'seconds': 666.377658367157, 'prompt_tokens': 633856, 'cached_tokens': 70464, 'trims': 3, 'errors': 0, 'think_in_content': 0} | ours: {'reflect': 11, 'ctl_resume': 0, 'ctl_scene_stop': 0, 'fields_rescued': 0, 'stall_frame': 1}
1472.3s	98	coach thinking so far: {'calls': 40, 'fallbacks': 14, 'think_chars': 206599, 'seconds': 666.377658367157, 'prompt_tokens': 633856, 'cached_tokens': 70464, 'trims': 3, 'errors': 0, 'think_in_content': 0} | ours: {'reflect': 11, 'ctl_resume': 0, 'ctl_scene_stop': 0, 'fields_rescued': 0, 'stall_frame': 1}
1475.9s	99	coach thinking so far: {'calls': 40, 'fallbacks': 14, 'think_chars': 206599, 'seconds': 666.377658367157, 'prompt_tokens': 633856, 'cached_tokens': 70464, 'trims': 3, 'errors': 0, 'think_in_content': 0} | ours: {'reflect': 11, 'ctl_resume': 0, 'ctl_scene_stop': 0, 'fields_rescued': 0, 'stall_frame': 1}
1492.4s	100	actor error: TimeoutError('timed out')
1529.2s	101	actor error: TimeoutError('timed out')
1594.5s	102	bench bridge_the_gap score= 1.0 steps= 153 wall_s= 137.9 ok
1610.3s	103	coach thinking so far: {'calls': 48, 'fallbacks': 15, 'think_chars': 234535, 'seconds': 745.2295916080475, 'prompt_tokens': 765302, 'cached_tokens': 70464, 'trims': 3, 'errors': 0, 'think_in_content': 0} | ours: {'reflect': 16, 'ctl_resume': 0, 'ctl_scene_stop': 0, 'fields_rescued': 0, 'stall_frame': 3, 'stagnation': 1}
1610.3s	104	coach thinking so far: {'calls': 48, 'fallbacks': 15, 'think_chars': 234535, 'seconds': 745.2295916080475, 'prompt_tokens': 765302, 'cached_tokens': 70464, 'trims': 3, 'errors': 0, 'think_in_content': 0} | ours: {'reflect': 16, 'ctl_resume': 0, 'ctl_scene_stop': 0, 'fields_rescued': 0, 'stall_frame': 3, 'stagnation': 1}
1610.9s	105	coach thinking so far: {'calls': 48, 'fallbacks': 15, 'think_chars': 234535, 'seconds': 745.2295916080475, 'prompt_tokens': 765302, 'cached_tokens': 70464, 'trims': 3, 'errors': 0, 'think_in_content': 0} | ours: {'reflect': 16, 'ctl_resume': 0, 'ctl_scene_stop': 0, 'fields_rescued': 0, 'stall_frame': 3, 'stagnation': 1}
1729.9s	106	bench gauntlet_13c score= 1.0 steps= 326 wall_s= 135.4 ok
1746.2s	107	coach thinking so far: {'calls': 55, 'fallbacks': 16, 'think_chars': 266032, 'seconds': 861.6965923309326, 'prompt_tokens': 890583, 'cached_tokens': 87424, 'trims': 4, 'errors': 0, 'think_in_content': 0} | ours: {'reflect': 16, 'ctl_resume': 0, 'ctl_scene_stop': 1, 'fields_rescued': 0, 'stall_frame': 3, 'stagnation': 1}
1746.2s	108	coach thinking so far: {'calls': 55, 'fallbacks': 16, 'think_chars': 266032, 'seconds': 861.6965923309326, 'prompt_tokens': 890583, 'cached_tokens': 87424, 'trims': 4, 'errors': 0, 'think_in_content': 0} | ours: {'reflect': 16, 'ctl_resume': 0, 'ctl_scene_stop': 1, 'fields_rescued': 0, 'stall_frame': 3, 'stagnation': 1}
1755.5s	109	coach thinking so far: {'calls': 55, 'fallbacks': 16, 'think_chars': 266032, 'seconds': 861.6965923309326, 'prompt_tokens': 890583, 'cached_tokens': 87424, 'trims': 4, 'errors': 0, 'think_in_content': 0} | ours: {'reflect': 16, 'ctl_resume': 0, 'ctl_scene_stop': 1, 'fields_rescued': 0, 'stall_frame': 3, 'stagnation': 1}
1866.3s	110	bench lazer_car score= 0.49255952380952384 steps= 491 wall_s= 136.4 ok
1883.7s	111	coach thinking so far: {'calls': 63, 'fallbacks': 17, 'think_chars': 295692, 'seconds': 959.2291915416718, 'prompt_tokens': 1028015, 'cached_tokens': 111616, 'trims': 5, 'errors': 0, 'think_in_content': 0} | ours: {'reflect': 17, 'ctl_resume': 0, 'ctl_scene_stop': 1, 'fields_rescued': 0, 'stall_frame': 3, 'stagnation': 2}
1883.7s	112	coach thinking so far: {'calls': 63, 'fallbacks': 17, 'think_chars': 295692, 'seconds': 959.2291915416718, 'prompt_tokens': 1028015, 'cached_tokens': 111616, 'trims': 5, 'errors': 0, 'think_in_content': 0} | ours: {'reflect': 17, 'ctl_resume': 0, 'ctl_scene_stop': 1, 'fields_rescued': 0, 'stall_frame': 3, 'stagnation': 2}
1887.9s	113	coach thinking so far: {'calls': 63, 'fallbacks': 17, 'think_chars': 295692, 'seconds': 959.2291915416718, 'prompt_tokens': 1028015, 'cached_tokens': 111616, 'trims': 5, 'errors': 0, 'think_in_content': 0} | ours: {'reflect': 17, 'ctl_resume': 0, 'ctl_scene_stop': 1, 'fields_rescued': 0, 'stall_frame': 3, 'stagnation': 2}
1904.0s	114	actor error: TimeoutError('timed out')
2003.7s	115	bench rainbow_dash score= 1.0 steps= 362 wall_s= 137.4 ok
2019.6s	116	coach thinking so far: {'calls': 71, 'fallbacks': 19, 'think_chars': 333161, 'seconds': 1072.937740802765, 'prompt_tokens': 1166608, 'cached_tokens': 126976, 'trims': 6, 'errors': 0, 'think_in_content': 0} | ours: {'reflect': 20, 'ctl_resume': 0, 'ctl_scene_stop': 1, 'fields_rescued': 0, 'stall_frame': 5, 'stagnation': 2}
2019.6s	117	coach thinking so far: {'calls': 71, 'fallbacks': 19, 'think_chars': 333161, 'seconds': 1072.937740802765, 'prompt_tokens': 1166608, 'cached_tokens': 126976, 'trims': 6, 'errors': 0, 'think_in_content': 0} | ours: {'reflect': 20, 'ctl_resume': 0, 'ctl_scene_stop': 1, 'fields_rescued': 0, 'stall_frame': 5, 'stagnation': 2}
2020.2s	118	coach thinking so far: {'calls': 71, 'fallbacks': 19, 'think_chars': 333161, 'seconds': 1072.937740802765, 'prompt_tokens': 1166608, 'cached_tokens': 126976, 'trims': 6, 'errors': 0, 'think_in_content': 0} | ours: {'reflect': 20, 'ctl_resume': 0, 'ctl_scene_stop': 1, 'fields_rescued': 0, 'stall_frame': 5, 'stagnation': 2}
2146.6s	119	bench super_section score= 1.0 steps= 322 wall_s= 142.9 ok
2162.3s	120	coach thinking so far: {'calls': 78, 'fallbacks': 21, 'think_chars': 369012, 'seconds': 1196.561336517334, 'prompt_tokens': 1292205, 'cached_tokens': 141056, 'trims': 7, 'errors': 0, 'think_in_content': 0} | ours: {'reflect': 24, 'ctl_resume': 0, 'ctl_scene_stop': 1, 'fields_rescued': 0, 'stall_frame': 5, 'stagnation': 2}
2162.3s	121	coach thinking so far: {'calls': 78, 'fallbacks': 21, 'think_chars': 369012, 'seconds': 1196.561336517334, 'prompt_tokens': 1292205, 'cached_tokens': 141056, 'trims': 7, 'errors': 0, 'think_in_content': 0} | ours: {'reflect': 24, 'ctl_resume': 0, 'ctl_scene_stop': 1, 'fields_rescued': 0, 'stall_frame': 5, 'stagnation': 2}
2162.3s	122	coach thinking so far: {'calls': 78, 'fallbacks': 21, 'think_chars': 369012, 'seconds': 1196.561336517334, 'prompt_tokens': 1292205, 'cached_tokens': 141056, 'trims': 7, 'errors': 0, 'think_in_content': 0} | ours: {'reflect': 24, 'ctl_resume': 0, 'ctl_scene_stop': 1, 'fields_rescued': 0, 'stall_frame': 5, 'stagnation': 2}
2178.5s	123	actor error: TimeoutError('timed out')
2282.0s	124	bench hyperspace score= 0.0 steps= 479 wall_s= 135.4 ok
2297.7s	125	coach thinking so far: {'calls': 84, 'fallbacks': 25, 'think_chars': 411710, 'seconds': 1322.9660115242004, 'prompt_tokens': 1392193, 'cached_tokens': 141056, 'trims': 8, 'errors': 0, 'think_in_content': 0} | ours: {'reflect': 26, 'ctl_resume': 0, 'ctl_scene_stop': 1, 'fields_rescued': 0, 'stall_frame': 5, 'stagnation': 3}
2297.7s	126	coach thinking so far: {'calls': 84, 'fallbacks': 25, 'think_chars': 411710, 'seconds': 1322.9660115242004, 'prompt_tokens': 1392193, 'cached_tokens': 141056, 'trims': 8, 'errors': 0, 'think_in_content': 0} | ours: {'reflect': 26, 'ctl_resume': 0, 'ctl_scene_stop': 1, 'fields_rescued': 0, 'stall_frame': 5, 'stagnation': 3}
2307.7s	127	coach thinking so far: {'calls': 84, 'fallbacks': 25, 'think_chars': 411710, 'seconds': 1322.9660115242004, 'prompt_tokens': 1392193, 'cached_tokens': 141056, 'trims': 8, 'errors': 0, 'think_in_content': 0} | ours: {'reflect': 26, 'ctl_resume': 0, 'ctl_scene_stop': 1, 'fields_rescued': 0, 'stall_frame': 5, 'stagnation': 3}
2323.8s	128	actor error: TimeoutError('timed out')
2341.4s	129	actor error: TimeoutError('timed out')
2365.8s	130	actor error: TimeoutError('timed out')
2391.6s	131	actor error: TimeoutError('timed out')
2418.4s	132	bench dive_and_pick score= 0.6666666666666666 steps= 74 wall_s= 136.4 ok
2434.3s	133	coach thinking so far: {'calls': 90, 'fallbacks': 27, 'think_chars': 450180, 'seconds': 1426.2253501415253, 'prompt_tokens': 1490181, 'cached_tokens': 145024, 'trims': 8, 'errors': 0, 'think_in_content': 0} | ours: {'reflect': 29, 'ctl_resume': 0, 'ctl_scene_stop': 1, 'fields_rescued': 0, 'stall_frame': 7, 'stagnation': 3}
2434.3s	134	coach thinking so far: {'calls': 90, 'fallbacks': 27, 'think_chars': 450180, 'seconds': 1426.2253501415253, 'prompt_tokens': 1490181, 'cached_tokens': 145024, 'trims': 8, 'errors': 0, 'think_in_content': 0} | ours: {'reflect': 29, 'ctl_resume': 0, 'ctl_scene_stop': 1, 'fields_rescued': 0, 'stall_frame': 7, 'stagnation': 3}
2435.3s	135	coach thinking so far: {'calls': 90, 'fallbacks': 27, 'think_chars': 450180, 'seconds': 1426.2253501415253, 'prompt_tokens': 1490181, 'cached_tokens': 145024, 'trims': 8, 'errors': 0, 'think_in_content': 0} | ours: {'reflect': 29, 'ctl_resume': 0, 'ctl_scene_stop': 1, 'fields_rescued': 0, 'stall_frame': 7, 'stagnation': 3}
2532.2s	136	actor error: TimeoutError('timed out')
2555.0s	137	bench far_from_ground_control score= 0.55546875 steps= 291 wall_s= 136.6 ok
2571.1s	138	coach thinking so far: {'calls': 97, 'fallbacks': 28, 'think_chars': 489350, 'seconds': 1531.3026883602142, 'prompt_tokens': 1605396, 'cached_tokens': 151552, 'trims': 8, 'errors': 0, 'think_in_content': 0} | ours: {'reflect': 31, 'ctl_resume': 0, 'ctl_scene_stop': 1, 'fields_rescued': 0, 'stall_frame': 8, 'stagnation': 3}
2571.1s	139	coach thinking so far: {'calls': 97, 'fallbacks': 28, 'think_chars': 489350, 'seconds': 1531.3026883602142, 'prompt_tokens': 1605396, 'cached_tokens': 151552, 'trims': 8, 'errors': 0, 'think_in_content': 0} | ours: {'reflect': 31, 'ctl_resume': 0, 'ctl_scene_stop': 1, 'fields_rescued': 0, 'stall_frame': 8, 'stagnation': 3}
2571.7s	140	coach thinking so far: {'calls': 97, 'fallbacks': 28, 'think_chars': 489350, 'seconds': 1531.3026883602142, 'prompt_tokens': 1605396, 'cached_tokens': 151552, 'trims': 8, 'errors': 0, 'think_in_content': 0} | ours: {'reflect': 31, 'ctl_resume': 0, 'ctl_scene_stop': 1, 'fields_rescued': 0, 'stall_frame': 8, 'stagnation': 3}
2725.9s	141	bench backspace_figadore score= 0.25 steps= 525 wall_s= 170.9 ok
2741.6s	142	coach thinking so far: {'calls': 113, 'fallbacks': 28, 'think_chars': 522510, 'seconds': 1666.1319227218628, 'prompt_tokens': 1916870, 'cached_tokens': 193664, 'trims': 10, 'errors': 0, 'think_in_content': 0} | ours: {'reflect': 33, 'ctl_resume': 0, 'ctl_scene_stop': 1, 'fields_rescued': 0, 'stall_frame': 8, 'stagnation': 6}
2741.6s	143	coach thinking so far: {'calls': 113, 'fallbacks': 28, 'think_chars': 522510, 'seconds': 1666.1319227218628, 'prompt_tokens': 1916870, 'cached_tokens': 193664, 'trims': 10, 'errors': 0, 'think_in_content': 0} | ours: {'reflect': 33, 'ctl_resume': 0, 'ctl_scene_stop': 1, 'fields_rescued': 0, 'stall_frame': 8, 'stagnation': 6}
2744.2s	144	coach thinking so far: {'calls': 113, 'fallbacks': 28, 'think_chars': 522510, 'seconds': 1666.1319227218628, 'prompt_tokens': 1916870, 'cached_tokens': 193664, 'trims': 10, 'errors': 0, 'think_in_content': 0} | ours: {'reflect': 33, 'ctl_resume': 0, 'ctl_scene_stop': 1, 'fields_rescued': 0, 'stall_frame': 8, 'stagnation': 6}
2861.3s	145	bench boing_kat score= 1.0 steps= 437 wall_s= 135.4 ok
2877.1s	146	coach thinking so far: {'calls': 121, 'fallbacks': 29, 'think_chars': 556763, 'seconds': 1782.430424451828, 'prompt_tokens': 2050526, 'cached_tokens': 212928, 'trims': 11, 'errors': 0, 'think_in_content': 0} | ours: {'reflect': 38, 'ctl_resume': 0, 'ctl_scene_stop': 1, 'fields_rescued': 0, 'stall_frame': 8, 'stagnation': 6}
2877.1s	147	coach thinking so far: {'calls': 121, 'fallbacks': 29, 'think_chars': 556763, 'seconds': 1782.430424451828, 'prompt_tokens': 2050526, 'cached_tokens': 212928, 'trims': 11, 'errors': 0, 'think_in_content': 0} | ours: {'reflect': 38, 'ctl_resume': 0, 'ctl_scene_stop': 1, 'fields_rescued': 0, 'stall_frame': 8, 'stagnation': 6}
2877.7s	148	coach thinking so far: {'calls': 121, 'fallbacks': 29, 'think_chars': 556763, 'seconds': 1782.430424451828, 'prompt_tokens': 2050526, 'cached_tokens': 212928, 'trims': 11, 'errors': 0, 'think_in_content': 0} | ours: {'reflect': 38, 'ctl_resume': 0, 'ctl_scene_stop': 1, 'fields_rescued': 0, 'stall_frame': 8, 'stagnation': 6}
3004.2s	149	bench captain_katamov score= 0.03125 steps= 117 wall_s= 142.9 ok
3019.9s	150	coach thinking so far: {'calls': 129, 'fallbacks': 29, 'think_chars': 581598, 'seconds': 1881.5133564472198, 'prompt_tokens': 2151869, 'cached_tokens': 235584, 'trims': 11, 'errors': 0, 'think_in_content': 0} | ours: {'reflect': 40, 'ctl_resume': 0, 'ctl_scene_stop': 1, 'fields_rescued': 0, 'stall_frame': 8, 'stagnation': 9}
3019.9s	151	coach thinking so far: {'calls': 129, 'fallbacks': 29, 'think_chars': 581598, 'seconds': 1881.5133564472198, 'prompt_tokens': 2151869, 'cached_tokens': 235584, 'trims': 11, 'errors': 0, 'think_in_content': 0} | ours: {'reflect': 40, 'ctl_resume': 0, 'ctl_scene_stop': 1, 'fields_rescued': 0, 'stall_frame': 8, 'stagnation': 9}
3020.5s	152	coach thinking so far: {'calls': 129, 'fallbacks': 29, 'think_chars': 581598, 'seconds': 1881.5133564472198, 'prompt_tokens': 2151869, 'cached_tokens': 235584, 'trims': 11, 'errors': 0, 'think_in_content': 0} | ours: {'reflect': 40, 'ctl_resume': 0, 'ctl_scene_stop': 1, 'fields_rescued': 0, 'stall_frame': 8, 'stagnation': 9}
3139.6s	153	bench off_line score= 1.0 steps= 319 wall_s= 135.4 ok
3155.3s	154	coach thinking so far: {'calls': 137, 'fallbacks': 29, 'think_chars': 613690, 'seconds': 2000.970297574997, 'prompt_tokens': 2282126, 'cached_tokens': 259328, 'trims': 12, 'errors': 0, 'think_in_content': 0} | ours: {'reflect': 43, 'ctl_resume': 0, 'ctl_scene_stop': 1, 'fields_rescued': 0, 'stall_frame': 8, 'stagnation': 9}
3155.3s	155	coach thinking so far: {'calls': 137, 'fallbacks': 29, 'think_chars': 613690, 'seconds': 2000.970297574997, 'prompt_tokens': 2282126, 'cached_tokens': 259328, 'trims': 12, 'errors': 0, 'think_in_content': 0} | ours: {'reflect': 43, 'ctl_resume': 0, 'ctl_scene_stop': 1, 'fields_rescued': 0, 'stall_frame': 8, 'stagnation': 9}
3155.9s	156	coach thinking so far: {'calls': 137, 'fallbacks': 29, 'think_chars': 613690, 'seconds': 2000.970297574997, 'prompt_tokens': 2282126, 'cached_tokens': 259328, 'trims': 12, 'errors': 0, 'think_in_content': 0} | ours: {'reflect': 43, 'ctl_resume': 0, 'ctl_scene_stop': 1, 'fields_rescued': 0, 'stall_frame': 8, 'stagnation': 9}
3173.5s	157	actor error: TimeoutError('timed out')
3275.0s	158	bench reverse_ground_battle score= 0.7894736842105263 steps= 462 wall_s= 135.4 ok
3290.7s	159	coach thinking so far: {'calls': 148, 'fallbacks': 31, 'think_chars': 645406, 'seconds': 2113.030817270279, 'prompt_tokens': 2490972, 'cached_tokens': 286272, 'trims': 14, 'errors': 0, 'think_in_content': 0} | ours: {'reflect': 46, 'ctl_resume': 0, 'ctl_scene_stop': 1, 'fields_rescued': 0, 'stall_frame': 8, 'stagnation': 10}
3290.7s	160	coach thinking so far: {'calls': 148, 'fallbacks': 31, 'think_chars': 645406, 'seconds': 2113.030817270279, 'prompt_tokens': 2490972, 'cached_tokens': 286272, 'trims': 14, 'errors': 0, 'think_in_content': 0} | ours: {'reflect': 46, 'ctl_resume': 0, 'ctl_scene_stop': 1, 'fields_rescued': 0, 'stall_frame': 8, 'stagnation': 10}
3291.1s	161	coach thinking so far: {'calls': 148, 'fallbacks': 31, 'think_chars': 645406, 'seconds': 2113.030817270279, 'prompt_tokens': 2490972, 'cached_tokens': 286272, 'trims': 14, 'errors': 0, 'think_in_content': 0} | ours: {'reflect': 46, 'ctl_resume': 0, 'ctl_scene_stop': 1, 'fields_rescued': 0, 'stall_frame': 8, 'stagnation': 10}
3410.4s	162	bench starship_toggle score= 0.832779255319149 steps= 517 wall_s= 135.4 ok
3426.0s	163	coach thinking so far: {'calls': 160, 'fallbacks': 31, 'think_chars': 677437, 'seconds': 2229.1098511219025, 'prompt_tokens': 2706463, 'cached_tokens': 318336, 'trims': 16, 'errors': 0, 'think_in_content': 0} | ours: {'reflect': 47, 'ctl_resume': 0, 'ctl_scene_stop': 1, 'fields_rescued': 0, 'stall_frame': 8, 'stagnation': 10}
3426.0s	164	coach thinking so far: {'calls': 160, 'fallbacks': 31, 'think_chars': 677437, 'seconds': 2229.1098511219025, 'prompt_tokens': 2706463, 'cached_tokens': 318336, 'trims': 16, 'errors': 0, 'think_in_content': 0} | ours: {'reflect': 47, 'ctl_resume': 0, 'ctl_scene_stop': 1, 'fields_rescued': 0, 'stall_frame': 8, 'stagnation': 10}
3436.1s	165	coach thinking so far: {'calls': 160, 'fallbacks': 31, 'think_chars': 677437, 'seconds': 2229.1098511219025, 'prompt_tokens': 2706463, 'cached_tokens': 318336, 'trims': 16, 'errors': 0, 'think_in_content': 0} | ours: {'reflect': 47, 'ctl_resume': 0, 'ctl_scene_stop': 1, 'fields_rescued': 0, 'stall_frame': 8, 'stagnation': 10}
3546.2s	166	bench stay_off_the_line score= 1.0 steps= 413 wall_s= 135.9 ok
3562.0s	167	coach thinking so far: {'calls': 167, 'fallbacks': 33, 'think_chars': 713389, 'seconds': 2334.5455465316772, 'prompt_tokens': 2814512, 'cached_tokens': 342656, 'trims': 16, 'errors': 0, 'think_in_content': 0} | ours: {'reflect': 50, 'ctl_resume': 0, 'ctl_scene_stop': 1, 'fields_rescued': 0, 'stall_frame': 8, 'stagnation': 10}
3562.0s	168	coach thinking so far: {'calls': 167, 'fallbacks': 33, 'think_chars': 713389, 'seconds': 2334.5455465316772, 'prompt_tokens': 2814512, 'cached_tokens': 342656, 'trims': 16, 'errors': 0, 'think_in_content': 0} | ours: {'reflect': 50, 'ctl_resume': 0, 'ctl_scene_stop': 1, 'fields_rescued': 0, 'stall_frame': 8, 'stagnation': 10}
3563.2s	169	coach thinking so far: {'calls': 167, 'fallbacks': 33, 'think_chars': 713389, 'seconds': 2334.5455465316772, 'prompt_tokens': 2814512, 'cached_tokens': 342656, 'trims': 16, 'errors': 0, 'think_in_content': 0} | ours: {'reflect': 50, 'ctl_resume': 0, 'ctl_scene_stop': 1, 'fields_rescued': 0, 'stall_frame': 8, 'stagnation': 10}
3579.2s	170	actor error: TimeoutError('timed out')
3604.0s	171	actor error: TimeoutError('timed out')
3681.6s	172	bench pulse score= 0.0 steps= 363 wall_s= 135.4 ok
3697.8s	173	coach thinking so far: {'calls': 173, 'fallbacks': 37, 'think_chars': 768587, 'seconds': 2462.999271631241, 'prompt_tokens': 2905737, 'cached_tokens': 342656, 'trims': 17, 'errors': 0, 'think_in_content': 0} | ours: {'reflect': 53, 'ctl_resume': 0, 'ctl_scene_stop': 1, 'fields_rescued': 0, 'stall_frame': 8, 'stagnation': 10}
3697.8s	174	coach thinking so far: {'calls': 173, 'fallbacks': 37, 'think_chars': 768587, 'seconds': 2462.999271631241, 'prompt_tokens': 2905737, 'cached_tokens': 342656, 'trims': 17, 'errors': 0, 'think_in_content': 0} | ours: {'reflect': 53, 'ctl_resume': 0, 'ctl_scene_stop': 1, 'fields_rescued': 0, 'stall_frame': 8, 'stagnation': 10}
3700.4s	175	coach thinking so far: {'calls': 173, 'fallbacks': 37, 'think_chars': 768587, 'seconds': 2462.999271631241, 'prompt_tokens': 2905737, 'cached_tokens': 342656, 'trims': 17, 'errors': 0, 'think_in_content': 0} | ours: {'reflect': 53, 'ctl_resume': 0, 'ctl_scene_stop': 1, 'fields_rescued': 0, 'stall_frame': 8, 'stagnation': 10}
3716.4s	176	actor error: TimeoutError('timed out')
3817.5s	177	bench radius_raid score= 1.0 steps= 512 wall_s= 135.9 ok
3833.5s	178	coach thinking so far: {'calls': 183, 'fallbacks': 38, 'think_chars': 802420, 'seconds': 2575.8790669441223, 'prompt_tokens': 3094599, 'cached_tokens': 359488, 'trims': 19, 'errors': 0, 'think_in_content': 0} | ours: {'reflect': 53, 'ctl_resume': 0, 'ctl_scene_stop': 1, 'fields_rescued': 0, 'stall_frame': 8, 'stagnation': 10}
3833.5s	179	coach thinking so far: {'calls': 183, 'fallbacks': 38, 'think_chars': 802420, 'seconds': 2575.8790669441223, 'prompt_tokens': 3094599, 'cached_tokens': 359488, 'trims': 19, 'errors': 0, 'think_in_content': 0} | ours: {'reflect': 53, 'ctl_resume': 0, 'ctl_scene_stop': 1, 'fields_rescued': 0, 'stall_frame': 8, 'stagnation': 10}
3836.2s	180	coach thinking so far: {'calls': 183, 'fallbacks': 38, 'think_chars': 802420, 'seconds': 2575.8790669441223, 'prompt_tokens': 3094599, 'cached_tokens': 359488, 'trims': 19, 'errors': 0, 'think_in_content': 0} | ours: {'reflect': 53, 'ctl_resume': 0, 'ctl_scene_stop': 1, 'fields_rescued': 0, 'stall_frame': 8, 'stagnation': 10}
3955.9s	181	bench sopwith_back score= 0.35714285714285715 steps= 119 wall_s= 138.4 ok
3971.8s	182	coach thinking so far: {'calls': 190, 'fallbacks': 38, 'think_chars': 834362, 'seconds': 2694.376423597336, 'prompt_tokens': 3186226, 'cached_tokens': 373760, 'trims': 19, 'errors': 0, 'think_in_content': 0} | ours: {'reflect': 53, 'ctl_resume': 0, 'ctl_scene_stop': 1, 'fields_rescued': 0, 'stall_frame': 8, 'stagnation': 12}
3971.8s	183	coach thinking so far: {'calls': 190, 'fallbacks': 38, 'think_chars': 834362, 'seconds': 2694.376423597336, 'prompt_tokens': 3186226, 'cached_tokens': 373760, 'trims': 19, 'errors': 0, 'think_in_content': 0} | ours: {'reflect': 53, 'ctl_resume': 0, 'ctl_scene_stop': 1, 'fields_rescued': 0, 'stall_frame': 8, 'stagnation': 12}
3981.8s	184	coach thinking so far: {'calls': 190, 'fallbacks': 38, 'think_chars': 834362, 'seconds': 2694.376423597336, 'prompt_tokens': 3186226, 'cached_tokens': 373760, 'trims': 19, 'errors': 0, 'think_in_content': 0} | ours: {'reflect': 53, 'ctl_resume': 0, 'ctl_scene_stop': 1, 'fields_rescued': 0, 'stall_frame': 8, 'stagnation': 12}
3997.8s	185	actor error: TimeoutError('timed out')
4091.8s	186	bench junojs score= 0.472289156626506 steps= 478 wall_s= 135.9 ok
4091.8s	187	BENCH_MEAN 0.6433 over 25 games
4096.2s	188	/usr/local/lib/python3.13/dist-packages/mistune.py:435: SyntaxWarning: invalid escape sequence '\|'
4096.2s	189	  cells[i][c] = re.sub('\\\\\|', '|', cell)
4096.4s	190	/usr/local/lib/python3.13/dist-packages/nbconvert/filters/filter_links.py:36: SyntaxWarning: invalid escape sequence '\_'
4096.4s	191	  text = re.sub(r'_', '\_', text) # Escape underscores in display text
4097.5s	192	[NbConvertApp] Converting notebook __notebook__.ipynb to notebook
4097.5s	193	[NbConvertApp] Writing 486843 bytes to __notebook__.ipynb
4098.9s	194	[NbConvertApp] Converting notebook __notebook__.ipynb to html
4099.9s	195	[NbConvertApp] Writing 2187083 bytes to __results__.html