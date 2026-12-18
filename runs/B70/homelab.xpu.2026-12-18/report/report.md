# Homelab run `homelab.xpu.2026-12-18`

357 results: failed 42, missing-end 4, ok 310, running 1

## Serving (per pass)

| bench | disk GB | out tok/s | tok/s/user | TTFT p50 ms | TPOT p50 ms | mem peak GiB | weights GiB | KV GiB | power W | energy kJ | tok/J |
|---|---|---|---|---|---|---|---|---|---|---|---|
| homelab-batch-gemma4-e2b-fp8.classify | 15.5 | 169.4 | 1.3 | 6747 | 748.4 | 0.0 | 7.8 | 16.0 | 0.0 |  |  |
| homelab-batch-gemma4-e2b-fp8.longdoc | 15.5 | 730.2 | 12.7 | 4162 | 78.6 | 0.0 | 7.8 | 16.0 | 0.0 |  |  |
| homelab-batch-gemma4-e2b-fp8.summarize | 15.5 | 1896.3 | 8.0 | 2439 | 125.2 | 0.0 | 7.8 | 16.0 | 0.0 |  |  |
| homelab-llamacpp-bonsai25-27b-q2-conc1 |  | 14.7 | 15.1 | 1089 | 66.1 | 0.0 |  |  | 0.0 |  |  |
| homelab-llamacpp-bonsai25-27b-q2-conc4 |  | 32.7 | 8.7 | 3858 | 115.5 | 0.0 |  |  | 0.0 |  |  |
| homelab-llamacpp-bonsai25-27b-q2-mtp-conc1 |  | 20.8 | 20.5 | 1104 | 48.9 | 0.0 |  |  | 0.0 |  |  |
| homelab-llamacpp-bonsai25-27b-q2-mtp-conc4 |  | 33.5 | 9.0 | 1960 | 110.9 | 0.0 |  |  | 0.0 |  |  |
| homelab-llamacpp-drtulu2-4b-bf16-conc1 | 13.6 | 52.4 | 53.4 | 224 | 18.7 | 0.0 |  |  | 0.0 |  |  |
| homelab-llamacpp-drtulu2-4b-bf16-conc4 | 13.6 | 174.0 | 47.5 | 1003 | 21.1 | 0.0 |  |  | 0.0 |  |  |
| homelab-llamacpp-drtulu2-4b-iq2m-conc1 | 13.6 | 93.1 | 98.0 | 329 | 10.2 | 0.0 |  |  | 0.0 |  |  |
| homelab-llamacpp-drtulu2-4b-iq2m-conc4 | 13.6 | 122.4 | 32.5 | 1031 | 30.8 | 0.0 |  |  | 0.0 |  |  |
| homelab-llamacpp-drtulu2-4b-iq4xs-conc1 | 13.6 | 101.7 | 106.3 | 276 | 9.4 | 0.0 |  |  | 0.0 |  |  |
| homelab-llamacpp-drtulu2-4b-iq4xs-conc4 | 13.6 | 250.5 | 70.1 | 938 | 14.3 | 0.0 |  |  | 0.0 |  |  |
| homelab-llamacpp-drtulu2-4b-q3km-conc1 | 13.6 | 138.8 | 146.5 | 236 | 6.8 | 0.0 |  |  | 0.0 |  |  |
| homelab-llamacpp-drtulu2-4b-q3km-conc4 | 13.6 | 341.8 | 102.8 | 1044 | 9.7 | 0.0 |  |  | 0.0 |  |  |
| homelab-llamacpp-drtulu2-4b-q4km-conc1 | 13.6 | 126.6 | 132.8 | 233 | 7.5 | 0.0 |  |  | 0.0 |  |  |
| homelab-llamacpp-drtulu2-4b-q4km-conc4 | 13.6 | 307.1 | 87.1 | 844 | 11.5 | 0.0 |  |  | 0.0 |  |  |
| homelab-llamacpp-drtulu2-4b-q5km-conc1 | 13.6 | 112.9 | 117.9 | 237 | 8.5 | 0.0 |  |  | 0.0 |  |  |
| homelab-llamacpp-drtulu2-4b-q5km-conc4 | 13.6 | 286.8 | 80.4 | 844 | 12.4 | 0.0 |  |  | 0.0 |  |  |
| homelab-llamacpp-drtulu2-4b-q6k-conc1 | 13.6 | 104.8 | 109.1 | 236 | 9.2 | 0.0 |  |  | 0.0 |  |  |
| homelab-llamacpp-drtulu2-4b-q6k-conc4 | 13.6 | 269.4 | 75.5 | 845 | 13.2 | 0.0 |  |  | 0.0 |  |  |
| homelab-llamacpp-drtulu2-4b-q8-conc1 | 13.6 | 93.7 | 97.3 | 245 | 10.3 | 0.0 |  |  | 0.0 |  |  |
| homelab-llamacpp-drtulu2-4b-q8-conc4 | 13.6 | 249.6 | 69.2 | 858 | 14.5 | 0.0 |  |  | 0.0 |  |  |
| homelab-llamacpp-gemma4-q4-native-conc1 | 29.1 | 40.5 | 55.8 | 1750 | 17.9 | 0.0 |  |  | 0.0 |  |  |
| homelab-llamacpp-gemma4-q4-native-conc8 | 29.1 | 71.3 | 10.8 | 9181 | 92.4 | 0.0 |  |  | 0.0 |  |  |
| homelab-llamacpp-gptoss-q4xl-native-conc1 |  | 68.5 | 61.4 | 363 | 16.3 | 0.0 |  |  | 0.0 |  |  |
| homelab-llamacpp-gptoss-q4xl-native-conc8 |  | 172.1 | 24.9 | 2178 | 40.2 | 0.0 |  |  | 0.0 |  |  |
| homelab-llamacpp-mellum21-instruct-bf16-conc1 |  | 58.6 | 60.5 | 341 | 16.5 | 0.0 |  |  | 0.0 |  |  |
| homelab-llamacpp-mellum21-instruct-bf16-conc4 |  | 98.0 | 26.1 | 1274 | 38.4 | 0.0 |  |  | 0.0 |  |  |
| homelab-llamacpp-mellum21-instruct-mxfp4-conc1 |  | 129.5 | 139.7 | 358 | 7.2 | 0.0 |  |  | 0.0 |  |  |
| homelab-llamacpp-mellum21-instruct-mxfp4-conc4 |  | 157.7 | 43.2 | 1232 | 23.2 | 0.0 |  |  | 0.0 |  |  |
| homelab-llamacpp-mellum21-instruct-q4km-conc1 |  | 115.5 | 124.3 | 393 | 8.0 | 0.0 |  |  | 0.0 |  |  |
| homelab-llamacpp-mellum21-instruct-q4km-conc4 |  | 150.0 | 41.4 | 1352 | 24.1 | 0.0 |  |  | 0.0 |  |  |
| homelab-llamacpp-mellum21-instruct-q8-conc1 |  | 111.5 | 121.0 | 443 | 8.3 | 0.0 |  |  | 0.0 |  |  |
| homelab-llamacpp-mellum21-instruct-q8-conc4 |  | 156.8 | 43.6 | 1392 | 22.9 | 0.0 |  |  | 0.0 |  |  |
| homelab-llamacpp-mellum21-instruct-q8-mtp-conc1 |  | 87.2 | 91.0 | 504 | 11.0 | 0.0 |  |  | 0.0 |  |  |
| homelab-llamacpp-mellum21-instruct-q8-mtp-conc4 |  | 157.2 | 42.5 | 725 | 23.5 | 0.0 |  |  | 0.0 |  |  |
| homelab-llamacpp-mellum21-thinking-q4km-conc1 |  | 114.5 | 123.8 | 414 | 8.1 | 0.0 |  |  | 0.0 |  |  |
| homelab-llamacpp-mellum21-thinking-q4km-conc4 |  | 149.7 | 41.5 | 1346 | 24.1 | 0.0 |  |  | 0.0 |  |  |
| homelab-llamacpp-mellum21-thinking-q8-conc1 |  | 111.5 | 121.2 | 444 | 8.3 | 0.0 |  |  | 0.0 |  |  |
| homelab-llamacpp-mellum21-thinking-q8-conc4 |  | 155.3 | 43.2 | 1423 | 23.2 | 0.0 |  |  | 0.0 |  |  |
| homelab-llamacpp-muse-glimmer-30b-bf16-conc1 |  | 9.8 | 9.9 | 678 | 100.6 | 0.0 |  |  | 0.0 |  |  |
| homelab-llamacpp-muse-glimmer-30b-bf16-conc32 |  | 109.0 | 3.6 | 9690 | 278.3 | 0.0 |  |  | 0.0 |  |  |
| homelab-llamacpp-muse-glimmer-30b-bf16-conc8 |  | 60.4 | 8.1 | 4174 | 123.9 | 0.0 |  |  | 0.0 |  |  |
| homelab-llamacpp-opencodereasoning-nemotron-32b-q8-native-conc1 |  | 15.0 | 15.3 | 994 | 65.2 | 0.0 |  |  | 0.0 |  |  |
| homelab-llamacpp-opencodereasoning-nemotron-32b-q8-native-conc8 |  | 67.3 | 9.2 | 4824 | 108.4 | 0.0 |  |  | 0.0 |  |  |
| homelab-llamacpp-openreasoning-nemotron-32b-q8-native-conc1 |  | 15.0 | 15.3 | 982 | 65.2 | 0.0 |  |  | 0.0 |  |  |
| homelab-llamacpp-openreasoning-nemotron-32b-q8-native-conc8 |  | 67.4 | 9.2 | 4763 | 108.3 | 0.0 |  |  | 0.0 |  |  |
| homelab-llamacpp-qwen3-30b-q4km-native-conc1 |  | 107.6 | 113.4 | 315 | 8.8 | 0.0 |  |  | 0.0 |  |  |
| homelab-llamacpp-qwen3-30b-q4km-native-conc8 |  | 114.2 | 15.4 | 3104 | 64.9 | 0.0 |  |  | 0.0 |  |  |
| homelab-llamacpp-qwen3-8b-q8-native-conc1 | 16.4 | 57.3 | 58.8 | 316 | 17.0 | 0.0 |  |  | 0.0 |  |  |
| homelab-llamacpp-qwen3-8b-q8-native-conc8 | 16.4 | 197.3 | 27.3 | 1781 | 36.6 | 0.0 |  |  | 0.0 |  |  |
| homelab-llamacpp-qwen35-9b-q8-conc1 |  | 57.8 | 59.5 | 327 | 16.8 | 0.0 |  |  | 0.0 |  |  |
| homelab-llamacpp-qwen35-9b-q8-conc4 |  | 166.3 | 45.4 | 1103 | 22.0 | 0.0 |  |  | 0.0 |  |  |
| homelab-llamacpp-qwen35-9b-ud-q4kxl-conc1 |  | 71.0 | 73.5 | 329 | 13.6 | 0.0 |  |  | 0.0 |  |  |
| homelab-llamacpp-qwen35-9b-ud-q4kxl-conc4 |  | 210.7 | 58.9 | 1068 | 17.0 | 0.0 |  |  | 0.0 |  |  |
| homelab-llamacpp-qwen38-27b-q4km-conc1 |  | 25.6 | 26.6 | 943 | 37.6 | 0.0 |  |  | 0.0 |  |  |
| homelab-llamacpp-qwen38-27b-q4km-conc4-60k |  | 2.2 | 0.7 | 151745 | 1449.3 | 0.0 |  |  | 0.0 |  |  |
| homelab-llamacpp-qwen38-27b-q4km-conc4 |  | 76.9 | 21.6 | 3183 | 46.2 | 0.0 |  |  | 0.0 |  |  |
| homelab-llamacpp-qwen38-27b-q4km-ctx128k |  | 2.2 | 15.1 | 150655 | 66.3 | 0.0 |  |  | 0.0 |  |  |
| homelab-llamacpp-qwen38-27b-q8-conc1 |  | 18.9 | 19.4 | 980 | 51.5 | 0.0 |  |  | 0.0 |  |  |
| homelab-llamacpp-qwen38-27b-q8-conc4 |  | 59.6 | 16.3 | 3264 | 61.3 | 0.0 |  |  | 0.0 |  |  |
| homelab-llamacpp-qwen38-27b-q8-dflash-conc1 |  | 40.8 | 42.7 | 991 | 23.4 | 0.0 |  |  | 0.0 |  |  |
| homelab-llamacpp-qwen38-27b-q8-dflash-conc4 |  | 99.3 | 28.1 | 1331 | 35.6 | 0.0 |  |  | 0.0 |  |  |
| homelab-llamacpp-qwen38-27b-q8-mtp-conc1 |  | 40.5 | 41.5 | 991 | 24.1 | 0.0 |  |  | 0.0 |  |  |
| homelab-llamacpp-qwen38-27b-q8-mtp-conc4 |  | 94.6 | 26.3 | 1569 | 38.0 | 0.0 |  |  | 0.0 |  |  |
| homelab-llamacpp-qwen4-35b-a3b-q4km-conc1 | 60.6 | 7.4 | 7.5 | 836 | 132.6 | 0.0 |  |  | 0.0 |  |  |
| homelab-llamacpp-qwen4-35b-a3b-q4km-conc4 | 60.6 | 112.4 | 31.4 | 2077 | 31.9 | 0.0 |  |  | 0.0 |  |  |
| homelab-llamacpp-qwen4-35b-a3b-q4km-mtp-conc1 | 60.6 | 19.5 | 19.0 | 855 | 52.6 | 0.0 |  |  | 0.0 |  |  |
| homelab-llamacpp-qwen4-35b-a3b-q4km-mtp-conc4 | 60.6 | 110.2 | 29.5 | 937 | 33.9 | 0.0 |  |  | 0.0 |  |  |
| homelab-llamacpp-qwen4-35b-a3b-q8-conc1 | 60.6 | 7.1 | 7.2 | 841 | 139.5 | 0.0 |  |  | 0.0 |  |  |
| homelab-llamacpp-qwen4-35b-a3b-q8-conc4 | 60.6 | 100.2 | 27.9 | 2153 | 35.8 | 0.0 |  |  | 0.0 |  |  |
| homelab-llamacpp-qwen4-35b-a3b-q8-mtp-conc1 | 60.6 | 17.7 | 18.3 | 857 | 54.7 | 0.0 |  |  | 0.0 |  |  |
| homelab-llamacpp-qwen4-35b-a3b-q8-mtp-conc4 | 60.6 | 100.2 | 28.1 | 980 | 35.6 | 0.0 |  |  | 0.0 |  |  |
| homelab-llamacpp-qwen4-35b-a3b-ud-iq1s-conc1 | 60.6 | 69.9 | 75.0 | 610 | 13.3 | 0.0 |  |  | 0.0 |  |  |
| homelab-llamacpp-qwen4-35b-a3b-ud-iq1s-conc4 | 60.6 | 107.1 | 29.8 | 2064 | 33.6 | 0.0 |  |  | 0.0 |  |  |
| homelab-llamacpp-qwen4-35b-a3b-ud-iq4xs-conc1 | 60.6 | 67.6 | 71.3 | 493 | 14.0 | 0.0 |  |  | 0.0 |  |  |
| homelab-llamacpp-qwen4-35b-a3b-ud-iq4xs-conc4 | 60.6 | 102.4 | 27.8 | 1731 | 35.9 | 0.0 |  |  | 0.0 |  |  |
| homelab-llamacpp-qwen4-35b-a3b-ud-q2kxl-conc1 | 60.6 | 63.2 | 66.8 | 521 | 15.0 | 0.0 |  |  | 0.0 |  |  |
| homelab-llamacpp-qwen4-35b-a3b-ud-q2kxl-conc4 | 60.6 | 84.5 | 22.7 | 1796 | 44.1 | 0.0 |  |  | 0.0 |  |  |
| homelab-llamacpp-qwen4-35b-a3b-ud-q3kxl-conc1 | 60.6 | 64.5 | 68.0 | 514 | 14.7 | 0.0 |  |  | 0.0 |  |  |
| homelab-llamacpp-qwen4-35b-a3b-ud-q3kxl-conc4 | 60.6 | 92.0 | 24.8 | 1772 | 40.3 | 0.0 |  |  | 0.0 |  |  |
| homelab-llamacpp-qwen4-35b-a3b-ud-q4kxl-conc1 | 60.6 | 68.2 | 72.0 | 486 | 13.9 | 0.0 |  |  | 0.0 |  |  |
| homelab-llamacpp-qwen4-35b-a3b-ud-q4kxl-conc4 | 60.6 | 114.1 | 31.3 | 1714 | 31.9 | 0.0 |  |  | 0.0 |  |  |
| homelab-llamacpp-qwen4-35b-a3b-ud-q6kxl-conc1 | 60.6 | 65.9 | 69.9 | 542 | 14.3 | 0.0 |  |  | 0.0 |  |  |
| homelab-llamacpp-qwen4-35b-a3b-ud-q6kxl-conc4 | 60.6 | 105.6 | 29.0 | 1867 | 34.4 | 0.0 |  |  | 0.0 |  |  |
| homelab-llamacpp-qwen4-35b-a3b-ud-q8kxl-conc1 | 60.6 | 50.0 | 51.9 | 541 | 19.3 | 0.0 |  |  | 0.0 |  |  |
| homelab-llamacpp-qwen4-35b-a3b-ud-q8kxl-conc4 | 60.6 | 98.0 | 26.7 | 1871 | 37.4 | 0.0 |  |  | 0.0 |  |  |
| homelab-llamacpp-xbai-o4-q8-native-conc1 |  | 15.4 | 15.8 | 1028 | 63.3 | 0.0 |  |  | 0.0 |  |  |
| homelab-llamacpp-xbai-o4-q8-native-conc8 |  | 58.6 | 8.0 | 5484 | 125.0 | 0.0 |  |  | 0.0 |  |  |
| homelab-tp2-dp2-qwen3-8b-fp8.conc32 | 9.4 | 747.4 | 28.0 | 2623 | 35.7 | 0.0 | 8.8 | 16.5 | 0.0 |  |  |
| homelab-tp2-gemma4-fp8.conc32 | 29.1 | 374.5 | 13.6 | 4365 | 73.3 | 0.0 | 13.7 | 13.4 | 0.0 |  |  |
| homelab-tp2-gemma4-fp8.conc8 | 29.1 | 126.2 | 17.2 | 2621 | 58.2 | 0.0 | 13.7 | 13.4 | 0.0 |  |  |
| homelab-tp2-gemma4-fp8.fill4k | 29.1 | 17.1 | 18.0 | 1495 | 55.5 | 0.0 | 13.7 | 13.4 | 0.0 |  |  |
| homelab-tp2-gemma4-fp8.single | 29.1 | 17.5 | 17.9 | 594 | 55.9 | 0.0 | 13.7 | 13.4 | 0.0 |  |  |
| homelab-tp2-llama8b-w8a8.conc32 | 9.6 | 526.1 | 26.9 | 11892 | 37.2 | 0.0 | 4.2 | 21.3 | 0.0 |  |  |
| homelab-tp2-llama8b-w8a8.conc8 | 9.6 | 289.2 | 57.0 | 5200 | 17.5 | 0.0 | 4.2 | 21.3 | 0.0 |  |  |
| homelab-tp2-llama8b-w8a8.fill4k | 9.6 | 47.6 | 62.8 | 2624 | 15.9 | 0.0 | 4.2 | 21.3 | 0.0 |  |  |
| homelab-tp2-llama8b-w8a8.single | 9.6 | 56.8 | 61.4 | 689 | 16.3 | 0.0 | 4.2 | 21.3 | 0.0 |  |  |
| homelab-tp2-mistral-dense.conc16 | 100.2 | 166.5 | 19.2 | 230 | 52.2 | 0.0 | 22.4 | 2.2 | 0.0 |  |  |
| homelab-tp2-mistral-dense.conc64 | 100.2 | 310.2 | 11.5 | 439 | 87.1 | 0.0 | 22.4 | 2.2 | 0.0 |  |  |
| homelab-tp2-qwen3-8b-fp8.conc32 | 9.4 | 940.3 | 35.4 | 2992 | 28.2 | 0.0 | 4.4 | 20.7 | 0.0 |  |  |
| homelab-tp2-qwen3-8b-fp8.conc8 | 9.4 | 361.3 | 51.4 | 1397 | 19.4 | 0.0 | 4.4 | 20.7 | 0.0 |  |  |
| homelab-tp2-qwen3-8b-fp8.fill4k | 9.4 | 52.2 | 56.3 | 729 | 17.8 | 0.0 | 4.4 | 20.7 | 0.0 |  |  |
| homelab-tp2-qwen3-8b-fp8.single | 9.4 | 54.3 | 55.3 | 181 | 18.1 | 0.0 | 4.4 | 20.7 | 0.0 |  |  |
| homelab-vllm-drtulu2-4b-bf16.conc32 | 13.6 | 1004.8 | 32.3 | 368 | 31.0 | 0.0 | 7.9 | 18.4 | 0.0 |  |  |
| homelab-vllm-drtulu2-4b-bf16.conc4-32k | 13.6 | 37.0 | 12.8 | 7138 | 78.0 | 0.0 | 7.9 | 18.4 | 0.0 |  |  |
| homelab-vllm-drtulu2-4b-bf16.conc8 | 13.6 | 392.0 | 50.5 | 318 | 19.8 | 0.0 | 7.9 | 18.4 | 0.0 |  |  |
| homelab-vllm-drtulu2-4b-bf16.ctx128k | 13.6 | 4.6 | 46.6 | 49834 | 21.5 | 0.0 | 7.9 | 18.4 | 0.0 |  |  |
| homelab-vllm-drtulu2-4b-bf16.ctx256k | 13.6 | 1.4 | 37.4 | 174228 | 26.7 | 0.0 | 7.9 | 18.4 | 0.0 |  |  |
| homelab-vllm-drtulu2-4b-bf16.ctx32k-1 | 13.6 | 48.0 | 56.8 | 369 | 17.6 | 0.0 | 7.9 | 18.4 | 0.0 |  |  |
| homelab-vllm-drtulu2-4b-bf16.ctx32k-4 | 13.6 | 117.0 | 42.8 | 421 | 23.4 | 0.0 | 7.9 | 18.4 | 0.0 |  |  |
| homelab-vllm-drtulu2-4b-bf16.ctx32k | 13.6 | 25.5 | 56.7 | 5537 | 17.6 | 0.0 | 7.9 | 18.4 | 0.0 |  |  |
| homelab-vllm-drtulu2-4b-bf16.ctx60k-4 | 13.6 | 72.9 | 37.7 | 572 | 26.5 | 0.0 | 7.9 | 18.4 | 0.0 |  |  |
| homelab-vllm-drtulu2-4b-bf16.ctx64k | 13.6 | 12.4 | 52.8 | 15811 | 18.9 | 0.0 | 7.9 | 18.4 | 0.0 |  |  |
| homelab-vllm-drtulu2-4b-bf16.ctx8k | 13.6 | 49.6 | 60.3 | 927 | 16.6 | 0.0 | 7.9 | 18.4 | 0.0 |  |  |
| homelab-vllm-drtulu2-4b-bf16.fill4k | 13.6 | 58.2 | 61.0 | 409 | 16.4 | 0.0 | 7.9 | 18.4 | 0.0 |  |  |
| homelab-vllm-drtulu2-4b-bf16.single | 13.6 | 60.6 | 61.3 | 108 | 16.3 | 0.0 | 7.9 | 18.4 | 0.0 |  |  |
| homelab-vllm-drtulu2-4b-fp8-runtime.conc32 | 13.6 | 1217.4 | 39.2 | 360 | 25.5 | 0.0 | 4.5 | 21.4 | 0.0 |  |  |
| homelab-vllm-drtulu2-4b-fp8-runtime.conc4-32k | 13.6 | 39.1 | 13.9 | 7541 | 71.7 | 0.0 | 4.5 | 21.4 | 0.0 |  |  |
| homelab-vllm-drtulu2-4b-fp8-runtime.conc8 | 13.6 | 547.2 | 72.3 | 410 | 13.8 | 0.0 | 4.5 | 21.4 | 0.0 |  |  |
| homelab-vllm-drtulu2-4b-fp8-runtime.ctx128k | 13.6 | 4.8 | 63.6 | 49521 | 15.7 | 0.0 | 4.5 | 21.4 | 0.0 |  |  |
| homelab-vllm-drtulu2-4b-fp8-runtime.ctx256k | 13.6 | 1.4 | 47.6 | 173637 | 21.0 | 0.0 | 4.5 | 21.4 | 0.0 |  |  |
| homelab-vllm-drtulu2-4b-fp8-runtime.ctx32k-1 | 13.6 | 66.3 | 84.1 | 368 | 11.9 | 0.0 | 4.5 | 21.4 | 0.0 |  |  |
| homelab-vllm-drtulu2-4b-fp8-runtime.ctx32k-4 | 13.6 | 140.7 | 56.8 | 417 | 17.6 | 0.0 | 4.5 | 21.4 | 0.0 |  |  |
| homelab-vllm-drtulu2-4b-fp8-runtime.ctx32k | 13.6 | 30.1 | 84.1 | 5463 | 11.9 | 0.0 | 4.5 | 21.4 | 0.0 |  |  |
| homelab-vllm-drtulu2-4b-fp8-runtime.ctx60k-4 | 13.6 | 81.3 | 48.2 | 571 | 20.7 | 0.0 | 4.5 | 21.4 | 0.0 |  |  |
| homelab-vllm-drtulu2-4b-fp8-runtime.ctx64k | 13.6 | 13.5 | 75.6 | 15640 | 13.2 | 0.0 | 4.5 | 21.4 | 0.0 |  |  |
| homelab-vllm-drtulu2-4b-fp8-runtime.ctx8k | 13.6 | 69.5 | 92.0 | 911 | 10.9 | 0.0 | 4.5 | 21.4 | 0.0 |  |  |
| homelab-vllm-drtulu2-4b-fp8-runtime.fill4k | 13.6 | 87.3 | 93.8 | 414 | 10.7 | 0.0 | 4.5 | 21.4 | 0.0 |  |  |
| homelab-vllm-drtulu2-4b-fp8-runtime.single | 13.6 | 92.8 | 94.5 | 104 | 10.6 | 0.0 | 4.5 | 21.4 | 0.0 |  |  |
| homelab-vllm-exaone45-33b-awq-mtp.conc32 | 26.7 | 456.2 | 15.6 | 2622 | 64.2 | 0.0 | 10.2 | 14.8 | 0.0 |  |  |
| homelab-vllm-exaone45-33b-awq-mtp.conc4-32k | 26.7 | 13.9 | 5.0 | 22152 | 200.7 | 0.0 | 10.2 | 14.8 | 0.0 |  |  |
| homelab-vllm-exaone45-33b-awq-mtp.conc8 | 26.7 | 240.0 | 33.4 | 1545 | 29.9 | 0.0 | 10.2 | 14.8 | 0.0 |  |  |
| homelab-vllm-exaone45-33b-awq-mtp.ctx128k | 26.7 | 2.8 | 34.8 | 84659 | 28.7 | 0.0 | 10.2 | 14.8 | 0.0 |  |  |
| homelab-vllm-exaone45-33b-awq-mtp.ctx256k | 26.7 | 1.1 | 30.3 | 219969 | 33.0 | 0.0 | 10.2 | 14.8 | 0.0 |  |  |
| homelab-vllm-exaone45-33b-awq-mtp.ctx32k-1 | 26.7 | 28.9 | 39.1 | 670 | 25.6 | 0.0 | 10.2 | 14.8 | 0.0 |  |  |
| homelab-vllm-exaone45-33b-awq-mtp.ctx32k-4 | 26.7 | 54.6 | 19.3 | 758 | 51.8 | 0.0 | 10.2 | 14.8 | 0.0 |  |  |
| homelab-vllm-exaone45-33b-awq-mtp.ctx32k | 26.7 | 11.2 | 39.2 | 16407 | 25.5 | 0.0 | 10.2 | 14.8 | 0.0 |  |  |
| homelab-vllm-exaone45-33b-awq-mtp.ctx60k-4 | 26.7 | 38.9 | 27.1 | 971 | 36.9 | 0.0 | 10.2 | 14.8 | 0.0 |  |  |
| homelab-vllm-exaone45-33b-awq-mtp.ctx64k | 26.7 | 6.0 | 37.5 | 36157 | 26.7 | 0.0 | 10.2 | 14.8 | 0.0 |  |  |
| homelab-vllm-exaone45-33b-awq-mtp.ctx8k | 26.7 | 25.7 | 40.8 | 3721 | 24.5 | 0.0 | 10.2 | 14.8 | 0.0 |  |  |
| homelab-vllm-exaone45-33b-awq-mtp.desc1 | 26.7 | 41.0 | 42.6 | 237 | 23.5 | 0.0 | 10.2 | 14.8 | 0.0 |  |  |
| homelab-vllm-exaone45-33b-awq-mtp.desc8 | 26.7 | 213.2 | 33.1 | 1236 | 30.2 | 0.0 | 10.2 | 14.8 | 0.0 |  |  |
| homelab-vllm-exaone45-33b-awq-mtp.fill4k | 26.7 | 35.9 | 40.8 | 1782 | 24.5 | 0.0 | 10.2 | 14.8 | 0.0 |  |  |
| homelab-vllm-exaone45-33b-awq-mtp.img1 | 26.7 | 16.5 | 39.7 | 2460 | 25.2 | 0.0 | 10.2 | 14.8 | 0.0 |  |  |
| homelab-vllm-exaone45-33b-awq-mtp.img8 | 26.7 | 26.2 | 5.0 | 7152 | 200.0 | 0.0 | 10.2 | 14.8 | 0.0 |  |  |
| homelab-vllm-exaone45-33b-awq-mtp.single | 26.7 | 40.2 | 41.4 | 416 | 24.1 | 0.0 | 10.2 | 14.8 | 0.0 |  |  |
| homelab-vllm-exaone45-33b-fp8-mtp.conc32 | 46.5 | 441.2 | 14.8 | 2190 | 67.8 | 0.0 | 19.2 | 6.0 | 0.0 |  |  |
| homelab-vllm-exaone45-33b-fp8-mtp.conc4-32k | 46.5 | 15.6 | 5.4 | 17463 | 185.3 | 0.0 | 19.2 | 6.0 | 0.0 |  |  |
| homelab-vllm-exaone45-33b-fp8-mtp.conc8 | 46.5 | 175.2 | 23.6 | 1431 | 42.3 | 0.0 | 19.2 | 6.0 | 0.0 |  |  |
| homelab-vllm-exaone45-33b-fp8-mtp.ctx128k | 46.5 | 3.0 | 23.0 | 73197 | 43.4 | 0.0 | 19.2 | 6.0 | 0.0 |  |  |
| homelab-vllm-exaone45-33b-fp8-mtp.ctx256k | 46.5 | 1.2 | 21.0 | 196800 | 47.7 | 0.0 | 19.2 | 6.0 | 0.0 |  |  |
| homelab-vllm-exaone45-33b-fp8-mtp.ctx32k-1 | 46.5 | 20.9 | 24.8 | 608 | 40.2 | 0.0 | 19.2 | 6.0 | 0.0 |  |  |
| homelab-vllm-exaone45-33b-fp8-mtp.ctx32k-4 | 46.5 | 48.2 | 14.0 | 706 | 71.2 | 0.0 | 19.2 | 6.0 | 0.0 |  |  |
| homelab-vllm-exaone45-33b-fp8-mtp.ctx32k | 46.5 | 10.7 | 24.8 | 13549 | 40.3 | 0.0 | 19.2 | 6.0 | 0.0 |  |  |
| homelab-vllm-exaone45-33b-fp8-mtp.ctx60k-4 | 46.5 | 19.5 | 6.5 | 29057 | 154.6 | 0.0 | 19.2 | 6.0 | 0.0 |  |  |
| homelab-vllm-exaone45-33b-fp8-mtp.ctx64k | 46.5 | 6.2 | 24.1 | 30424 | 41.4 | 0.0 | 19.2 | 6.0 | 0.0 |  |  |
| homelab-vllm-exaone45-33b-fp8-mtp.ctx8k | 46.5 | 19.7 | 25.5 | 3018 | 39.2 | 0.0 | 19.2 | 6.0 | 0.0 |  |  |
| homelab-vllm-exaone45-33b-fp8-mtp.desc1 | 46.5 | 25.6 | 26.1 | 237 | 38.2 | 0.0 | 19.2 | 6.0 | 0.0 |  |  |
| homelab-vllm-exaone45-33b-fp8-mtp.desc8 | 46.5 | 161.1 | 23.3 | 1022 | 42.9 | 0.0 | 19.2 | 6.0 | 0.0 |  |  |
| homelab-vllm-exaone45-33b-fp8-mtp.fill4k | 46.5 | 23.9 | 25.6 | 1432 | 39.1 | 0.0 | 19.2 | 6.0 | 0.0 |  |  |
| homelab-vllm-exaone45-33b-fp8-mtp.img1 | 46.5 | 14.3 | 25.1 | 2126 | 39.8 | 0.0 | 19.2 | 6.0 | 0.0 |  |  |
| homelab-vllm-exaone45-33b-fp8-mtp.img8 | 46.5 | 29.1 | 5.1 | 4865 | 197.4 | 0.0 | 19.2 | 6.0 | 0.0 |  |  |
| homelab-vllm-exaone45-33b-fp8-mtp.single | 46.5 | 25.3 | 25.7 | 355 | 38.9 | 0.0 | 19.2 | 6.0 | 0.0 |  |  |
| homelab-vllm-gemma4-31b-fp8-mtp.conc32 |  | 274.4 | 13.0 | 13382 | 77.1 | 0.0 | 17.0 | 5.6 | 0.0 |  |  |
| homelab-vllm-gemma4-31b-fp8-mtp.conc4-32k |  | 7.3 | 2.6 | 41508 | 377.6 | 0.0 | 17.0 | 5.6 | 0.0 |  |  |
| homelab-vllm-gemma4-31b-fp8-mtp.conc8 |  | 241.7 | 36.0 | 1686 | 27.8 | 0.0 | 17.0 | 5.6 | 0.0 |  |  |
| homelab-vllm-gemma4-31b-fp8-mtp.ctx128k |  | 1.2 | 42.0 | 211118 | 23.8 | 0.0 | 17.0 | 5.6 | 0.0 |  |  |
| homelab-vllm-gemma4-31b-fp8-mtp.ctx32k-1 |  | 28.0 | 54.7 | 1157 | 18.3 | 0.0 | 17.0 | 5.6 | 0.0 |  |  |
| homelab-vllm-gemma4-31b-fp8-mtp.ctx32k-4 |  | 19.7 | 6.3 | 35476 | 157.8 | 0.0 | 17.0 | 5.6 | 0.0 |  |  |
| homelab-vllm-gemma4-31b-fp8-mtp.ctx32k |  | 7.2 | 51.8 | 30140 | 19.3 | 0.0 | 17.0 | 5.6 | 0.0 |  |  |
| homelab-vllm-gemma4-31b-fp8-mtp.ctx60k-4 |  | 6.9 | 3.4 | 157785 | 295.2 | 0.0 | 17.0 | 5.6 | 0.0 |  |  |
| homelab-vllm-gemma4-31b-fp8-mtp.ctx64k |  | 3.2 | 47.0 | 75629 | 21.3 | 0.0 | 17.0 | 5.6 | 0.0 |  |  |
| homelab-vllm-gemma4-31b-fp8-mtp.ctx8k |  | 23.8 | 54.7 | 6081 | 18.3 | 0.0 | 17.0 | 5.6 | 0.0 |  |  |
| homelab-vllm-gemma4-31b-fp8-mtp.desc1 |  | 41.6 | 45.8 | 414 | 21.8 | 0.0 | 17.0 | 5.6 | 0.0 |  |  |
| homelab-vllm-gemma4-31b-fp8-mtp.desc8 |  | 221.7 | 31.4 | 541 | 31.8 | 0.0 | 17.0 | 5.6 | 0.0 |  |  |
| homelab-vllm-gemma4-31b-fp8-mtp.fill4k |  | 43.3 | 58.0 | 2941 | 17.2 | 0.0 | 17.0 | 5.6 | 0.0 |  |  |
| homelab-vllm-gemma4-31b-fp8-mtp.img1 |  | 34.5 | 47.7 | 449 | 21.0 | 0.0 | 17.0 | 5.6 | 0.0 |  |  |
| homelab-vllm-gemma4-31b-fp8-mtp.img8 |  | 116.4 | 19.5 | 1139 | 51.3 | 0.0 | 17.0 | 5.6 | 0.0 |  |  |
| homelab-vllm-gemma4-31b-fp8-mtp.single |  | 55.3 | 62.3 | 704 | 16.1 | 0.0 | 17.0 | 5.6 | 0.0 |  |  |
| homelab-vllm-gemma4-e2b-bf16-mtp.conc32 | 15.5 | 1988.4 | 79.0 | 228 | 12.7 | 0.0 | 10.0 | 14.4 | 0.0 |  |  |
| homelab-vllm-gemma4-e2b-bf16-mtp.conc8 | 15.5 | 1049.6 | 178.1 | 105 | 5.6 | 0.0 | 10.0 | 14.4 | 0.0 |  |  |
| homelab-vllm-gemma4-e2b-bf16-mtp.fill4k | 15.5 | 204.8 | 251.4 | 220 | 4.0 | 0.0 | 10.0 | 14.4 | 0.0 |  |  |
| homelab-vllm-gemma4-e2b-bf16-mtp.single | 15.5 | 253.5 | 274.2 | 63 | 3.6 | 0.0 | 10.0 | 14.4 | 0.0 |  |  |
| homelab-vllm-gemma4-e2b-bf16.conc32 | 15.5 | 1854.7 | 64.4 | 893 | 15.5 | 0.0 | 9.8 | 14.9 | 0.0 |  |  |
| homelab-vllm-gemma4-e2b-bf16.conc8 | 15.5 | 638.1 | 84.5 | 363 | 11.8 | 0.0 | 9.8 | 14.9 | 0.0 |  |  |
| homelab-vllm-gemma4-e2b-bf16.desc1 | 15.5 | 85.3 | 87.8 | 104 | 11.4 | 0.0 | 9.8 | 15.0 | 0.0 |  |  |
| homelab-vllm-gemma4-e2b-bf16.desc8 | 15.5 | 583.6 | 84.1 | 448 | 11.9 | 0.0 | 9.8 | 15.0 | 0.0 |  |  |
| homelab-vllm-gemma4-e2b-bf16.fill4k | 15.5 | 85.0 | 88.3 | 223 | 11.3 | 0.0 | 9.8 | 14.9 | 0.0 |  |  |
| homelab-vllm-gemma4-e2b-bf16.img1 | 15.5 | 71.8 | 89.2 | 138 | 11.2 | 0.0 | 9.8 | 15.0 | 0.0 |  |  |
| homelab-vllm-gemma4-e2b-bf16.img8 | 15.5 | 412.8 | 81.9 | 491 | 12.2 | 0.0 | 9.8 | 15.0 | 0.0 |  |  |
| homelab-vllm-gemma4-e2b-bf16.single | 15.5 | 87.5 | 88.3 | 64 | 11.3 | 0.0 | 9.8 | 14.9 | 0.0 |  |  |
| homelab-vllm-gemma4-e2b-fp8-runtime.conc32 | 15.5 | 2264.0 | 83.1 | 1027 | 12.0 | 0.0 | 7.7 | 17.6 | 0.0 |  |  |
| homelab-vllm-gemma4-e2b-fp8-runtime.conc8 | 15.5 | 864.3 | 117.0 | 369 | 8.5 | 0.0 | 7.7 | 17.6 | 0.0 |  |  |
| homelab-vllm-gemma4-e2b-fp8-runtime.fill4k | 15.5 | 114.3 | 120.0 | 218 | 8.3 | 0.0 | 7.7 | 17.6 | 0.0 |  |  |
| homelab-vllm-gemma4-e2b-fp8-runtime.single | 15.5 | 119.1 | 120.7 | 62 | 8.3 | 0.0 | 7.7 | 17.6 | 0.0 |  |  |
| homelab-vllm-gemma4-e4b-bf16-mtp.conc32 | 21.5 | 1337.1 | 50.2 | 411 | 19.9 | 0.0 | 15.3 | 8.0 | 0.0 |  |  |
| homelab-vllm-gemma4-e4b-bf16-mtp.conc8 | 21.5 | 640.1 | 96.8 | 180 | 10.3 | 0.0 | 15.3 | 8.0 | 0.0 |  |  |
| homelab-vllm-gemma4-e4b-bf16-mtp.fill4k | 21.5 | 127.9 | 147.6 | 373 | 6.8 | 0.0 | 15.3 | 8.0 | 0.0 |  |  |
| homelab-vllm-gemma4-e4b-bf16-mtp.single | 21.5 | 139.9 | 154.6 | 106 | 6.5 | 0.0 | 15.3 | 8.0 | 0.0 |  |  |
| homelab-vllm-gemma4-e4b-bf16.conc32 | 21.5 | 986.7 | 34.9 | 1907 | 28.6 | 0.0 | 15.2 | 9.2 | 0.0 |  |  |
| homelab-vllm-gemma4-e4b-bf16.conc8 | 21.5 | 357.7 | 47.5 | 696 | 21.1 | 0.0 | 15.2 | 9.2 | 0.0 |  |  |
| homelab-vllm-gemma4-e4b-bf16.desc1 | 21.5 | 49.7 | 50.6 | 114 | 19.8 | 0.0 | 15.2 | 9.3 | 0.0 |  |  |
| homelab-vllm-gemma4-e4b-bf16.desc8 | 21.5 | 353.6 | 48.5 | 519 | 20.6 | 0.0 | 15.2 | 9.3 | 0.0 |  |  |
| homelab-vllm-gemma4-e4b-bf16.fill4k | 21.5 | 48.8 | 50.5 | 370 | 19.8 | 0.0 | 15.2 | 9.2 | 0.0 |  |  |
| homelab-vllm-gemma4-e4b-bf16.img1 | 21.5 | 44.9 | 51.1 | 150 | 19.6 | 0.0 | 15.2 | 9.3 | 0.0 |  |  |
| homelab-vllm-gemma4-e4b-bf16.img8 | 21.5 | 277.2 | 47.6 | 527 | 21.0 | 0.0 | 15.2 | 9.3 | 0.0 |  |  |
| homelab-vllm-gemma4-e4b-bf16.single | 21.5 | 50.3 | 50.7 | 100 | 19.7 | 0.0 | 15.2 | 9.2 | 0.0 |  |  |
| homelab-vllm-gemma4-e4b-fp8-runtime.conc32 | 21.5 | 1219.7 | 42.9 | 1538 | 23.3 | 0.0 | 11.0 | 14.3 | 0.0 |  |  |
| homelab-vllm-gemma4-e4b-fp8-runtime.conc8 | 21.5 | 493.5 | 67.2 | 689 | 14.9 | 0.0 | 11.0 | 14.3 | 0.0 |  |  |
| homelab-vllm-gemma4-e4b-fp8-runtime.fill4k | 21.5 | 70.4 | 74.0 | 365 | 13.5 | 0.0 | 11.0 | 14.3 | 0.0 |  |  |
| homelab-vllm-gemma4-e4b-fp8-runtime.single | 21.5 | 73.6 | 74.5 | 98 | 13.4 | 0.0 | 11.0 | 14.3 | 0.0 |  |  |
| homelab-vllm-gemma4-fp8.conc32 | 29.1 | 165.6 | 18.8 | 66943 | 53.3 | 0.0 | 25.8 | 1.3 | 0.0 |  |  |
| homelab-vllm-gemma4-fp8.conc8 | 29.1 | 146.5 | 21.2 | 3463 | 47.3 | 0.0 | 25.8 | 1.3 | 0.0 |  |  |
| homelab-vllm-gemma4-fp8.fill4k | 29.1 | 21.5 | 24.0 | 2511 | 41.7 | 0.0 | 25.8 | 1.3 | 0.0 |  |  |
| homelab-vllm-gemma4-fp8.single | 29.1 | 23.0 | 24.1 | 1062 | 41.6 | 0.0 | 25.8 | 1.3 | 0.0 |  |  |
| homelab-vllm-llama8b-bf16.conc32 | 35.7 | 750.9 | 26.3 | 2456 | 38.0 | 0.0 | 15.0 | 10.5 | 0.0 |  |  |
| homelab-vllm-llama8b-bf16.conc8 | 35.7 | 246.8 | 33.0 | 1102 | 30.3 | 0.0 | 15.0 | 10.5 | 0.0 |  |  |
| homelab-vllm-llama8b-bf16.fill4k | 35.7 | 34.9 | 36.4 | 608 | 27.5 | 0.0 | 15.0 | 10.5 | 0.0 |  |  |
| homelab-vllm-llama8b-bf16.single | 35.7 | 35.8 | 36.1 | 154 | 27.7 | 0.0 | 15.0 | 10.5 | 0.0 |  |  |
| homelab-vllm-llama8b-fp8-runtime.conc32 | 35.7 | 1025.4 | 38.0 | 2472 | 26.3 | 0.0 | 8.5 | 16.6 | 0.0 |  |  |
| homelab-vllm-llama8b-fp8-runtime.conc8 | 35.7 | 386.7 | 53.9 | 1107 | 18.5 | 0.0 | 8.5 | 16.6 | 0.0 |  |  |
| homelab-vllm-llama8b-fp8-runtime.fill4k | 35.7 | 58.3 | 62.5 | 605 | 16.0 | 0.0 | 8.5 | 16.6 | 0.0 |  |  |
| homelab-vllm-llama8b-fp8-runtime.single | 35.7 | 61.0 | 61.9 | 152 | 16.1 | 0.0 | 8.5 | 16.6 | 0.0 |  |  |
| homelab-vllm-llama8b-fp8.conc32 | 10.2 | 1025.9 | 37.6 | 2403 | 26.6 | 0.0 | 8.5 | 17.0 | 0.0 |  |  |
| homelab-vllm-llama8b-fp8.conc8 | 10.2 | 385.3 | 53.5 | 1096 | 18.7 | 0.0 | 8.5 | 17.0 | 0.0 |  |  |
| homelab-vllm-llama8b-fp8.fill4k | 10.2 | 58.1 | 62.3 | 604 | 16.1 | 0.0 | 8.5 | 17.0 | 0.0 |  |  |
| homelab-vllm-llama8b-fp8.single | 10.2 | 60.7 | 61.6 | 148 | 16.2 | 0.0 | 8.5 | 17.0 | 0.0 |  |  |
| homelab-vllm-llama8b-w8a8.conc32 | 9.6 | 248.7 | 11.6 | 21717 | 86.5 | 0.0 | 8.5 | 17.1 | 0.0 |  |  |
| homelab-vllm-llama8b-w8a8.conc8 | 9.6 | 119.2 | 21.2 | 10291 | 47.1 | 0.0 | 8.5 | 17.1 | 0.0 |  |  |
| homelab-vllm-llama8b-w8a8.fill4k | 9.6 | 18.3 | 22.3 | 5135 | 44.7 | 0.0 | 8.5 | 17.1 | 0.0 |  |  |
| homelab-vllm-llama8b-w8a8.single | 9.6 | 21.1 | 22.3 | 1342 | 44.9 | 0.0 | 8.5 | 17.1 | 0.0 |  |  |
| homelab-vllm-muse-glimmer-30b-fp8-dflash.conc32 |  | 206.1 | 14.2 | 39820 | 70.6 | 0.0 | 20.2 | 2.4 | 0.0 |  |  |
| homelab-vllm-muse-glimmer-30b-fp8-dflash.conc4-32k |  | 11.3 | 4.5 | 23796 | 224.1 | 0.0 | 20.2 | 2.4 | 0.0 |  |  |
| homelab-vllm-muse-glimmer-30b-fp8-dflash.conc8 |  | 184.4 | 26.2 | 915 | 38.2 | 0.0 | 20.2 | 2.4 | 0.0 |  |  |
| homelab-vllm-muse-glimmer-30b-fp8-dflash.ctx128k |  | 2.6 | 39.9 | 90597 | 25.1 | 0.0 | 20.2 | 2.4 | 0.0 |  |  |
| homelab-vllm-muse-glimmer-30b-fp8-dflash.ctx32k-1 |  | 33.1 | 51.3 | 698 | 19.5 | 0.0 | 20.2 | 2.4 | 0.0 |  |  |
| homelab-vllm-muse-glimmer-30b-fp8-dflash.ctx32k-4 |  | 53.2 | 26.6 | 922 | 37.6 | 0.0 | 20.2 | 2.4 | 0.0 |  |  |
| homelab-vllm-muse-glimmer-30b-fp8-dflash.ctx32k |  | 10.2 | 47.2 | 20152 | 21.2 | 0.0 | 20.2 | 2.4 | 0.0 |  |  |
| homelab-vllm-muse-glimmer-30b-fp8-dflash.ctx60k-4 |  | 34.4 | 26.4 | 1171 | 37.9 | 0.0 | 20.2 | 2.4 | 0.0 |  |  |
| homelab-vllm-muse-glimmer-30b-fp8-dflash.ctx64k |  | 5.2 | 36.9 | 42018 | 27.1 | 0.0 | 20.2 | 2.4 | 0.0 |  |  |
| homelab-vllm-muse-glimmer-30b-fp8-dflash.ctx8k |  | 24.2 | 48.8 | 4928 | 20.5 | 0.0 | 20.2 | 2.4 | 0.0 |  |  |
| homelab-vllm-muse-glimmer-30b-fp8-dflash.desc1 |  | 45.1 | 48.8 | 427 | 20.5 | 0.0 | 20.2 | 2.4 | 0.0 |  |  |
| homelab-vllm-muse-glimmer-30b-fp8-dflash.desc8 |  | 153.1 | 23.0 | 1001 | 43.5 | 0.0 | 20.2 | 2.4 | 0.0 |  |  |
| homelab-vllm-muse-glimmer-30b-fp8-dflash.fill4k |  | 42.4 | 55.0 | 2504 | 18.2 | 0.0 | 20.2 | 2.4 | 0.0 |  |  |
| homelab-vllm-muse-glimmer-30b-fp8-dflash.img1 |  | 15.7 | 79.1 | 3549 | 12.6 | 0.0 | 20.2 | 2.4 | 0.0 |  |  |
| homelab-vllm-muse-glimmer-30b-fp8-dflash.img8 |  | 19.0 | 4.4 | 12937 | 228.1 | 0.0 | 20.2 | 2.4 | 0.0 |  |  |
| homelab-vllm-muse-glimmer-30b-fp8-dflash.single |  | 56.9 | 63.3 | 654 | 15.8 | 0.0 | 20.2 | 2.4 | 0.0 |  |  |
| homelab-vllm-qwen3-8b-bf16.conc32 | 16.4 | 737.5 | 25.8 | 2387 | 38.8 | 0.0 | 15.3 | 10.5 | 0.0 |  |  |
| homelab-vllm-qwen3-8b-bf16.conc8 | 16.4 | 241.9 | 31.8 | 890 | 31.4 | 0.0 | 15.3 | 10.5 | 0.0 |  |  |
| homelab-vllm-qwen3-8b-bf16.fill4k | 16.4 | 34.0 | 35.4 | 598 | 28.3 | 0.0 | 15.3 | 10.5 | 0.0 |  |  |
| homelab-vllm-qwen3-8b-bf16.single | 16.4 | 34.8 | 35.1 | 138 | 28.5 | 0.0 | 15.3 | 10.5 | 0.0 |  |  |
| homelab-vllm-qwen3-8b-fp8-runtime.conc32 | 16.4 | 998.1 | 36.8 | 2429 | 27.2 | 0.0 | 8.8 | 16.6 | 0.0 |  |  |
| homelab-vllm-qwen3-8b-fp8-runtime.conc8 | 16.4 | 372.1 | 51.5 | 1075 | 19.4 | 0.0 | 8.8 | 16.6 | 0.0 |  |  |
| homelab-vllm-qwen3-8b-fp8-runtime.fill4k | 16.4 | 55.6 | 59.2 | 581 | 16.9 | 0.0 | 8.8 | 16.6 | 0.0 |  |  |
| homelab-vllm-qwen3-8b-fp8-runtime.single | 16.4 | 57.7 | 58.5 | 134 | 17.1 | 0.0 | 8.8 | 16.6 | 0.0 |  |  |
| homelab-vllm-qwen3-8b-fp8.conc32 | 9.4 | 589.0 | 22.7 | 5307 | 44.0 | 0.0 | 8.8 | 16.9 | 0.0 |  |  |
| homelab-vllm-qwen3-8b-fp8.conc8 | 9.4 | 220.3 | 31.5 | 2354 | 31.8 | 0.0 | 8.8 | 16.9 | 0.0 |  |  |
| homelab-vllm-qwen3-8b-fp8.fill4k | 9.4 | 31.8 | 34.4 | 1227 | 29.1 | 0.0 | 8.8 | 16.9 | 0.0 |  |  |
| homelab-vllm-qwen3-8b-fp8.single | 9.4 | 33.6 | 34.2 | 279 | 29.2 | 0.0 | 8.8 | 16.9 | 0.0 |  |  |
| homelab-vllm-qwen3-coder-30b-a3b-awq.conc32 | 19.7 | 1137.0 | 37.1 | 561 | 26.9 | 0.0 | 8.5 | 17.2 | 0.0 |  |  |
| homelab-vllm-qwen3-coder-30b-a3b-awq.conc4-32k | 19.7 | 32.9 | 12.3 | 10549 | 81.1 | 0.0 | 8.5 | 17.2 | 0.0 |  |  |
| homelab-vllm-qwen3-coder-30b-a3b-awq.conc8 | 19.7 | 522.5 | 68.3 | 364 | 14.6 | 0.0 | 8.5 | 17.2 | 0.0 |  |  |
| homelab-vllm-qwen3-coder-30b-a3b-awq.ctx128k | 19.7 | 3.6 | 32.8 | 63556 | 30.5 | 0.0 | 8.5 | 17.2 | 0.0 |  |  |
| homelab-vllm-qwen3-coder-30b-a3b-awq.ctx256k | 19.7 | 1.0 | 18.9 | 234052 | 52.8 | 0.0 | 8.5 | 17.2 | 0.0 |  |  |
| homelab-vllm-qwen3-coder-30b-a3b-awq.ctx32k-1 | 19.7 | 62.3 | 71.9 | 373 | 13.9 | 0.0 | 8.5 | 17.2 | 0.0 |  |  |
| homelab-vllm-qwen3-coder-30b-a3b-awq.ctx32k-4 | 19.7 | 162.7 | 56.9 | 703 | 17.6 | 0.0 | 8.5 | 17.2 | 0.0 |  |  |
| homelab-vllm-qwen3-coder-30b-a3b-awq.ctx32k | 19.7 | 26.6 | 71.8 | 6066 | 13.9 | 0.0 | 8.5 | 17.2 | 0.0 |  |  |
| homelab-vllm-qwen3-coder-30b-a3b-awq.ctx60k-4 | 19.7 | 90.7 | 42.3 | 2151 | 23.6 | 0.0 | 8.5 | 17.2 | 0.0 |  |  |
| homelab-vllm-qwen3-coder-30b-a3b-awq.ctx64k | 19.7 | 10.8 | 51.0 | 18779 | 19.6 | 0.0 | 8.5 | 17.2 | 0.0 |  |  |
| homelab-vllm-qwen3-coder-30b-a3b-awq.ctx8k | 19.7 | 76.6 | 105.2 | 919 | 9.5 | 0.0 | 8.5 | 17.2 | 0.0 |  |  |
| homelab-vllm-qwen3-coder-30b-a3b-awq.fill4k | 19.7 | 108.2 | 118.3 | 409 | 8.5 | 0.0 | 8.5 | 17.2 | 0.0 |  |  |
| homelab-vllm-qwen3-coder-30b-a3b-awq.single | 19.7 | 111.0 | 113.4 | 107 | 8.8 | 0.0 | 8.5 | 17.2 | 0.0 |  |  |
| homelab-vllm-qwen35-9b-fp8.desc1 | 23.0 | 48.1 | 49.2 | 151 | 20.3 | 0.0 | 12.6 | 11.9 | 0.0 |  |  |
| homelab-vllm-qwen35-9b-fp8.desc8 | 23.0 | 207.0 | 43.2 | 564 | 23.2 | 0.0 | 12.6 | 11.9 | 0.0 |  |  |
| homelab-vllm-qwen35-9b-fp8.img1 | 23.0 | 16.2 | 48.1 | 1497 | 20.8 | 0.0 | 12.6 | 11.9 | 0.0 |  |  |
| homelab-vllm-qwen35-9b-fp8.img8 | 23.0 | 31.1 | 8.1 | 4981 | 123.0 | 0.0 | 12.6 | 11.9 | 0.0 |  |  |
| homelab-vllm-qwen38-27b-fp8-dflash2.conc32 |  | 220.8 | 30.5 | 54263 | 32.8 | 0.0 | 16.6 | 5.8 | 0.0 |  |  |
| homelab-vllm-qwen38-27b-fp8-dflash2.conc4-32k |  | 9.6 | 3.8 | 43084 | 260.6 | 0.0 | 16.6 | 5.8 | 0.0 |  |  |
| homelab-vllm-qwen38-27b-fp8-dflash2.conc8 |  | 223.6 | 34.6 | 827 | 28.9 | 0.0 | 16.6 | 5.8 | 0.0 |  |  |
| homelab-vllm-qwen38-27b-fp8-dflash2.ctx128k |  | 1.9 | 49.8 | 128164 | 20.1 | 0.0 | 16.6 | 5.8 | 0.0 |  |  |
| homelab-vllm-qwen38-27b-fp8-dflash2.ctx256k |  | 0.7 | 31.5 | 356261 | 31.8 | 0.0 | 16.6 | 5.8 | 0.0 |  |  |
| homelab-vllm-qwen38-27b-fp8-dflash2.ctx32k-1 |  | 33.3 | 46.1 | 1194 | 21.7 | 0.0 | 16.6 | 5.8 | 0.0 |  |  |
| homelab-vllm-qwen38-27b-fp8-dflash2.ctx32k-4 |  | 30.9 | 13.0 | 25871 | 77.0 | 0.0 | 16.6 | 5.8 | 0.0 |  |  |
| homelab-vllm-qwen38-27b-fp8-dflash2.ctx32k |  | 9.3 | 52.2 | 22727 | 19.1 | 0.0 | 16.6 | 5.8 | 0.0 |  |  |
| homelab-vllm-qwen38-27b-fp8-dflash2.ctx60k-4 |  | 13.5 | 7.2 | 58164 | 139.2 | 0.0 | 16.6 | 5.8 | 0.0 |  |  |
| homelab-vllm-qwen38-27b-fp8-dflash2.ctx64k |  | 4.5 | 52.2 | 52135 | 19.1 | 0.0 | 16.6 | 5.8 | 0.0 |  |  |
| homelab-vllm-qwen38-27b-fp8-dflash2.ctx8k |  | 27.0 | 57.7 | 5095 | 17.3 | 0.0 | 16.6 | 5.8 | 0.0 |  |  |
| homelab-vllm-qwen38-27b-fp8-dflash2.desc1 |  | 49.8 | 52.2 | 309 | 19.2 | 0.0 | 16.6 | 5.8 | 0.0 |  |  |
| homelab-vllm-qwen38-27b-fp8-dflash2.desc8 |  | 150.8 | 31.5 | 596 | 31.7 | 0.0 | 16.6 | 5.8 | 0.0 |  |  |
| homelab-vllm-qwen38-27b-fp8-dflash2.fill4k |  | 40.4 | 53.9 | 2536 | 18.6 | 0.0 | 16.6 | 5.8 | 0.0 |  |  |
| homelab-vllm-qwen38-27b-fp8-dflash2.img1 |  | 12.9 | 61.9 | 3032 | 16.2 | 0.0 | 16.6 | 5.8 | 0.0 |  |  |
| homelab-vllm-qwen38-27b-fp8-dflash2.img8 |  | 18.5 | 4.1 | 9684 | 244.1 | 0.0 | 16.6 | 5.8 | 0.0 |  |  |
| homelab-vllm-qwen38-27b-fp8-dflash2.single |  | 43.9 | 45.7 | 645 | 21.9 | 0.0 | 16.6 | 5.8 | 0.0 |  |  |

## Other benchmarks

| bench | metric | mean | disk GB | mem peak GiB | power W | temp °C | energy kJ |
|---|---|---|---|---|---|---|---|
| homelab-asr-whisper | audio samples/s | 5.263 | 24.7 | 0 | 0.0 | 0 |  |
| homelab-comfyui-ace-step15 | generations/s (images, clips or songs) | 0.059 | 10.0 | 0.0 | 0.0 | 0 |  |
| homelab-comfyui-flux-dev-fp8 | generations/s (images, clips or songs) | 0.055 | 17.2 | 0.0 | 0.0 | 0 |  |
| homelab-comfyui-flux-schnell | generations/s (images, clips or songs) | 0.225 | 17.2 | 0.0 | 0.0 | 0 |  |
| homelab-comfyui-flux1-dev-bf16 | generations/s (images, clips or songs) | 0.046 | 20.9 | 0.0 | 0.0 | 0 |  |
| homelab-comfyui-flux2-dev-fp8 | generations/s (images, clips or songs) | 0.009 | 89.4 | 0.0 | 0.0 | 0 |  |
| homelab-comfyui-krea2-turbo | generations/s (images, clips or songs) | 0.075 | 18.6 | 0.0 | 0.0 | 0 |  |
| homelab-comfyui-qwen-image-21-bf16-rec | generations/s (images, clips or songs) | 0.032 | 39.7 | 0.0 | 0.0 | 0 |  |
| homelab-comfyui-qwen-image-21-bf16 | generations/s (images, clips or songs) | 0.060 | 39.7 | 0.0 | 0.0 | 0 |  |
| homelab-comfyui-qwen-image-21-int8 | generations/s (images, clips or songs) | 0.040 | 39.7 | 0.0 | 0.0 | 0 |  |
| homelab-comfyui-stable-audio3-music | generations/s (images, clips or songs) | 0.584 | 12.7 | 0.0 | 0.0 | 0 |  |
| homelab-comfyui-stable-audio3-sfx | generations/s (images, clips or songs) | 2.453 | 12.7 | 0.0 | 0.0 | 0 |  |
| homelab-comfyui-wan22-5b-ti2v | generations/s (images, clips or songs) | 0.004 | 104.1 | 0.0 | 0.0 | 0 |  |
| homelab-comfyui-wan22-a14b-t2v | generations/s (images, clips or songs) | 0.001 | 104.1 | 0.0 | 0.0 | 0 |  |
| homelab-comfyui-z-image-turbo | generations/s (images, clips or songs) | 0.160 | 20.9 | 0.0 | 0.0 | 0 |  |

## Failures

- `homelab-comfyui-flux2-dev-bf16-rec`: failed (return code -15)
- `homelab-comfyui-flux2-dev-bf16`: failed (return code -15)
- `homelab-comfyui-hunyuan3d21`: failed (return code 1)
- `homelab-comfyui-idol`: failed (return code 1)
- `homelab-comfyui-pid-flux1-4step`: failed (return code 1)
- `homelab-comfyui-pixal3d-int8`: failed (return code 1)
- `homelab-comfyui-seedvr2-3b-fp16`: failed (return code 1)
- `homelab-comfyui-seedvr2-7b-fp16`: failed (return code 1)
- `homelab-comfyui-sr-nomos2-dat2`: failed (return code 1)
- `homelab-comfyui-sr-realesrgan`: failed (return code 1)
- `homelab-comfyui-sr-ultrasharpv2`: failed (return code 1)
- `homelab-comfyui-trellis2-bf16`: failed (return code 1)
- `homelab-comfyui-trellis2-int8-textured`: failed (return code 1)
- `homelab-comfyui-trellis2-int8`: failed (return code 1)
- `homelab-comfyui-triposplat`: failed (return code 1)
- `homelab-comfyui-wan22-a14b-t2v-fp16`: failed (return code -15)
- `homelab-comfyui-zimage-refine`: failed (return code 1)
- `homelab-llamacpp-inkling2-mini-bf16-conc1`: missing-end (return code None)
- `homelab-llamacpp-inkling2-mini-bf16-conc32`: failed (return code 1)
- `homelab-llamacpp-inkling2-mini-bf16-conc8`: failed (return code 1)
- `homelab-llamacpp-kolibri11-iq4xs-conc1`: failed (return code 1)
- `homelab-llamacpp-kolibri11-iq4xs-conc4`: failed (return code 1)
- `homelab-llamacpp-kolibri11-q2k-conc1`: failed (return code 1)
- `homelab-llamacpp-kolibri11-q2k-conc4`: failed (return code 1)
- `homelab-llamacpp-kolibri11-q4km-conc1`: failed (return code 1)
- `homelab-llamacpp-kolibri11-q4km-conc4`: failed (return code 1)
- `homelab-llamacpp-kolibri11-q6k-conc1`: failed (return code 1)
- `homelab-llamacpp-kolibri11-q6k-conc4`: failed (return code 1)
- `homelab-llamacpp-kolibri11-q8-conc1`: failed (return code 1)
- `homelab-llamacpp-kolibri11-q8-conc4`: failed (return code 1)
- `homelab-llamacpp-muse-glimmer-30b-bf16-dflash-conc1`: failed (return code 1)
- `homelab-llamacpp-muse-glimmer-30b-bf16-dflash-conc32`: failed (return code 1)
- `homelab-llamacpp-muse-glimmer-30b-bf16-dflash-conc8`: failed (return code 1)
- `homelab-llamacpp-raon1-mini-iq4xs-conc1`: failed (return code 1)
- `homelab-llamacpp-raon1-mini-iq4xs-conc4`: failed (return code 1)
- `homelab-llamacpp-raon1-mini-q4km-conc1`: failed (return code 1)
- `homelab-llamacpp-raon1-mini-q4km-conc4`: failed (return code 1)
- `homelab-llamacpp-raon1-mini-q6k-conc1`: failed (return code 1)
- `homelab-llamacpp-raon1-mini-q6k-conc4`: failed (return code 1)
- `homelab-llamacpp-raon1-mini-q8-conc1`: failed (return code 1)
- `homelab-llamacpp-raon1-mini-q8-conc4`: failed (return code 1)
- `homelab-llamacpp-raon1-mini-q8-dflash-conc1`: failed (return code 1)
- `homelab-llamacpp-raon1-mini-q8-dflash-conc4`: failed (return code 1)
- `homelab-vllm-kimi-linear-48b-a3b-awq.single`: missing-end (return code None)
- `homelab-vllm-minicpmv47-35b-a3b-int4.img1`: running (return code None)
- `homelab-vllm-qwen4-35b-a3b-fp8-mtp.single`: missing-end (return code None)
- `homelab-vllm-qwen4-35b-a3b-fp8-nospec.single`: missing-end (return code None)
