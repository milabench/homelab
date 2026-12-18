# Homelab run `homelab.2026-11-11_00-11-41`

915 results: failed 45, killed-oom 9, missing-end 10, ok 851

## Serving (per pass)

| bench | disk GB | out tok/s | tok/s/user | TTFT p50 ms | TPOT p50 ms | mem peak GiB | weights GiB | KV GiB | power W | energy kJ | tok/J |
|---|---|---|---|---|---|---|---|---|---|---|---|
| homelab-batch-gemma4-26b-a4b-nvfp4.classify | 18.8 | 72.7 | 0.6 | 15699 | 1740.4 | 97.9 | 18.1 | 45.9 | 55.6 | 12.4 | 1.32 |
| homelab-batch-gemma4-26b-a4b-nvfp4.longdoc | 18.8 | 256.5 | 4.3 | 8371 | 234.5 | 99.9 | 18.1 | 45.9 | 43.4 | 22.0 | 5.96 |
| homelab-batch-gemma4-26b-a4b-nvfp4.summarize | 18.8 | 552.2 | 2.3 | 5780 | 438.6 | 99.9 | 18.1 | 45.9 | 42.4 | 20.0 | 13.11 |
| homelab-batch-gemma4-31b-nvfp4.classify | 23.3 | 14.6 | 0.2 | 100885 | 5512.3 | 89.4 | 19.8 | 44.1 | 52.0 | 58.0 | 0.28 |
| homelab-batch-gemma4-31b-nvfp4.longdoc | 23.3 | 67.5 | 1.4 | 95945 | 713.3 | 89.5 | 19.8 | 44.1 | 46.6 | 90.2 | 1.45 |
| homelab-batch-gemma4-31b-nvfp4.summarize | 23.3 | 131.8 | 1.7 | 346017 | 603.8 | 89.4 | 19.8 | 44.1 | 43.5 | 86.2 | 3.04 |
| homelab-batch-gemma4-e2b-fp8.classify |  | 103.7 | 0.8 | 11085 | 1227.4 | 35.5 | 7.8 | 8.0 | 46.1 | 7.2 | 2.28 |
| homelab-batch-gemma4-e2b-fp8.longdoc |  | 509.8 | 8.7 | 5666 | 115.5 | 33.6 | 7.8 | 8.0 | 43.3 | 11.1 | 11.81 |
| homelab-batch-gemma4-e2b-fp8.summarize |  | 1186.4 | 5.0 | 3881 | 200.0 | 35.5 | 7.8 | 8.0 | 43.5 | 9.6 | 27.31 |
| homelab-batch-qwen36-35b-a3b-nvfp4.classify | 23.5 | 67.1 | 0.8 | 21235 | 1291.8 | 66.0 | 20.3 | 8.4 | 49.3 | 11.9 | 1.38 |
| homelab-batch-qwen36-35b-a3b-nvfp4.longdoc | 23.5 | 223.7 | 4.4 | 16805 | 228.7 | 68.0 | 20.3 | 8.4 | 39.1 | 22.7 | 5.77 |
| homelab-batch-qwen36-35b-a3b-nvfp4.summarize | 23.5 | 374.0 | 4.6 | 120887 | 218.4 | 68.0 | 20.3 | 8.4 | 36.9 | 25.8 | 10.16 |
| homelab-docparse-chandra-ocr2.c1 | 10.6 | 20.3 |  | 2188 |  | 37.6 | 8.6 | 13.2 | 26.3 | 38.8 | 0.78 |
| homelab-docparse-chandra-ocr2.c8 | 10.6 | 127.8 |  | 2325 |  | 47.7 | 8.6 | 13.2 | 30.1 | 20.4 | 4.28 |
| homelab-docparse-deepseek-ocr2.c1 | 6.8 | 134.7 |  | 385 |  | 29.9 | 6.3 | 11.2 | 22.2 | 2.9 | 6.13 |
| homelab-docparse-deepseek-ocr2.c8 | 6.8 | 321.1 |  | 455 |  | 33.8 | 6.3 | 11.2 | 24.3 | 4.8 | 13.35 |
| homelab-docparse-docling.c1 |  | 0.0 |  |  |  | 13.4 |  |  | 16.6 | 0.2 |  |
| homelab-docparse-docling.c8 |  | 0.0 |  |  |  | 60.8 |  |  | 27.2 | 0.4 |  |
| homelab-docparse-dots-mocr.c1 | 6.1 | 47.7 |  | 3226 |  | 55.2 | 5.9 | 27.1 | 31.7 | 16.9 | 1.52 |
| homelab-docparse-dots-mocr.c8 | 6.1 | 107.3 |  | 3328 |  | 61.7 | 5.9 | 27.1 | 37.0 | 35.1 | 2.92 |
| homelab-docparse-gemma4-26b-a4b-nvfp4-mtp.c1 | 19.7 | 82.4 |  | 367 |  | 58.6 | 18.9 | 12.2 | 24.3 | 10.8 | 3.40 |
| homelab-docparse-gemma4-26b-a4b-nvfp4-mtp.c8 | 19.7 | 311.1 |  | 515 |  | 60.5 | 18.9 | 12.2 | 26.9 | 7.9 | 11.64 |
| homelab-docparse-gemma4-31b-nvfp4-mtp.c1 | 24.3 | 33.4 |  | 490 |  | 81.9 | 20.6 | 44.1 | 24.6 | 28.5 | 1.37 |
| homelab-docparse-gemma4-31b-nvfp4-mtp.c8 | 24.3 | 144.9 |  | 747 |  | 83.7 | 20.6 | 44.1 | 28.7 | 24.4 | 5.07 |
| homelab-docparse-gemma4-e4b.c1 | 16.0 | 19.5 |  | 220 |  | 52.1 | 15.1 | 23.7 | 25.3 | 26.9 | 0.78 |
| homelab-docparse-gemma4-e4b.c8 | 16.0 | 113.7 |  | 317 |  | 53.4 | 15.1 | 23.7 | 23.9 | 12.0 | 4.78 |
| homelab-docparse-glm-ocr.c1 | 2.7 | 121.7 |  | 1075 |  | 39.0 | 2.3 | 24.3 | 28.4 | 3.0 | 4.35 |
| homelab-docparse-glm-ocr.c8 | 2.7 | 350.0 |  | 1159 |  | 40.3 | 2.3 | 24.3 | 40.7 | 5.1 | 8.70 |
| homelab-docparse-granite-docling-258m.c1 | 0.8 | 342.8 |  | 295 |  | 35.5 | 0.6 | 21.5 | 22.9 | 3.4 | 15.07 |
| homelab-docparse-granite-docling-258m.c8 | 0.8 | 1302.9 |  | 326 |  | 41.1 | 0.6 | 21.5 | 24.6 | 2.4 | 53.13 |
| homelab-docparse-lightonocr3-0p8b.c1 | 1.7 | 108.9 |  | 542 |  | 22.7 | 1.6 | 8.0 | 25.6 | 4.2 | 4.32 |
| homelab-docparse-lightonocr3-0p8b.c8 | 1.7 | 345.6 |  | 662 |  | 24.9 | 1.6 | 8.0 | 27.5 | 5.7 | 12.69 |
| homelab-docparse-lightonocr3-4b.c1 | 9.1 | 20.6 |  | 1510 |  | 40.2 | 8.6 | 18.0 | 25.8 | 22.0 | 0.80 |
| homelab-docparse-lightonocr3-4b.c8 | 9.1 | 128.5 |  | 1708 |  | 42.2 | 8.6 | 18.0 | 30.7 | 14.2 | 4.22 |
| homelab-docparse-mineru25-pro.c1 | 2.3 | 0.0 |  |  |  | 24.4 | 2.2 | 9.0 | 28.4 | 2.7 |  |
| homelab-docparse-mineru25-pro.c8 | 2.3 | 0.0 |  |  |  | 26.4 | 2.2 | 9.0 | 41.4 | 3.7 |  |
| homelab-docparse-nanonets-ocr2-3b.c1 | 7.5 | 29.2 |  | 1361 |  | 50.3 | 7.2 | 26.7 | 26.5 | 16.3 | 1.10 |
| homelab-docparse-nanonets-ocr2-3b.c8 | 7.5 | 91.6 |  | 1438 |  | 52.2 | 7.2 | 26.7 | 27.8 | 21.7 | 3.30 |
| homelab-docparse-nemotron35-parse.c1 | 2.7 | 270.4 |  | 664 |  | 42.6 | 1.2 | 30.0 | 28.4 | 1.8 | 9.75 |
| homelab-docparse-nemotron35-parse.c8 | 2.7 | 837.6 |  | 697 |  | 46.6 | 1.2 | 30.0 | 40.2 | 2.7 | 21.01 |
| homelab-docparse-olmocr2-7b-fp8.c1 | 10.1 | 27.8 |  | 592 |  | 49.8 | 9.6 | 28.0 | 24.3 | 14.4 | 1.16 |
| homelab-docparse-olmocr2-7b-fp8.c8 | 10.1 | 176.3 |  | 648 |  | 50.9 | 9.6 | 28.0 | 27.4 | 8.6 | 6.50 |
| homelab-docparse-paddleocr-vl16.c1 | 1.9 | 0.0 |  |  |  | 42.3 | 1.8 | 27.0 | 16.0 | 1.3 |  |
| homelab-docparse-paddleocr-vl16.c8 | 1.9 | 0.0 |  |  |  | 44.7 | 1.8 | 27.0 | 17.2 | 4.4 |  |
| homelab-docparse-ppocrv6.c1 |  | 0.0 |  |  |  | 9.2 |  |  | 5.5 | 1.2 |  |
| homelab-docparse-ppocrv6.c8 |  | 0.0 |  |  |  | 19.7 |  |  | 5.7 | 3.3 |  |
| homelab-docparse-qwen35-2b.c1 | 4.6 | 41.7 |  | 614 |  | 25.0 | 4.2 | 8.0 | 24.3 | 8.8 | 1.73 |
| homelab-docparse-qwen35-2b.c8 | 4.6 | 298.7 |  | 657 |  | 26.6 | 4.2 | 8.0 | 29.3 | 4.6 | 10.40 |
| homelab-docparse-qwen36-35b-a3b-nvfp4-mtp.c1 | 23.5 | 121.7 |  | 1118 |  | 61.3 | 21.9 | 8.0 | 28.8 | 3.6 | 4.29 |
| homelab-docparse-qwen36-35b-a3b-nvfp4-mtp.c8 | 23.5 | 287.9 |  | 1352 |  | 62.9 | 21.9 | 8.0 | 37.9 | 7.2 | 7.66 |
| homelab-docparse-qwen3vl-8b-fp8.c1 | 10.6 | 21.0 |  | 1159 |  | 77.4 | 10.1 | 54.0 | 22.7 | 17.4 | 0.93 |
| homelab-docparse-qwen3vl-8b-fp8.c8 | 10.6 | 73.5 |  | 1261 |  | 79.0 | 10.1 | 54.0 | 25.1 | 22.5 | 2.95 |
| homelab-docparse-tesseract.c1 |  | 0.0 |  |  |  | 11.6 |  |  | 5.5 | 0.3 |  |
| homelab-docparse-tesseract.c8 |  | 0.0 |  |  |  | 30.4 |  |  | 5.4 | 0.1 |  |
| homelab-embed-bge-m3.doc2k-b32 | 4.6 | 0.0 |  | 1699 |  | 15.0 | 1.1 |  | 65.1 | 0.4 |  |
| homelab-embed-bge-m3.doc512-b256 | 4.6 | 0.0 |  | 3110 |  | 15.1 | 1.1 |  | 61.6 | 0.7 |  |
| homelab-embed-bge-m3.doc512-b32 | 4.6 | 0.0 |  | 784 |  | 15.1 | 1.1 |  | 59.5 | 0.4 |  |
| homelab-embed-bge-m3.doc8k-b4 | 4.6 | 0.0 |  | 1322 |  | 14.9 | 1.1 |  | 68.0 | 0.6 |  |
| homelab-embed-bge-m3.query-c1 | 4.6 | 0.0 |  | 9 |  | 14.1 | 1.1 |  | 17.8 | 0.0 |  |
| homelab-embed-bge-m3.query-c32 | 4.6 | 0.0 |  | 32 |  | 14.1 | 1.1 |  | 32.8 | 0.0 |  |
| homelab-embed-harrier-0.6b.doc2k-b32 | 1.2 | 0.0 |  | 2952 |  | 78.2 | 1.1 | 64.7 | 59.3 | 0.7 |  |
| homelab-embed-harrier-0.6b.doc512-b256 | 1.2 | 0.0 |  | 5304 |  | 78.4 | 1.1 | 64.7 | 56.4 | 1.1 |  |
| homelab-embed-harrier-0.6b.doc512-b32 | 1.2 | 0.0 |  | 1323 |  | 78.2 | 1.1 | 64.7 | 54.8 | 0.5 |  |
| homelab-embed-harrier-0.6b.doc8k-b4 | 1.2 | 0.0 |  | 2152 |  | 78.2 | 1.1 | 64.7 | 62.4 | 1.0 |  |
| homelab-embed-harrier-0.6b.query-c1 | 1.2 | 0.0 |  | 13 |  | 77.0 | 1.1 | 64.7 | 17.6 | 0.0 |  |
| homelab-embed-harrier-0.6b.query-c32 | 1.2 | 0.0 |  | 37 |  | 76.6 | 1.1 | 64.7 | 30.0 | 0.0 |  |
| homelab-embed-nemotron35-1b-bf16.doc2k-b32 |  | 0.0 |  | 4239 |  | 16.6 | 3.0 |  | 64.6 | 1.0 |  |
| homelab-embed-nemotron35-1b-bf16.doc512-b256 |  | 0.0 |  | 7504 |  | 16.6 | 3.0 |  | 63.2 | 1.9 |  |
| homelab-embed-nemotron35-1b-bf16.doc512-b32 |  | 0.0 |  | 1879 |  | 16.5 | 3.0 |  | 62.7 | 0.9 |  |
| homelab-embed-nemotron35-1b-bf16.doc8k-b4 |  | 0.0 |  | 3063 |  | 16.6 | 3.0 |  | 64.4 | 1.5 |  |
| homelab-embed-nemotron35-1b-bf16.query-c1 |  | 0.0 |  | 15 |  | 13.5 | 3.0 |  | 19.6 | 0.0 |  |
| homelab-embed-nemotron35-1b-bf16.query-c32 |  | 0.0 |  | 50 |  | 13.5 | 3.0 |  | 37.7 | 0.1 |  |
| homelab-embed-nemotron35-1b-nvfp4.doc2k-b32 |  | 0.0 |  | 2735 |  | 15.2 | 1.2 |  | 50.8 | 0.5 |  |
| homelab-embed-nemotron35-1b-nvfp4.doc512-b256 |  | 0.0 |  | 4420 |  | 15.2 | 1.2 |  | 46.3 | 0.8 |  |
| homelab-embed-nemotron35-1b-nvfp4.doc512-b32 |  | 0.0 |  | 1105 |  | 15.3 | 1.2 |  | 45.5 | 0.4 |  |
| homelab-embed-nemotron35-1b-nvfp4.doc8k-b4 |  | 0.0 |  | 2287 |  | 15.3 | 1.2 |  | 59.7 | 1.1 |  |
| homelab-embed-nemotron35-1b-nvfp4.query-c1 |  | 0.0 |  | 11 |  | 12.5 | 1.2 |  | 16.6 | 0.0 |  |
| homelab-embed-nemotron35-1b-nvfp4.query-c32 |  | 0.0 |  | 42 |  | 12.5 | 1.2 |  | 23.1 | 0.1 |  |
| homelab-embed-qwen3-0.6b.doc2k-b32 | 1.2 | 0.0 |  | 2924 |  | 78.5 | 1.1 | 64.7 | 58.8 | 0.6 |  |
| homelab-embed-qwen3-0.6b.doc512-b256 | 1.2 | 0.0 |  | 5243 |  | 78.6 | 1.1 | 64.7 | 55.0 | 1.1 |  |
| homelab-embed-qwen3-0.6b.doc512-b32 | 1.2 | 0.0 |  | 1317 |  | 78.8 | 1.1 | 64.7 | 53.3 | 0.5 |  |
| homelab-embed-qwen3-0.6b.doc8k-b4 | 1.2 | 0.0 |  | 2110 |  | 78.5 | 1.1 | 64.7 | 63.5 | 1.0 |  |
| homelab-embed-qwen3-0.6b.query-c1 | 1.2 | 0.0 |  | 13 |  | 76.8 | 1.1 | 64.7 | 16.0 | 0.0 |  |
| homelab-embed-qwen3-0.6b.query-c32 | 1.2 | 0.0 |  | 36 |  | 76.7 | 1.1 | 64.7 | 36.3 | 0.0 |  |
| homelab-embed-qwen3-8b-bf16.doc2k-b32 | 15.2 | 0.0 |  | 28537 |  | 81.4 | 14.1 | 51.7 | 58.7 | 6.6 |  |
| homelab-embed-qwen3-8b-bf16.doc512-b256 | 15.2 | 0.0 |  | 55147 |  | 81.5 | 14.1 | 51.7 | 58.7 | 12.9 |  |
| homelab-embed-qwen3-8b-bf16.doc512-b32 | 15.2 | 0.0 |  | 13401 |  | 81.4 | 14.1 | 51.7 | 60.2 | 6.4 |  |
| homelab-embed-qwen3-8b-bf16.doc8k-b4 | 15.2 | 0.0 |  | 15502 |  | 81.5 | 14.1 | 51.7 | 59.5 | 7.2 |  |
| homelab-embed-qwen3-8b-bf16.query-c1 | 15.2 | 0.0 |  | 74 |  | 76.3 | 14.1 | 51.7 | 31.3 | 0.4 |  |
| homelab-embed-qwen3-8b-bf16.query-c32 | 15.2 | 0.0 |  | 311 |  | 76.4 | 14.1 | 51.7 | 50.8 | 1.0 |  |
| homelab-embed-qwen3-8b-fp8-runtime.doc2k-b32 | 15.2 | 0.0 |  | 35111 |  | 74.6 | 7.7 | 51.7 | 42.1 | 5.9 |  |
| homelab-embed-qwen3-8b-fp8-runtime.doc512-b256 | 15.2 | 0.0 |  | 68959 |  | 74.6 | 7.7 | 51.7 | 40.7 | 11.2 |  |
| homelab-embed-qwen3-8b-fp8-runtime.doc512-b32 | 15.2 | 0.0 |  | 17191 |  | 74.5 | 7.7 | 51.7 | 39.8 | 5.5 |  |
| homelab-embed-qwen3-8b-fp8-runtime.doc8k-b4 | 15.2 | 0.0 |  | 19234 |  | 74.5 | 7.7 | 51.7 | 44.4 | 6.8 |  |
| homelab-embed-qwen3-8b-fp8-runtime.query-c1 | 15.2 | 0.0 |  | 41 |  | 70.2 | 7.7 | 51.7 | 24.3 | 0.2 |  |
| homelab-embed-qwen3-8b-fp8-runtime.query-c32 | 15.2 | 0.0 |  | 193 |  | 70.1 | 7.7 | 51.7 | 52.2 | 0.6 |  |
| homelab-llamacpp-bonsai25-27b-q2-conc1 | 0.0 | 25.6 | 27.0 | 1309 | 37.0 | 18.9 |  |  | 36.0 | 3.5 | 0.73 |
| homelab-llamacpp-bonsai25-27b-q2-conc4 | 0.0 | 69.5 | 20.0 | 4079 | 49.9 | 28.1 |  |  | 47.1 | 6.8 | 1.50 |
| homelab-llamacpp-bonsai25-27b-q2-mtp-conc1 | 0.0 | 49.1 | 51.3 | 1363 | 19.5 | 20.1 |  |  | 46.0 | 2.3 | 1.10 |
| homelab-llamacpp-bonsai25-27b-q2-mtp-conc4 | 0.0 | 91.4 | 27.3 | 1578 | 36.6 | 29.2 |  |  | 41.5 | 4.6 | 2.24 |
| homelab-llamacpp-deepseek-v4-flash-q2-conc1 | 0.0 | 17.6 | 18.7 | 2517 | 53.4 | 102.5 |  |  | 33.6 | 4.9 | 0.52 |
| homelab-llamacpp-deepseek-v4-flash-q2-conc4 | 0.0 | 37.1 | 10.4 | 6668 | 95.8 | 105.0 |  |  | 39.9 | 10.9 | 0.94 |
| homelab-llamacpp-drtulu2-4b-bf16-conc1 | 9.1 | 27.5 | 27.9 | 297 | 35.8 | 18.9 |  |  | 27.0 | 2.5 | 1.03 |
| homelab-llamacpp-drtulu2-4b-bf16-conc4 | 9.1 | 88.9 | 23.3 | 1135 | 43.0 | 22.7 |  |  | 23.6 | 2.7 | 3.82 |
| homelab-llamacpp-drtulu2-4b-iq2m-conc1 | 9.1 | 88.2 | 92.3 | 318 | 10.8 | 11.4 |  |  | 34.8 | 1.0 | 2.56 |
| homelab-llamacpp-drtulu2-4b-iq2m-conc4 | 9.1 | 231.1 | 64.3 | 969 | 15.5 | 15.1 |  |  | 39.2 | 1.7 | 6.02 |
| homelab-llamacpp-drtulu2-4b-iq4xs-conc1 | 9.1 | 71.6 | 73.5 | 259 | 13.6 | 12.6 |  |  | 30.3 | 1.1 | 2.42 |
| homelab-llamacpp-drtulu2-4b-iq4xs-conc4 | 9.1 | 217.2 | 58.9 | 788 | 17.0 | 16.3 |  |  | 35.1 | 1.6 | 6.24 |
| homelab-llamacpp-drtulu2-4b-q3km-conc1 | 9.1 | 73.4 | 76.4 | 308 | 13.1 | 11.9 |  |  | 33.7 | 1.1 | 2.33 |
| homelab-llamacpp-drtulu2-4b-q3km-conc4 | 9.1 | 227.5 | 63.0 | 936 | 15.9 | 15.7 |  |  | 31.3 | 1.3 | 7.88 |
| homelab-llamacpp-drtulu2-4b-q4km-conc1 | 9.1 | 63.7 | 65.3 | 285 | 15.3 | 12.8 |  |  | 33.7 | 1.3 | 1.95 |
| homelab-llamacpp-drtulu2-4b-q4km-conc4 | 9.1 | 196.4 | 53.3 | 846 | 18.8 | 16.6 |  |  | 27.2 | 1.4 | 7.47 |
| homelab-llamacpp-drtulu2-4b-q5km-conc1 | 9.1 | 56.7 | 58.1 | 286 | 17.2 | 13.4 |  |  | 32.5 | 1.4 | 1.80 |
| homelab-llamacpp-drtulu2-4b-q5km-conc4 | 9.1 | 178.8 | 49.1 | 1099 | 20.4 | 17.2 |  |  | 27.1 | 1.5 | 6.65 |
| homelab-llamacpp-drtulu2-4b-q6k-conc1 | 9.1 | 51.8 | 53.2 | 315 | 18.8 | 13.9 |  |  | 31.6 | 1.5 | 1.70 |
| homelab-llamacpp-drtulu2-4b-q6k-conc4 | 9.1 | 164.1 | 44.1 | 943 | 22.7 | 17.6 |  |  | 29.1 | 1.8 | 5.79 |
| homelab-llamacpp-drtulu2-4b-q8-conc1 | 9.1 | 46.2 | 47.2 | 289 | 21.2 | 14.5 |  |  | 27.3 | 1.5 | 1.74 |
| homelab-llamacpp-drtulu2-4b-q8-conc4 | 9.1 | 150.3 | 40.8 | 1056 | 24.5 | 18.2 |  |  | 25.2 | 1.7 | 6.09 |
| homelab-llamacpp-gemma4-q4-native-conc1 | 43.3 | 64.6 | 68.7 | 464 | 14.6 | 25.1 |  |  | 52.3 | 2.0 | 1.24 |
| homelab-llamacpp-gemma4-q4-native-conc8 | 43.3 | 130.5 | 19.4 | 4141 | 51.5 | 36.0 |  |  | 52.4 | 7.9 | 2.50 |
| homelab-llamacpp-glm53-flash-q2-conc1 |  | 16.1 | 17.2 | 2681 | 58.1 | 109.8 |  |  | 32.2 | 5.1 | 0.50 |
| homelab-llamacpp-gptoss-q4xl-native-conc1 |  | 73.6 | 83.1 | 244 | 12.0 | 19.1 |  |  | 61.7 | 1.8 | 1.25 |
| homelab-llamacpp-gptoss-q4xl-native-conc8 |  | 136.5 | 19.0 | 1582 | 52.5 | 22.5 |  |  | 64.0 | 8.8 | 2.17 |
| homelab-llamacpp-inkling2-mini-bf16-conc1 | 20.2 | 19.8 | 20.6 | 1310 | 48.5 | 60.3 |  |  | 24.3 | 3.1 | 0.83 |
| homelab-llamacpp-inkling2-mini-bf16-conc32 | 20.2 | 44.1 | 1.4 | 23450 | 697.4 | 87.3 |  |  | 38.1 | 70.5 | 1.16 |
| homelab-llamacpp-inkling2-mini-bf16-conc8 | 20.2 | 37.1 | 5.0 | 8842 | 200.6 | 71.2 |  |  | 28.2 | 15.5 | 1.32 |
| homelab-llamacpp-mallard10-27b-bf16-conc1 | 0.0 | 4.3 | 4.4 | 1620 | 229.3 | 62.4 |  |  | 25.0 | 14.7 | 0.17 |
| homelab-llamacpp-mallard10-27b-bf16-conc4 | 0.0 | 13.7 | 3.5 | 5594 | 282.4 | 70.8 |  |  | 25.2 | 18.8 | 0.54 |
| homelab-llamacpp-mallard10-27b-q8-conc1 | 0.0 | 7.2 | 7.3 | 1579 | 136.4 | 38.4 |  |  | 27.7 | 9.8 | 0.26 |
| homelab-llamacpp-mallard10-27b-q8-conc4 | 0.0 | 22.3 | 5.9 | 5588 | 168.9 | 46.8 |  |  | 34.5 | 15.8 | 0.65 |
| homelab-llamacpp-mallard10-27b-ud-q2kxl-conc1 | 0.0 | 16.1 | 16.8 | 1633 | 59.7 | 20.6 |  |  | 39.4 | 6.2 | 0.41 |
| homelab-llamacpp-mallard10-27b-ud-q2kxl-conc4 | 0.0 | 44.6 | 12.6 | 5553 | 79.1 | 28.4 |  |  | 46.2 | 10.5 | 0.97 |
| homelab-llamacpp-mallard10-27b-ud-q3kxl-conc1 | 0.0 | 12.9 | 13.3 | 1575 | 75.3 | 23.6 |  |  | 36.0 | 7.1 | 0.36 |
| homelab-llamacpp-mallard10-27b-ud-q3kxl-conc4 | 0.0 | 38.6 | 10.7 | 5346 | 93.7 | 32.0 |  |  | 42.5 | 11.2 | 0.92 |
| homelab-llamacpp-mallard10-27b-ud-q4kxl-conc1 | 0.0 | 10.4 | 10.7 | 1598 | 93.6 | 27.8 |  |  | 33.0 | 8.0 | 0.32 |
| homelab-llamacpp-mallard10-27b-ud-q4kxl-conc4-60k | 0.0 | 2.1 | 0.7 | 150179 | 1342.2 | 40.0 |  |  | 48.6 | 46.3 | 0.04 |
| homelab-llamacpp-mallard10-27b-ud-q4kxl-conc4 | 0.0 | 32.0 | 8.7 | 5424 | 114.8 | 36.2 |  |  | 44.9 | 14.3 | 0.72 |
| homelab-llamacpp-mallard10-27b-ud-q4kxl-ctx128k | 0.0 | 1.5 | 11.1 | 221386 | 89.8 | 38.1 |  |  | 51.0 | 26.0 | 0.03 |
| homelab-llamacpp-mallard10-27b-ud-q4kxl-mtp-conc1 | 0.0 | 17.9 | 19.5 | 1681 | 51.4 | 33.6 |  |  | 38.6 | 5.5 | 0.47 |
| homelab-llamacpp-mallard10-27b-ud-q4kxl-mtp-conc4 | 0.0 | 40.3 | 11.2 | 3736 | 88.9 | 47.6 |  |  | 33.3 | 8.4 | 1.22 |
| homelab-llamacpp-mallard10-27b-ud-q6kxl-conc1 | 0.0 | 7.8 | 7.9 | 1736 | 126.0 | 35.0 |  |  | 31.8 | 10.4 | 0.25 |
| homelab-llamacpp-mallard10-27b-ud-q6kxl-conc4 | 0.0 | 23.7 | 6.3 | 5965 | 158.0 | 43.4 |  |  | 38.4 | 16.6 | 0.62 |
| homelab-llamacpp-mallard10-9b-bf16-conc1 | 0.0 | 13.5 | 13.7 | 526 | 73.3 | 26.9 |  |  | 24.5 | 4.6 | 0.56 |
| homelab-llamacpp-mallard10-9b-bf16-conc4 | 0.0 | 43.4 | 11.3 | 1920 | 88.8 | 30.3 |  |  | 25.1 | 5.9 | 1.74 |
| homelab-llamacpp-mallard10-9b-q8-conc1 | 0.0 | 23.4 | 23.9 | 561 | 41.8 | 18.9 |  |  | 29.4 | 3.2 | 0.80 |
| homelab-llamacpp-mallard10-9b-q8-conc4 | 0.0 | 73.5 | 19.6 | 1878 | 51.0 | 22.4 |  |  | 33.2 | 4.6 | 2.23 |
| homelab-llamacpp-mallard10-9b-ud-q2kxl-conc1 | 0.0 | 47.9 | 49.8 | 517 | 20.1 | 13.1 |  |  | 40.3 | 2.1 | 1.23 |
| homelab-llamacpp-mallard10-9b-ud-q2kxl-conc4 | 0.0 | 135.6 | 38.6 | 1861 | 25.9 | 16.6 |  |  | 47.1 | 3.5 | 2.91 |
| homelab-llamacpp-mallard10-9b-ud-q3kxl-conc1 | 0.0 | 39.5 | 40.7 | 509 | 24.6 | 14.1 |  |  | 36.4 | 2.3 | 1.10 |
| homelab-llamacpp-mallard10-9b-ud-q3kxl-conc4 | 0.0 | 117.3 | 34.4 | 2657 | 29.1 | 17.5 |  |  | 43.2 | 3.7 | 2.76 |
| homelab-llamacpp-mallard10-9b-ud-q4kxl-conc1 | 0.0 | 32.3 | 33.2 | 533 | 30.1 | 15.4 |  |  | 34.7 | 2.7 | 0.95 |
| homelab-llamacpp-mallard10-9b-ud-q4kxl-conc4 | 0.0 | 98.9 | 27.1 | 1844 | 37.0 | 18.9 |  |  | 44.1 | 4.5 | 2.26 |
| homelab-llamacpp-mallard10-9b-ud-q4kxl-mtp-conc1 | 0.0 | 43.0 | 45.5 | 584 | 22.0 | 19.7 |  |  | 35.9 | 2.1 | 1.22 |
| homelab-llamacpp-mallard10-9b-ud-q4kxl-mtp-conc4 | 0.0 | 89.4 | 26.9 | 2245 | 37.2 | 27.3 |  |  | 27.9 | 3.0 | 3.26 |
| homelab-llamacpp-mallard10-9b-ud-q6kxl-conc1 | 0.0 | 25.1 | 25.7 | 582 | 39.0 | 17.8 |  |  | 32.8 | 3.3 | 0.78 |
| homelab-llamacpp-mallard10-9b-ud-q6kxl-conc4 | 0.0 | 77.9 | 21.0 | 2003 | 47.7 | 21.3 |  |  | 38.4 | 5.0 | 2.04 |
| homelab-llamacpp-mellum21-instruct-bf16-conc1 | 0.0 | 45.8 | 47.1 | 402 | 21.2 | 32.7 |  |  | 24.4 | 1.3 | 1.92 |
| homelab-llamacpp-mellum21-instruct-bf16-conc4 | 0.0 | 81.7 | 21.2 | 1022 | 47.1 | 35.2 |  |  | 23.5 | 2.9 | 3.50 |
| homelab-llamacpp-mellum21-instruct-mxfp4-conc1 | 0.0 | 100.2 | 108.3 | 220 | 9.2 | 15.1 |  |  | 29.8 | 0.8 | 3.20 |
| homelab-llamacpp-mellum21-instruct-mxfp4-conc4 | 0.0 | 186.7 | 50.8 | 636 | 19.7 | 17.5 |  |  | 32.9 | 1.8 | 5.69 |
| homelab-llamacpp-mellum21-instruct-q4km-conc1 | 0.0 | 99.8 | 108.0 | 245 | 9.3 | 16.1 |  |  | 29.7 | 0.7 | 3.66 |
| homelab-llamacpp-mellum21-instruct-q4km-conc4 | 0.0 | 168.7 | 47.0 | 998 | 21.3 | 18.5 |  |  | 29.9 | 1.8 | 5.69 |
| homelab-llamacpp-mellum21-instruct-q8-conc1 | 0.0 | 76.2 | 78.4 | 288 | 12.8 | 21.8 |  |  | 26.1 | 0.9 | 2.99 |
| homelab-llamacpp-mellum21-instruct-q8-conc4 | 0.0 | 118.0 | 31.3 | 1005 | 32.0 | 24.2 |  |  | 26.9 | 2.3 | 4.53 |
| homelab-llamacpp-mellum21-instruct-q8-mtp-conc1 | 0.0 | 63.5 | 62.8 | 310 | 15.9 | 24.2 |  |  | 27.3 | 1.1 | 2.44 |
| homelab-llamacpp-mellum21-instruct-q8-mtp-conc4 | 0.0 | 139.3 | 39.2 | 444 | 25.5 | 26.8 |  |  | 25.7 | 1.9 | 5.53 |
| homelab-llamacpp-mellum21-thinking-q4km-conc1 | 0.0 | 98.4 | 105.5 | 251 | 9.5 | 16.2 |  |  | 29.4 | 0.7 | 3.66 |
| homelab-llamacpp-mellum21-thinking-q4km-conc4 | 0.0 | 174.1 | 46.2 | 713 | 21.7 | 18.6 |  |  | 30.3 | 1.8 | 5.69 |
| homelab-llamacpp-mellum21-thinking-q8-conc1 | 0.0 | 77.0 | 79.8 | 286 | 12.5 | 21.8 |  |  | 26.3 | 0.9 | 2.98 |
| homelab-llamacpp-mellum21-thinking-q8-conc4 | 0.0 | 118.2 | 30.9 | 781 | 32.4 | 24.1 |  |  | 26.8 | 2.3 | 4.49 |
| homelab-llamacpp-muse-glimmer-30b-bf16-conc1 | 59.6 | 4.3 | 4.3 | 1226 | 230.8 | 62.3 |  |  | 23.4 | 13.9 | 0.18 |
| homelab-llamacpp-muse-glimmer-30b-bf16-conc32 | 59.6 | 90.1 | 2.9 | 8016 | 339.1 | 77.2 |  |  | 32.9 | 29.8 | 2.75 |
| homelab-llamacpp-muse-glimmer-30b-bf16-conc8 | 59.6 | 31.3 | 4.1 | 4928 | 246.5 | 68.4 |  |  | 26.0 | 17.0 | 1.20 |
| homelab-llamacpp-muse-glimmer-30b-bf16-dflash-conc1 | 59.6 | 14.9 | 15.4 | 1215 | 64.9 | 71.4 |  |  | 27.9 | 4.8 | 0.53 |
| homelab-llamacpp-muse-glimmer-30b-bf16-dflash-conc32 | 59.6 | 94.0 | 3.3 | 4534 | 303.1 | 90.0 |  |  | 53.4 | 46.1 | 1.78 |
| homelab-llamacpp-muse-glimmer-30b-bf16-dflash-conc8 | 59.6 | 69.6 | 9.9 | 2021 | 101.4 | 80.2 |  |  | 35.5 | 10.4 | 1.97 |
| homelab-llamacpp-opencodereasoning-nemotron-32b-q8-native-conc1 |  | 6.6 | 6.7 | 1365 | 150.0 | 44.6 |  |  | 27.9 | 10.8 | 0.24 |
| homelab-llamacpp-opencodereasoning-nemotron-32b-q8-native-conc8 |  | 39.2 | 5.3 | 5666 | 190.2 | 65.7 |  |  | 53.0 | 27.6 | 0.74 |
| homelab-llamacpp-openreasoning-nemotron-32b-q8-native-conc1 |  | 6.5 | 6.6 | 1343 | 152.6 | 46.1 |  |  | 28.5 | 11.2 | 0.23 |
| homelab-llamacpp-openreasoning-nemotron-32b-q8-native-conc8 |  | 38.1 | 5.2 | 5762 | 191.7 | 67.2 |  |  | 51.5 | 26.9 | 0.74 |
| homelab-llamacpp-qwen3-30b-q4km-native-conc1 |  | 82.8 | 86.7 | 347 | 11.5 | 26.0 |  |  | 60.1 | 1.8 | 1.42 |
| homelab-llamacpp-qwen3-30b-q4km-native-conc8 |  | 128.9 | 17.0 | 1970 | 58.8 | 36.9 |  |  | 56.5 | 8.9 | 2.30 |
| homelab-llamacpp-qwen3-8b-q8-native-conc1 | 25.1 | 27.9 | 28.4 | 424 | 35.3 | 17.4 |  |  | 50.3 | 4.5 | 0.57 |
| homelab-llamacpp-qwen3-8b-q8-native-conc8 | 25.1 | 144.1 | 19.6 | 1887 | 51.0 | 32.7 |  |  | 77.3 | 10.8 | 1.89 |
| homelab-llamacpp-qwen35-9b-q8-conc1 | 0.0 | 25.8 | 26.2 | 453 | 38.1 | 18.7 |  |  | 28.8 | 2.8 | 0.91 |
| homelab-llamacpp-qwen35-9b-q8-conc4 | 0.0 | 89.2 | 23.5 | 1274 | 42.6 | 22.5 |  |  | 26.7 | 3.0 | 3.39 |
| homelab-llamacpp-qwen35-9b-ud-q4kxl-conc1 | 0.0 | 36.1 | 36.9 | 425 | 27.1 | 15.6 |  |  | 33.4 | 2.3 | 1.10 |
| homelab-llamacpp-qwen35-9b-ud-q4kxl-conc4 | 0.0 | 120.5 | 32.4 | 1265 | 30.9 | 19.4 |  |  | 30.4 | 2.5 | 4.05 |
| homelab-llamacpp-qwen38-27b-nvfp4-conc1 | 0.0 | 11.9 | 12.3 | 816 | 81.4 | 29.1 |  |  | 31.7 | 6.7 | 0.37 |
| homelab-llamacpp-qwen38-27b-nvfp4-conc32 | 0.0 | 131.5 | 4.3 | 5274 | 233.9 | 56.3 |  |  | 26.8 | 16.6 | 4.93 |
| homelab-llamacpp-qwen38-27b-nvfp4-conc4 | 0.0 | 41.3 | 10.8 | 2505 | 92.5 | 38.1 |  |  | 34.6 | 8.5 | 1.21 |
| homelab-llamacpp-qwen38-27b-nvfp4-conc8 | 0.0 | 68.5 | 9.1 | 3487 | 109.7 | 40.5 |  |  | 41.3 | 12.2 | 1.68 |
| homelab-llamacpp-qwen38-27b-nvfp4-dflash-conc1 | 0.0 | 34.2 | 38.8 | 861 | 25.8 | 36.7 |  |  | 39.8 | 2.9 | 0.88 |
| homelab-llamacpp-qwen38-27b-nvfp4-dflash-conc32 | 0.0 | 76.8 | 2.5 | 6802 | 399.4 | 67.6 |  |  | 40.8 | 43.3 | 1.89 |
| homelab-llamacpp-qwen38-27b-nvfp4-dflash-conc8 | 0.0 | 92.7 | 14.1 | 1953 | 70.8 | 47.9 |  |  | 33.7 | 7.4 | 2.77 |
| homelab-llamacpp-qwen38-27b-q4km-conc1 | 0.0 | 10.7 | 10.9 | 1243 | 92.0 | 29.7 |  |  | 30.8 | 7.3 | 0.35 |
| homelab-llamacpp-qwen38-27b-q4km-conc4-60k | 0.0 | 3.1 | 0.9 | 93938 | 1092.0 | 51.7 |  |  | 53.6 | 35.7 | 0.06 |
| homelab-llamacpp-qwen38-27b-q4km-conc4 | 0.0 | 39.1 | 10.5 | 3818 | 95.3 | 38.9 |  |  | 29.8 | 7.7 | 1.32 |
| homelab-llamacpp-qwen38-27b-q4km-ctx128k | 0.0 | 1.4 | 7.9 | 224979 | 126.7 | 46.3 |  |  | 52.7 | 28.4 | 0.03 |
| homelab-llamacpp-qwen38-27b-q8-conc1 | 0.0 | 7.9 | 8.0 | 1202 | 124.6 | 38.1 |  |  | 28.0 | 9.0 | 0.28 |
| homelab-llamacpp-qwen38-27b-q8-conc4 | 0.0 | 29.2 | 7.7 | 3757 | 129.9 | 47.1 |  |  | 27.7 | 9.7 | 1.05 |
| homelab-llamacpp-qwen38-27b-q8-dflash-conc1 | 0.0 | 18.4 | 20.6 | 1238 | 48.5 | 43.5 |  |  | 26.3 | 3.6 | 0.71 |
| homelab-llamacpp-qwen38-27b-q8-dflash-conc4 | 0.0 | 59.2 | 16.3 | 1604 | 61.2 | 52.1 |  |  | 32.6 | 5.6 | 1.83 |
| homelab-llamacpp-qwen38-27b-q8-mtp-conc1 | 0.0 | 18.9 | 19.1 | 1253 | 52.2 | 42.4 |  |  | 26.8 | 3.5 | 0.72 |
| homelab-llamacpp-qwen38-27b-q8-mtp-conc4 | 0.0 | 55.8 | 16.4 | 1635 | 61.2 | 51.3 |  |  | 31.8 | 5.7 | 1.78 |
| homelab-llamacpp-qwen38-flash-next-q3-conc1 | 0.0 | 23.8 | 30.0 | 1360 | 33.3 | 96.8 |  |  | 31.9 | 2.8 | 0.77 |
| homelab-llamacpp-qwen38-flash-next-q3-conc4 | 0.0 | 48.9 | 15.3 | 4482 | 65.2 | 103.5 |  |  | 36.9 | 6.8 | 1.34 |
| homelab-llamacpp-qwen4-35b-a3b-q4km-conc1 | 68.3 | 50.6 | 52.7 | 524 | 19.0 | 40.7 |  |  | 28.9 | 1.5 | 1.70 |
| homelab-llamacpp-qwen4-35b-a3b-q4km-conc4 | 68.3 | 112.9 | 30.7 | 1582 | 32.6 | 44.8 |  |  | 26.4 | 2.3 | 4.45 |
| homelab-llamacpp-qwen4-35b-a3b-q4km-mtp-conc1 | 68.3 | 67.0 | 69.3 | 554 | 14.4 | 43.5 |  |  | 25.9 | 1.0 | 2.56 |
| homelab-llamacpp-qwen4-35b-a3b-q4km-mtp-conc4 | 68.3 | 132.1 | 37.4 | 755 | 26.8 | 48.0 |  |  | 26.6 | 2.0 | 5.12 |
| homelab-llamacpp-qwen4-35b-a3b-q8-conc1 | 68.3 | 47.0 | 49.1 | 604 | 20.4 | 55.8 |  |  | 27.7 | 1.5 | 1.71 |
| homelab-llamacpp-qwen4-35b-a3b-q8-conc4 | 68.3 | 89.4 | 24.2 | 1797 | 41.3 | 59.9 |  |  | 24.8 | 2.8 | 3.66 |
| homelab-llamacpp-qwen4-35b-a3b-q8-mtp-conc1 | 68.3 | 58.8 | 59.2 | 640 | 16.9 | 60.2 |  |  | 25.0 | 1.1 | 2.33 |
| homelab-llamacpp-qwen4-35b-a3b-q8-mtp-conc4 | 68.3 | 106.4 | 29.7 | 887 | 33.7 | 65.7 |  |  | 25.5 | 2.4 | 4.27 |
| homelab-llamacpp-qwen4-35b-a3b-ud-iq1s-conc1 | 68.3 | 66.5 | 70.7 | 589 | 14.2 | 29.3 |  |  | 29.6 | 1.2 | 2.13 |
| homelab-llamacpp-qwen4-35b-a3b-ud-iq1s-conc4 | 68.3 | 150.7 | 43.0 | 1760 | 23.2 | 33.4 |  |  | 30.9 | 2.1 | 4.88 |
| homelab-llamacpp-qwen4-35b-a3b-ud-iq4xs-conc1 | 68.3 | 57.5 | 60.3 | 519 | 16.6 | 39.0 |  |  | 28.2 | 1.2 | 2.07 |
| homelab-llamacpp-qwen4-35b-a3b-ud-iq4xs-conc4 | 68.3 | 123.6 | 33.9 | 1581 | 29.5 | 43.1 |  |  | 27.8 | 2.3 | 4.51 |
| homelab-llamacpp-qwen4-35b-a3b-ud-q2kxl-conc1 | 68.3 | 60.1 | 63.3 | 523 | 15.8 | 34.9 |  |  | 30.9 | 1.2 | 2.05 |
| homelab-llamacpp-qwen4-35b-a3b-ud-q2kxl-conc4 | 68.3 | 134.9 | 37.4 | 1602 | 26.7 | 39.0 |  |  | 30.8 | 2.3 | 4.49 |
| homelab-llamacpp-qwen4-35b-a3b-ud-q3kxl-conc1 | 68.3 | 55.2 | 57.9 | 521 | 17.3 | 38.0 |  |  | 29.2 | 1.3 | 1.92 |
| homelab-llamacpp-qwen4-35b-a3b-ud-q3kxl-conc4 | 68.3 | 121.6 | 34.2 | 2012 | 29.2 | 42.1 |  |  | 29.0 | 2.4 | 4.29 |
| homelab-llamacpp-qwen4-35b-a3b-ud-q4kxl-conc1 | 68.3 | 51.9 | 54.8 | 533 | 18.2 | 43.0 |  |  | 28.4 | 1.3 | 1.90 |
| homelab-llamacpp-qwen4-35b-a3b-ud-q4kxl-conc4 | 68.3 | 113.8 | 31.1 | 1624 | 32.2 | 47.0 |  |  | 27.4 | 2.4 | 4.25 |
| homelab-llamacpp-qwen4-35b-a3b-ud-q6kxl-conc1 | 68.3 | 49.0 | 51.3 | 576 | 19.5 | 58.9 |  |  | 27.9 | 1.4 | 1.78 |
| homelab-llamacpp-qwen4-35b-a3b-ud-q6kxl-conc4 | 68.3 | 102.4 | 27.8 | 1719 | 35.9 | 63.0 |  |  | 28.0 | 2.8 | 3.72 |
| homelab-llamacpp-qwen4-35b-a3b-ud-q8kxl-conc1 | 68.3 | 37.6 | 39.0 | 600 | 25.7 | 67.6 |  |  | 28.0 | 1.9 | 1.38 |
| homelab-llamacpp-qwen4-35b-a3b-ud-q8kxl-conc4 | 68.3 | 79.4 | 21.2 | 1804 | 47.1 | 71.7 |  |  | 24.2 | 3.0 | 3.37 |
| homelab-llamacpp-step35-flash-q3-conc1 | 0.0 | 24.6 | 26.3 | 1698 | 38.0 | 96.8 |  |  | 38.2 | 3.9 | 0.66 |
| homelab-llamacpp-step35-flash-q3-conc4 | 0.0 | 41.9 | 11.7 | 5136 | 85.5 | 101.6 |  |  | 40.5 | 9.9 | 1.03 |
| homelab-llamacpp-xbai-o4-q8-native-conc1 | 0.0 | 6.4 | 6.5 | 1361 | 154.0 | 46.4 |  |  | 28.6 | 11.4 | 0.23 |
| homelab-llamacpp-xbai-o4-q8-native-conc8 | 0.0 | 39.0 | 5.2 | 5710 | 192.7 | 67.5 |  |  | 54.0 | 28.3 | 0.72 |
| homelab-rerank-bge-v2-m3.rr-d100-c1 | 2.3 | 0.0 |  | 420 |  | 13.4 | 1.1 |  | 53.7 | 0.3 |  |
| homelab-rerank-bge-v2-m3.rr-d100-c4 | 2.3 | 0.0 |  | 1537 |  | 13.7 | 1.1 |  | 61.7 | 0.6 |  |
| homelab-rerank-bge-v2-m3.rr-d16-c1 | 2.3 | 0.0 |  | 81 |  | 12.4 | 1.1 |  | 48.4 | 0.0 |  |
| homelab-rerank-qwen3-0.6b.rr-d100-c1 | 1.2 | 0.0 |  | 780 |  | 77.8 | 1.1 | 64.7 | 50.3 | 0.6 |  |
| homelab-rerank-qwen3-0.6b.rr-d100-c4 | 1.2 | 0.0 |  | 2664 |  | 77.8 | 1.1 | 64.7 | 54.2 | 1.2 |  |
| homelab-rerank-qwen3-0.6b.rr-d16-c1 | 1.2 | 0.0 |  | 137 |  | 76.7 | 1.1 | 64.7 | 43.9 | 0.2 |  |
| homelab-rerank-qwen3-8b.rr-d100-c1 | 16.4 | 0.0 |  | 7472 |  | 80.1 | 14.1 | 50.5 | 61.5 | 7.2 |  |
| homelab-rerank-qwen3-8b.rr-d100-c4 | 16.4 | 0.0 |  | 27191 |  | 80.0 | 14.1 | 50.5 | 60.5 | 14.2 |  |
| homelab-rerank-qwen3-8b.rr-d16-c1 | 16.4 | 0.0 |  | 1200 |  | 75.8 | 14.1 | 50.5 | 63.2 | 2.4 |  |
| homelab-sglang-gemma4-31b-nvfp4.conc32 | 23.3 | 150.4 | 5.6 | 17453 | 180.0 | 87.0 | 20.7 |  | 30.2 | 16.3 | 5.03 |
| homelab-sglang-gemma4-31b-nvfp4.conc8 | 23.3 | 65.3 | 9.0 | 5312 | 110.7 | 87.0 | 20.7 |  | 29.9 | 9.3 | 2.20 |
| homelab-sglang-gemma4-31b-nvfp4.single | 23.3 | 10.0 | 10.1 | 516 | 98.9 | 84.7 | 20.7 |  | 28.8 | 11.7 | 0.35 |
| homelab-sglang-muse-glimmer-30b-bf16-dflash.conc32 | 64.7 | 123.1 | 4.6 | 9358 | 215.8 | 92.5 | 52.6 |  | 55.2 | 36.4 | 2.25 |
| homelab-sglang-muse-glimmer-30b-bf16-dflash.conc8 | 64.7 | 63.8 | 8.6 | 1455 | 116.4 | 91.8 | 52.6 |  | 35.5 | 11.3 | 1.81 |
| homelab-sglang-muse-glimmer-30b-bf16-dflash.single | 64.7 | 8.4 | 8.8 | 1078 | 113.8 | 90.7 | 52.6 |  | 25.9 | 12.5 | 0.33 |
| homelab-sglang-muse-glimmer-30b-bf16.conc32 | 59.6 | 104.0 | 3.6 | 16866 | 274.2 | 89.5 | 52.5 |  | 34.1 | 26.7 | 3.07 |
| homelab-sglang-muse-glimmer-30b-bf16.conc8 | 59.6 | 31.5 | 4.1 | 5747 | 244.1 | 91.1 | 52.5 |  | 25.3 | 16.4 | 1.25 |
| homelab-sglang-muse-glimmer-30b-bf16.single | 59.6 | 4.2 | 4.2 | 812 | 237.3 | 86.9 | 52.5 |  | 25.6 | 25.0 | 0.16 |
| homelab-sglang-nemotron3-nano-30b-a3b-nvfp4.conc32 | 19.4 | 366.2 | 11.9 | 1598 | 83.9 | 87.9 | 20.8 |  | 30.9 | 6.9 | 11.87 |
| homelab-sglang-nemotron3-nano-30b-a3b-nvfp4.conc8 | 19.4 | 199.4 | 25.9 | 789 | 38.7 | 87.3 | 20.8 |  | 27.4 | 2.7 | 7.58 |
| homelab-sglang-nemotron3-nano-30b-a3b-nvfp4.single | 19.4 | 58.0 | 58.9 | 161 | 17.0 | 87.2 | 20.8 |  | 23.7 | 1.6 | 2.56 |
| homelab-sglang-qwen3-coder-next-nvfp4.conc32 | 47.9 | 225.5 | 7.4 | 3877 | 134.8 | 88.6 | 46.2 |  | 30.6 | 11.1 | 7.38 |
| homelab-sglang-qwen3-coder-next-nvfp4.conc8 | 47.9 | 132.5 | 17.3 | 1307 | 57.7 | 88.1 | 46.2 |  | 28.2 | 4.3 | 4.76 |
| homelab-sglang-qwen3-coder-next-nvfp4.single | 47.9 | 33.4 | 33.9 | 291 | 29.5 | 87.6 | 46.2 |  | 24.1 | 2.9 | 1.41 |
| homelab-sglang-qwen38-27b-nvfp4-dflash2.single | 25.8 | 27.1 | 27.3 | 514 | 36.6 | 90.4 | 21.7 |  | 23.7 | 3.5 | 1.17 |
| homelab-sglang-qwen38-27b-nvfp4.conc32 | 21.9 | 189.8 | 6.6 | 8102 | 152.2 | 89.4 | 21.7 |  | 28.3 | 12.2 | 6.71 |
| homelab-sglang-qwen38-27b-nvfp4.conc8 | 21.9 | 76.7 | 10.3 | 3577 | 97.5 | 89.4 | 21.7 |  | 24.5 | 6.5 | 3.15 |
| homelab-sglang-qwen38-27b-nvfp4.single | 21.9 | 11.9 | 12.0 | 391 | 83.1 | 88.1 | 21.7 |  | 21.9 | 7.5 | 0.55 |
| homelab-sglang-qwen4-35b-a3b-fp8-mtp.conc32 | 68.3 | 207.4 | 6.9 | 912 | 145.0 | 90.4 | 56.8 |  | 26.5 | 10.4 | 7.88 |
| homelab-sglang-qwen4-35b-a3b-fp8-mtp.conc8 | 68.3 | 113.4 | 16.2 | 584 | 61.7 | 90.4 | 56.8 |  | 25.0 | 4.5 | 4.55 |
| homelab-sglang-qwen4-35b-a3b-fp8-mtp.single | 68.3 | 36.6 | 36.3 | 390 | 27.6 | 90.2 | 56.8 |  | 22.1 | 2.4 | 1.71 |
| homelab-sglang-qwen4-35b-a3b-fp8.conc32 | 68.3 | 211.0 | 7.1 | 5251 | 140.6 | 91.6 | 56.8 |  | 25.5 | 9.9 | 8.28 |
| homelab-sglang-qwen4-35b-a3b-fp8.conc8 | 68.3 | 120.0 | 16.2 | 1832 | 61.7 | 90.4 | 56.8 |  | 24.3 | 4.1 | 5.00 |
| homelab-sglang-qwen4-35b-a3b-fp8.single | 68.3 | 30.1 | 30.7 | 319 | 32.5 | 89.3 | 56.8 |  | 22.7 | 3.1 | 1.32 |
| homelab-vllm-drtulu2-4b-bf16.conc4-32k | 9.1 | 28.7 | 9.7 | 7354 | 103.2 | 79.2 | 7.9 | 57.3 | 45.6 | 3.2 | 0.64 |
| homelab-vllm-drtulu2-4b-bf16.conc8 | 9.1 | 176.0 | 22.4 | 433 | 44.6 | 79.0 | 7.9 | 57.3 | 25.2 | 2.9 | 7.06 |
| homelab-vllm-drtulu2-4b-bf16.ctx128k | 9.1 | 4.5 | 16.9 | 42258 | 59.3 | 81.6 | 7.9 | 57.3 | 48.4 | 8.2 | 0.09 |
| homelab-vllm-drtulu2-4b-bf16.ctx256k | 9.1 | 1.7 | 14.6 | 132148 | 68.6 | 79.3 | 7.9 | 57.3 | 52.7 | 15.8 | 0.03 |
| homelab-vllm-drtulu2-4b-bf16.ctx32k-1 | 9.1 | 18.5 | 19.2 | 400 | 52.0 | 79.2 | 7.9 | 57.3 | 25.6 | 5.7 | 0.72 |
| homelab-vllm-drtulu2-4b-bf16.ctx32k-4 | 9.1 | 64.8 | 19.0 | 551 | 52.6 | 79.2 | 7.9 | 57.3 | 30.3 | 7.6 | 2.16 |
| homelab-vllm-drtulu2-4b-bf16.ctx32k | 9.1 | 13.2 | 19.2 | 6098 | 52.0 | 79.0 | 7.9 | 57.3 | 34.3 | 2.6 | 0.39 |
| homelab-vllm-drtulu2-4b-bf16.ctx60k-4 | 9.1 | 49.9 | 17.0 | 735 | 58.8 | 79.3 | 7.9 | 57.3 | 34.7 | 11.3 | 1.45 |
| homelab-vllm-drtulu2-4b-bf16.ctx64k | 9.1 | 8.8 | 18.5 | 15212 | 54.1 | 79.1 | 7.9 | 57.3 | 41.4 | 3.6 | 0.21 |
| homelab-vllm-drtulu2-4b-bf16.ctx8k | 9.1 | 18.3 | 20.1 | 1237 | 49.7 | 79.0 | 7.9 | 57.3 | 27.2 | 1.4 | 0.73 |
| homelab-vllm-drtulu2-4b-bf16.fill4k | 9.1 | 19.7 | 20.1 | 594 | 49.6 | 79.0 | 7.9 | 57.3 | 25.0 | 5.2 | 0.79 |
| homelab-vllm-drtulu2-4b-bf16.single | 9.1 | 20.1 | 20.2 | 147 | 49.5 | 78.8 | 7.9 | 57.3 | 23.8 | 4.8 | 0.85 |
| homelab-vllm-drtulu2-4b-fp8-runtime.conc32 | 9.1 | 689.4 | 22.0 | 339 | 45.4 | 77.6 | 4.9 | 57.3 | 29.0 | 3.4 | 24.38 |
| homelab-vllm-drtulu2-4b-fp8-runtime.conc4-32k | 9.1 | 40.5 | 13.8 | 5838 | 72.2 | 76.6 | 4.9 | 57.3 | 46.8 | 2.3 | 0.88 |
| homelab-vllm-drtulu2-4b-fp8-runtime.conc8 | 9.1 | 278.3 | 35.3 | 290 | 28.3 | 76.3 | 4.9 | 57.3 | 25.1 | 1.8 | 11.31 |
| homelab-vllm-drtulu2-4b-fp8-runtime.ctx128k | 9.1 | 5.8 | 28.1 | 35490 | 35.6 | 76.5 | 4.9 | 57.3 | 50.7 | 6.7 | 0.12 |
| homelab-vllm-drtulu2-4b-fp8-runtime.ctx256k | 9.1 | 2.0 | 22.8 | 118970 | 43.9 | 76.6 | 4.9 | 57.3 | 54.4 | 14.0 | 0.04 |
| homelab-vllm-drtulu2-4b-fp8-runtime.ctx32k-1 | 9.1 | 33.6 | 35.7 | 351 | 28.0 | 76.5 | 4.9 | 57.3 | 24.8 | 3.0 | 1.37 |
| homelab-vllm-drtulu2-4b-fp8-runtime.ctx32k-4 | 9.1 | 95.2 | 28.4 | 493 | 35.2 | 76.5 | 4.9 | 57.3 | 31.9 | 5.4 | 3.04 |
| homelab-vllm-drtulu2-4b-fp8-runtime.ctx32k | 9.1 | 22.2 | 36.2 | 4453 | 27.7 | 76.3 | 4.9 | 57.3 | 36.7 | 1.6 | 0.62 |
| homelab-vllm-drtulu2-4b-fp8-runtime.ctx60k-4 | 9.1 | 68.4 | 24.3 | 665 | 41.1 | 76.6 | 4.9 | 57.3 | 36.3 | 8.6 | 1.91 |
| homelab-vllm-drtulu2-4b-fp8-runtime.ctx64k | 9.1 | 13.0 | 32.6 | 11918 | 30.7 | 76.4 | 4.9 | 57.3 | 44.1 | 2.5 | 0.30 |
| homelab-vllm-drtulu2-4b-fp8-runtime.ctx8k | 9.1 | 34.5 | 38.8 | 843 | 25.8 | 76.4 | 4.9 | 57.3 | 26.9 | 0.8 | 1.35 |
| homelab-vllm-drtulu2-4b-fp8-runtime.fill4k | 9.1 | 37.6 | 38.6 | 400 | 25.9 | 76.3 | 4.9 | 57.3 | 23.4 | 2.5 | 1.63 |
| homelab-vllm-drtulu2-4b-fp8-runtime.single | 9.1 | 38.9 | 39.2 | 109 | 25.5 | 76.3 | 4.9 | 57.3 | 22.3 | 2.3 | 1.78 |
| homelab-vllm-exaone45-33b-awq-mtp.conc32 | 22.8 | 177.9 | 6.1 | 7355 | 163.7 | 52.1 | 20.4 | 18.0 | 42.9 | 19.6 | 4.18 |
| homelab-vllm-exaone45-33b-awq-mtp.conc8 | 22.8 | 77.4 | 10.7 | 4727 | 93.5 | 51.5 | 20.4 | 18.0 | 30.4 | 8.0 | 2.56 |
| homelab-vllm-exaone45-33b-awq-mtp.desc1 | 22.8 | 11.7 | 12.0 | 614 | 83.2 | 78.6 | 20.4 | 42.0 | 27.1 | 4.7 | 0.43 |
| homelab-vllm-exaone45-33b-awq-mtp.desc8 | 22.8 | 72.0 | 10.8 | 3194 | 92.2 | 79.1 | 20.4 | 42.0 | 34.0 | 5.8 | 2.12 |
| homelab-vllm-exaone45-33b-awq-mtp.fill4k | 22.8 | 10.8 | 11.9 | 4785 | 83.8 | 51.5 | 20.4 | 18.0 | 27.3 | 10.4 | 0.40 |
| homelab-vllm-exaone45-33b-awq-mtp.img1 | 22.8 | 6.0 | 11.9 | 5893 | 83.7 | 77.3 | 20.4 | 42.0 | 40.3 | 6.8 | 0.15 |
| homelab-vllm-exaone45-33b-awq-mtp.img8 | 22.8 | 10.4 | 1.8 | 13158 | 563.5 | 78.8 | 20.4 | 42.0 | 52.2 | 20.5 | 0.20 |
| homelab-vllm-exaone45-33b-awq-mtp.single | 22.8 | 11.9 | 12.2 | 1162 | 82.0 | 51.1 | 20.4 | 18.0 | 25.0 | 8.6 | 0.47 |
| homelab-vllm-exaone45-33b-fp8-mtp.conc32 | 0.0 | 144.2 | 4.7 | 3572 | 213.7 | 69.0 | 38.1 | 18.0 | 32.4 | 18.4 | 4.46 |
| homelab-vllm-exaone45-33b-fp8-mtp.conc8 | 0.0 | 45.4 | 5.8 | 2267 | 171.6 | 68.4 | 38.1 | 18.0 | 24.8 | 11.2 | 1.83 |
| homelab-vllm-exaone45-33b-fp8-mtp.fill4k | 0.0 | 5.9 | 6.0 | 2360 | 165.9 | 68.4 | 38.1 | 18.0 | 23.7 | 16.5 | 0.25 |
| homelab-vllm-exaone45-33b-fp8-mtp.single | 0.0 | 6.1 | 6.1 | 556 | 164.4 | 68.2 | 38.1 | 18.0 | 22.6 | 15.3 | 0.27 |
| homelab-vllm-gemma4-26b-a4b-nvfp4-mtp.conc32 | 19.7 | 778.9 | 27.4 | 604 | 36.5 | 56.0 | 18.9 | 16.9 | 59.8 | 6.2 | 13.25 |
| homelab-vllm-gemma4-26b-a4b-nvfp4-mtp.conc4-32k | 19.7 | 29.9 | 12.2 | 10274 | 82.0 | 66.4 | 18.9 | 16.2 | 55.3 | 3.7 | 0.55 |
| homelab-vllm-gemma4-26b-a4b-nvfp4-mtp.conc8 | 19.7 | 334.3 | 45.1 | 321 | 22.2 | 56.2 | 18.9 | 16.9 | 53.1 | 3.2 | 6.36 |
| homelab-vllm-gemma4-26b-a4b-nvfp4-mtp.ctx128k | 19.7 | 3.7 | 55.3 | 64659 | 18.1 | 66.4 | 18.9 | 16.2 | 58.6 | 12.0 | 0.06 |
| homelab-vllm-gemma4-26b-a4b-nvfp4-mtp.ctx256k | 19.7 | 1.1 | 32.2 | 220126 | 31.0 | 66.4 | 18.9 | 16.2 | 60.3 | 27.4 | 0.02 |
| homelab-vllm-gemma4-26b-a4b-nvfp4-mtp.ctx32k | 19.7 | 22.7 | 66.8 | 7287 | 15.0 | 64.3 | 18.9 | 16.2 | 46.7 | 2.0 | 0.51 |
| homelab-vllm-gemma4-26b-a4b-nvfp4-mtp.ctx64k | 19.7 | 10.6 | 61.7 | 20029 | 16.2 | 64.3 | 18.9 | 16.2 | 56.2 | 4.0 | 0.19 |
| homelab-vllm-gemma4-26b-a4b-nvfp4-mtp.ctx8k | 19.7 | 46.9 | 61.4 | 1340 | 16.3 | 64.4 | 18.9 | 16.2 | 30.1 | 0.6 | 1.71 |
| homelab-vllm-gemma4-26b-a4b-nvfp4-mtp.desc1 | 19.7 | 58.1 | 60.5 | 324 | 16.5 | 59.8 | 18.9 | 12.2 | 25.0 | 0.9 | 2.33 |
| homelab-vllm-gemma4-26b-a4b-nvfp4-mtp.desc8 | 19.7 | 236.8 | 36.8 | 440 | 27.1 | 59.9 | 18.9 | 12.2 | 29.7 | 1.5 | 8.08 |
| homelab-vllm-gemma4-26b-a4b-nvfp4-mtp.fill4k | 19.7 | 70.3 | 78.8 | 608 | 12.7 | 54.8 | 18.9 | 16.9 | 47.2 | 2.7 | 1.54 |
| homelab-vllm-gemma4-26b-a4b-nvfp4-mtp.img1 | 19.7 | 44.4 | 62.3 | 372 | 16.1 | 59.1 | 18.9 | 12.2 | 24.8 | 0.6 | 1.86 |
| homelab-vllm-gemma4-26b-a4b-nvfp4-mtp.img8 | 19.7 | 137.2 | 25.6 | 876 | 39.1 | 60.0 | 18.9 | 12.2 | 33.7 | 1.0 | 4.22 |
| homelab-vllm-gemma4-26b-a4b-nvfp4-mtp.single | 19.7 | 73.4 | 80.2 | 201 | 12.5 | 55.3 | 18.9 | 16.9 | 43.5 | 2.4 | 1.72 |
| homelab-vllm-gemma4-26b-a4b-nvfp4-nospec.conc32 | 18.8 | 384.2 | 12.3 | 911 | 81.0 | 62.1 | 18.1 | 8.4 | 28.4 | 6.0 | 13.65 |
| homelab-vllm-gemma4-26b-a4b-nvfp4-nospec.conc8 | 18.8 | 165.1 | 21.1 | 668 | 47.4 | 73.2 | 18.1 | 8.4 | 24.9 | 3.0 | 6.83 |
| homelab-vllm-gemma4-26b-a4b-nvfp4-nospec.single | 18.8 | 28.1 | 28.3 | 168 | 35.3 | 65.1 | 18.1 | 8.4 | 23.1 | 3.3 | 1.24 |
| homelab-vllm-gemma4-31b-fp8-mtp.conc32 | 34.3 | 273.2 | 10.0 | 2399 | 100.4 | 73.0 | 32.8 | 24.4 | 42.8 | 12.8 | 6.40 |
| homelab-vllm-gemma4-31b-fp8-mtp.conc8 | 34.3 | 126.5 | 17.3 | 1651 | 57.8 | 73.0 | 32.8 | 24.4 | 31.8 | 5.1 | 4.00 |
| homelab-vllm-gemma4-31b-fp8-mtp.desc1 | 34.3 | 15.7 | 16.8 | 464 | 59.6 | 83.9 | 32.8 | 34.8 | 23.1 | 3.0 | 0.68 |
| homelab-vllm-gemma4-31b-fp8-mtp.desc8 | 34.3 | 116.0 | 16.2 | 1015 | 61.6 | 84.7 | 32.8 | 34.8 | 33.0 | 3.5 | 3.55 |
| homelab-vllm-gemma4-31b-fp8-mtp.fill4k | 34.3 | 18.6 | 20.5 | 2731 | 48.9 | 73.0 | 32.8 | 24.4 | 25.1 | 5.5 | 0.75 |
| homelab-vllm-gemma4-31b-fp8-mtp.img1 | 34.3 | 15.0 | 18.1 | 620 | 55.3 | 82.9 | 32.8 | 34.8 | 24.2 | 1.6 | 0.63 |
| homelab-vllm-gemma4-31b-fp8-mtp.img8 | 34.3 | 75.1 | 12.3 | 1273 | 81.4 | 84.3 | 32.8 | 34.8 | 38.9 | 2.1 | 1.96 |
| homelab-vllm-gemma4-31b-fp8-mtp.single | 34.3 | 19.8 | 21.1 | 743 | 47.5 | 72.5 | 32.8 | 24.4 | 21.4 | 4.4 | 0.93 |
| homelab-vllm-gemma4-31b-nvfp4-mtp.conc32 | 24.3 | 412.1 | 14.4 | 1696 | 69.3 | 89.2 | 20.6 | 52.1 | 69.0 | 13.6 | 6.04 |
| homelab-vllm-gemma4-31b-nvfp4-mtp.conc4-32k | 24.3 | 10.0 | 3.7 | 31993 | 271.7 | 85.8 | 20.6 | 44.1 | 59.5 | 12.2 | 0.17 |
| homelab-vllm-gemma4-31b-nvfp4-mtp.conc8 | 24.3 | 186.9 | 25.7 | 867 | 39.0 | 89.1 | 20.6 | 52.1 | 58.5 | 6.3 | 3.25 |
| homelab-vllm-gemma4-31b-nvfp4-mtp.ctx128k | 24.3 | 1.1 | 25.8 | 219330 | 38.7 | 85.9 | 20.6 | 44.1 | 60.5 | 41.4 | 0.02 |
| homelab-vllm-gemma4-31b-nvfp4-mtp.ctx256k | 24.3 | 0.3 | 17.8 | 777503 | 56.3 | 85.8 | 20.6 | 44.1 | 60.4 | 95.1 | 0.01 |
| homelab-vllm-gemma4-31b-nvfp4-mtp.ctx32k | 24.3 | 8.3 | 30.7 | 22714 | 32.5 | 85.7 | 20.6 | 44.1 | 55.6 | 6.8 | 0.15 |
| homelab-vllm-gemma4-31b-nvfp4-mtp.ctx64k | 24.3 | 3.3 | 24.5 | 67171 | 40.8 | 83.8 | 20.6 | 44.1 | 59.4 | 13.6 | 0.06 |
| homelab-vllm-gemma4-31b-nvfp4-mtp.ctx8k | 24.3 | 22.4 | 32.6 | 3672 | 30.7 | 83.7 | 20.6 | 44.1 | 37.1 | 1.7 | 0.60 |
| homelab-vllm-gemma4-31b-nvfp4-mtp.desc1 | 24.3 | 27.2 | 28.7 | 376 | 34.9 | 83.1 | 20.6 | 44.1 | 24.8 | 1.8 | 1.12 |
| homelab-vllm-gemma4-31b-nvfp4-mtp.desc8 | 24.3 | 153.4 | 21.5 | 619 | 46.6 | 83.4 | 20.6 | 44.1 | 33.3 | 2.6 | 4.68 |
| homelab-vllm-gemma4-31b-nvfp4-mtp.fill4k | 24.3 | 30.1 | 35.0 | 1776 | 28.6 | 89.2 | 20.6 | 52.1 | 48.3 | 6.4 | 0.64 |
| homelab-vllm-gemma4-31b-nvfp4-mtp.img1 | 24.3 | 22.7 | 28.1 | 457 | 35.6 | 82.2 | 20.6 | 44.1 | 25.9 | 1.1 | 0.90 |
| homelab-vllm-gemma4-31b-nvfp4-mtp.img8 | 24.3 | 94.2 | 14.8 | 853 | 67.7 | 83.2 | 20.6 | 44.1 | 37.9 | 1.6 | 2.52 |
| homelab-vllm-gemma4-31b-nvfp4-mtp.single | 24.3 | 35.1 | 37.0 | 440 | 27.1 | 88.8 | 20.6 | 52.1 | 44.5 | 5.1 | 0.80 |
| homelab-vllm-gemma4-31b-nvfp4-nospec.conc32 | 23.3 | 165.8 | 5.3 | 2643 | 187.5 | 72.1 | 19.8 | 33.8 | 31.9 | 15.7 | 5.22 |
| homelab-vllm-gemma4-31b-nvfp4-nospec.conc8 | 23.3 | 69.3 | 8.9 | 1803 | 112.2 | 72.0 | 19.8 | 33.8 | 25.5 | 7.5 | 2.73 |
| homelab-vllm-gemma4-31b-nvfp4-nospec.single | 23.3 | 10.1 | 10.2 | 364 | 98.4 | 71.6 | 19.8 | 33.8 | 23.8 | 9.6 | 0.43 |
| homelab-vllm-gemma4-31b-qat-w4a16-mtp.conc32 | 1.0 | 187.7 | 7.3 | 2894 | 136.5 | 63.0 | 20.7 | 24.4 | 45.4 | 19.7 | 4.16 |
| homelab-vllm-gemma4-31b-qat-w4a16-mtp.conc8 | 1.0 | 112.5 | 18.4 | 1582 | 54.2 | 63.0 | 20.7 | 24.4 | 35.4 | 6.4 | 3.22 |
| homelab-vllm-gemma4-31b-qat-w4a16-mtp.fill4k | 1.0 | 20.2 | 26.3 | 5193 | 38.0 | 63.0 | 20.7 | 24.4 | 29.1 | 5.9 | 0.70 |
| homelab-vllm-gemma4-31b-qat-w4a16-mtp.single | 1.0 | 25.1 | 26.9 | 1312 | 37.1 | 62.5 | 20.7 | 24.4 | 25.0 | 4.0 | 1.01 |
| homelab-vllm-gemma4-e2b-bf16-mtp.conc32 |  | 1705.6 | 66.2 | 247 | 15.1 | 33.7 | 10.0 | 8.0 | 36.3 | 1.7 | 47.93 |
| homelab-vllm-gemma4-e2b-bf16-mtp.conc8 |  | 667.5 | 105.7 | 147 | 9.5 | 33.1 | 10.0 | 8.0 | 27.9 | 0.8 | 25.35 |
| homelab-vllm-gemma4-e2b-bf16-mtp.fill4k |  | 120.3 | 145.7 | 339 | 6.9 | 32.3 | 10.0 | 8.0 | 22.8 | 0.8 | 5.40 |
| homelab-vllm-gemma4-e2b-bf16-mtp.single |  | 155.2 | 163.4 | 95 | 6.1 | 32.1 | 10.0 | 8.0 | 20.9 | 0.5 | 7.74 |
| homelab-vllm-gemma4-e2b-bf16.conc32 |  | 961.2 | 32.6 | 1351 | 30.7 | 33.1 | 9.9 | 8.0 | 30.2 | 2.5 | 32.46 |
| homelab-vllm-gemma4-e2b-bf16.conc8 |  | 334.1 | 43.8 | 597 | 22.8 | 31.5 | 9.9 | 8.0 | 23.6 | 1.4 | 14.29 |
| homelab-vllm-gemma4-e2b-bf16.desc1 |  | 40.5 | 41.1 | 133 | 24.3 | 31.8 | 9.9 | 8.0 | 25.6 | 1.3 | 1.59 |
| homelab-vllm-gemma4-e2b-bf16.desc8 |  | 319.1 | 44.8 | 813 | 22.3 | 32.5 | 9.9 | 8.0 | 26.1 | 1.0 | 12.35 |
| homelab-vllm-gemma4-e2b-bf16.fill4k |  | 38.2 | 39.4 | 329 | 25.4 | 31.1 | 9.9 | 8.0 | 23.8 | 2.5 | 1.62 |
| homelab-vllm-gemma4-e2b-bf16.img1 |  | 37.0 | 41.1 | 177 | 24.3 | 31.0 | 9.9 | 8.0 | 24.5 | 0.7 | 1.55 |
| homelab-vllm-gemma4-e2b-bf16.img8 |  | 235.0 | 42.2 | 655 | 23.7 | 32.0 | 9.9 | 8.0 | 28.6 | 0.5 | 8.41 |
| homelab-vllm-gemma4-e2b-bf16.single |  | 39.5 | 40.0 | 84 | 25.0 | 30.7 | 9.9 | 8.0 | 23.0 | 2.4 | 1.73 |
| homelab-vllm-gemma4-e2b-fp8-runtime.conc32 |  | 1344.7 | 45.7 | 995 | 21.9 | 31.2 | 7.7 | 8.0 | 28.4 | 1.7 | 49.47 |
| homelab-vllm-gemma4-e2b-fp8-runtime.conc8 |  | 517.3 | 68.2 | 421 | 14.7 | 29.7 | 7.7 | 8.0 | 23.3 | 0.9 | 23.30 |
| homelab-vllm-gemma4-e2b-fp8-runtime.fill4k |  | 64.8 | 67.2 | 247 | 14.9 | 29.1 | 7.7 | 8.0 | 21.8 | 1.4 | 3.02 |
| homelab-vllm-gemma4-e2b-fp8-runtime.single |  | 67.4 | 67.8 | 67 | 14.7 | 28.7 | 7.7 | 8.0 | 20.9 | 1.3 | 3.25 |
| homelab-vllm-gemma4-e4b-bf16-mtp.conc32 | 16.0 | 900.6 | 38.9 | 399 | 25.7 | 38.8 | 15.3 | 8.0 | 63.6 | 5.7 | 14.36 |
| homelab-vllm-gemma4-e4b-bf16-mtp.conc8 | 16.0 | 415.6 | 65.6 | 250 | 15.2 | 38.4 | 15.3 | 8.0 | 54.2 | 2.6 | 7.95 |
| homelab-vllm-gemma4-e4b-bf16-mtp.fill4k | 16.0 | 64.4 | 74.8 | 600 | 13.4 | 38.0 | 15.3 | 8.0 | 42.6 | 2.7 | 1.54 |
| homelab-vllm-gemma4-e4b-bf16-mtp.single | 16.0 | 74.6 | 88.2 | 177 | 11.3 | 38.0 | 15.3 | 8.0 | 39.0 | 2.1 | 1.95 |
| homelab-vllm-gemma4-e4b-bf16.conc32 | 16.0 | 554.0 | 18.7 | 2284 | 53.4 | 38.4 | 15.2 | 8.0 | 55.8 | 8.2 | 10.04 |
| homelab-vllm-gemma4-e4b-bf16.conc8 | 16.0 | 178.7 | 23.2 | 943 | 43.2 | 37.9 | 15.2 | 8.0 | 44.1 | 5.0 | 4.09 |
| homelab-vllm-gemma4-e4b-bf16.desc1 | 16.0 | 19.7 | 20.1 | 163 | 49.8 | 37.7 | 15.2 | 8.0 | 25.2 | 2.6 | 0.79 |
| homelab-vllm-gemma4-e4b-bf16.desc8 | 16.0 | 175.9 | 23.6 | 844 | 42.4 | 38.5 | 15.2 | 8.0 | 26.4 | 1.8 | 6.85 |
| homelab-vllm-gemma4-e4b-bf16.fill4k | 16.0 | 19.2 | 19.7 | 579 | 50.7 | 37.4 | 15.2 | 8.0 | 43.8 | 9.3 | 0.44 |
| homelab-vllm-gemma4-e4b-bf16.img1 | 16.0 | 18.9 | 20.2 | 205 | 49.6 | 36.5 | 15.2 | 8.0 | 25.0 | 1.4 | 0.76 |
| homelab-vllm-gemma4-e4b-bf16.img8 | 16.0 | 146.6 | 23.2 | 844 | 43.1 | 38.0 | 15.2 | 8.0 | 29.3 | 0.8 | 5.17 |
| homelab-vllm-gemma4-e4b-bf16.single | 16.0 | 19.7 | 19.8 | 146 | 50.5 | 37.0 | 15.2 | 8.0 | 42.5 | 8.8 | 0.47 |
| homelab-vllm-gemma4-e4b-fp8-runtime.conc32 | 16.0 | 788.8 | 27.5 | 2113 | 36.3 | 34.4 | 11.1 | 8.0 | 52.2 | 5.4 | 15.27 |
| homelab-vllm-gemma4-e4b-fp8-runtime.conc8 | 16.0 | 286.4 | 37.2 | 780 | 26.9 | 34.0 | 11.1 | 8.0 | 43.7 | 3.0 | 6.77 |
| homelab-vllm-gemma4-e4b-fp8-runtime.fill4k | 16.0 | 35.9 | 36.9 | 412 | 27.1 | 33.5 | 11.1 | 8.0 | 40.6 | 4.6 | 0.90 |
| homelab-vllm-gemma4-e4b-fp8-runtime.single | 16.0 | 37.1 | 37.5 | 101 | 26.7 | 33.2 | 11.1 | 8.0 | 39.1 | 4.3 | 0.96 |
| homelab-vllm-gemma4-fp8.conc32 | 28.7 | 329.3 | 10.6 | 1577 | 94.5 | 71.0 | 25.8 | 8.0 | 44.7 | 11.1 | 7.41 |
| homelab-vllm-gemma4-fp8.conc8 | 28.7 | 152.8 | 19.8 | 878 | 50.4 | 71.0 | 25.8 | 8.0 | 40.9 | 5.4 | 3.79 |
| homelab-vllm-gemma4-fp8.fill4k | 28.7 | 35.3 | 36.9 | 608 | 27.1 | 70.9 | 25.8 | 8.0 | 39.2 | 4.5 | 0.92 |
| homelab-vllm-gemma4-fp8.single | 28.7 | 36.5 | 37.2 | 199 | 26.9 | 71.0 | 25.8 | 8.0 | 37.3 | 4.1 | 0.99 |
| homelab-vllm-gptoss-120b-mxfp4.conc256 | 65.3 | 325.0 | 3.4 | 178461 | 292.8 | 87.5 | 66.1 | 5.0 | 60.3 | 96.7 | 5.42 |
| homelab-vllm-gptoss-120b-mxfp4.conc32 | 65.3 | 186.2 | 6.0 | 1820 | 167.7 | 87.1 | 66.1 | 5.0 | 52.4 | 22.9 | 3.58 |
| homelab-vllm-gptoss-120b-mxfp4.conc4-32k | 65.3 | 17.2 | 5.8 | 14077 | 173.0 | 88.8 | 66.1 | 5.0 | 48.3 | 5.6 | 0.37 |
| homelab-vllm-gptoss-120b-mxfp4.conc8 | 65.3 | 104.7 | 13.5 | 1249 | 73.9 | 87.0 | 66.1 | 5.0 | 49.6 | 9.6 | 2.13 |
| homelab-vllm-gptoss-120b-mxfp4.ctx128k | 65.3 | 2.9 | 19.7 | 76384 | 50.7 | 86.7 | 66.1 | 5.0 | 51.6 | 13.7 | 0.06 |
| homelab-vllm-gptoss-120b-mxfp4.ctx32k | 65.3 | 12.9 | 28.5 | 10844 | 35.1 | 88.7 | 66.1 | 5.0 | 42.2 | 3.3 | 0.31 |
| homelab-vllm-gptoss-120b-mxfp4.ctx64k | 65.3 | 6.9 | 25.1 | 27104 | 39.9 | 86.7 | 66.1 | 5.0 | 47.8 | 5.3 | 0.14 |
| homelab-vllm-gptoss-120b-mxfp4.ctx8k | 65.3 | 25.0 | 31.9 | 2263 | 31.3 | 88.7 | 66.1 | 5.0 | 31.5 | 1.3 | 0.79 |
| homelab-vllm-gptoss-120b-mxfp4.fill4k | 65.3 | 31.7 | 34.0 | 1045 | 29.5 | 87.0 | 66.1 | 5.0 | 46.0 | 5.8 | 0.70 |
| homelab-vllm-gptoss-120b-mxfp4.single | 65.3 | 33.8 | 34.6 | 362 | 28.9 | 87.0 | 66.1 | 5.0 | 43.2 | 5.2 | 0.79 |
| homelab-vllm-inkling2-mini-dspark.conc32 | 20.2 | 253.2 | 8.7 | 1170 | 115.4 | 62.4 | 19.0 | 24.0 | 31.2 | 10.0 | 8.19 |
| homelab-vllm-inkling2-mini-dspark.conc8 | 20.2 | 111.6 | 15.1 | 734 | 66.4 | 60.4 | 19.0 | 24.0 | 26.1 | 4.8 | 4.27 |
| homelab-vllm-inkling2-mini-dspark.fill4k | 20.2 | 37.2 | 39.8 | 1538 | 25.1 | 60.3 | 19.0 | 24.0 | 24.1 | 2.6 | 1.57 |
| homelab-vllm-inkling2-mini-dspark.single | 20.2 | 34.3 | 33.8 | 431 | 29.6 | 60.0 | 19.0 | 24.0 | 22.6 | 2.7 | 1.52 |
| homelab-vllm-inkling2-mini-nospec.conc32 | 20.2 | 178.4 | 5.7 | 2996 | 174.4 | 56.7 | 18.2 | 24.0 | 24.9 | 11.3 | 7.25 |
| homelab-vllm-inkling2-mini-nospec.conc8 | 20.2 | 96.3 | 12.6 | 1772 | 79.7 | 56.7 | 18.2 | 24.0 | 23.1 | 4.8 | 4.27 |
| homelab-vllm-inkling2-mini-nospec.single | 20.2 | 33.8 | 34.7 | 403 | 28.9 | 56.4 | 18.2 | 24.0 | 20.7 | 2.5 | 1.64 |
| homelab-vllm-kimi-linear-48b-a3b-awq.conc32 |  | 298.0 | 9.7 | 1344 | 103.6 | 56.6 | 28.5 | 8.0 | 53.7 | 14.6 | 5.63 |
| homelab-vllm-kimi-linear-48b-a3b-awq.conc8 |  | 172.9 | 22.4 | 816 | 44.7 | 55.9 | 28.5 | 8.0 | 50.4 | 5.8 | 3.52 |
| homelab-vllm-kimi-linear-48b-a3b-awq.fill4k |  | 41.0 | 43.8 | 731 | 22.9 | 55.9 | 28.5 | 8.0 | 47.5 | 4.6 | 0.88 |
| homelab-vllm-kimi-linear-48b-a3b-awq.single |  | 43.1 | 44.3 | 231 | 22.6 | 55.7 | 28.5 | 8.0 | 44.7 | 4.1 | 0.99 |
| homelab-vllm-llama8b-bf16.conc32 |  | 354.0 | 12.0 | 3633 | 83.5 | 36.4 | 15.0 | 9.0 | 56.9 | 13.1 | 6.24 |
| homelab-vllm-llama8b-bf16.conc8 |  | 113.5 | 14.7 | 1432 | 67.9 | 36.0 | 15.0 | 9.0 | 44.7 | 8.0 | 2.57 |
| homelab-vllm-llama8b-bf16.fill4k |  | 14.1 | 14.4 | 847 | 69.6 | 35.6 | 15.0 | 9.0 | 46.8 | 13.6 | 0.30 |
| homelab-vllm-llama8b-bf16.single |  | 14.4 | 14.4 | 254 | 69.2 | 35.0 | 15.0 | 9.0 | 45.3 | 12.8 | 0.32 |
| homelab-vllm-llama8b-fp8-runtime.conc32 |  | 497.6 | 18.1 | 4433 | 55.1 | 29.9 | 8.5 | 9.0 | 52.5 | 8.6 | 9.53 |
| homelab-vllm-llama8b-fp8-runtime.conc8 |  | 187.2 | 25.6 | 1975 | 39.0 | 29.5 | 8.5 | 9.0 | 44.7 | 4.9 | 4.21 |
| homelab-vllm-llama8b-fp8-runtime.fill4k |  | 25.1 | 26.0 | 670 | 38.5 | 29.0 | 8.5 | 9.0 | 41.7 | 6.7 | 0.61 |
| homelab-vllm-llama8b-fp8-runtime.single |  | 26.6 | 27.0 | 141 | 37.1 | 28.8 | 8.5 | 9.0 | 40.0 | 6.1 | 0.67 |
| homelab-vllm-llama8b-fp8.conc32 |  | 503.1 | 18.1 | 4001 | 55.1 | 29.8 | 8.5 | 9.0 | 52.7 | 8.5 | 9.63 |
| homelab-vllm-llama8b-fp8.conc8 |  | 185.1 | 25.6 | 1935 | 39.1 | 29.4 | 8.5 | 9.0 | 44.3 | 4.9 | 4.21 |
| homelab-vllm-llama8b-fp8.fill4k |  | 25.0 | 25.8 | 659 | 38.8 | 28.9 | 8.5 | 9.0 | 41.6 | 6.8 | 0.61 |
| homelab-vllm-llama8b-fp8.single |  | 26.4 | 26.8 | 138 | 37.4 | 28.6 | 8.5 | 9.0 | 39.7 | 6.1 | 0.67 |
| homelab-vllm-minicpmv47-35b-a3b-int4.desc1 | 22.6 | 37.3 | 38.1 | 176 | 26.2 | 66.3 | 21.1 | 8.0 | 24.2 | 1.3 | 1.57 |
| homelab-vllm-minicpmv47-35b-a3b-int4.desc8 | 22.6 | 210.5 | 28.2 | 495 | 35.5 | 66.4 | 21.1 | 8.0 | 27.0 | 1.5 | 8.01 |
| homelab-vllm-minicpmv47-35b-a3b-int4.img1 | 22.6 | 31.1 | 38.0 | 385 | 26.3 | 61.5 | 21.1 | 8.0 | 25.1 | 0.8 | 1.28 |
| homelab-vllm-minicpmv47-35b-a3b-int4.img8 | 22.6 | 128.5 | 25.1 | 1354 | 39.9 | 66.4 | 21.1 | 8.0 | 35.8 | 1.1 | 3.69 |
| homelab-vllm-muse-glimmer-30b-bf16-dflash.conc32 | 64.7 | 147.4 | 5.2 | 3079 | 191.9 | 83.9 | 60.7 | 8.0 | 59.9 | 33.1 | 2.48 |
| homelab-vllm-muse-glimmer-30b-bf16-dflash.conc8 | 64.7 | 80.4 | 11.5 | 1490 | 86.6 | 83.8 | 60.7 | 8.0 | 37.4 | 9.5 | 2.15 |
| homelab-vllm-muse-glimmer-30b-bf16-dflash.fill4k | 64.7 | 11.2 | 12.0 | 3556 | 83.3 | 86.8 | 60.7 | 8.0 | 28.2 | 10.2 | 0.40 |
| homelab-vllm-muse-glimmer-30b-bf16-dflash.single | 64.7 | 14.2 | 13.9 | 1110 | 72.0 | 86.2 | 60.7 | 8.0 | 25.8 | 7.4 | 0.56 |
| homelab-vllm-muse-glimmer-30b-bf16-nospec.conc32 | 59.6 | 105.9 | 3.4 | 4646 | 291.0 | 75.9 | 55.8 | 8.0 | 34.4 | 26.4 | 3.10 |
| homelab-vllm-muse-glimmer-30b-bf16-nospec.conc8 | 59.6 | 31.9 | 4.1 | 2620 | 244.8 | 75.9 | 55.8 | 8.0 | 25.3 | 16.2 | 1.26 |
| homelab-vllm-muse-glimmer-30b-bf16-nospec.single | 59.6 | 4.2 | 4.2 | 811 | 238.6 | 75.6 | 55.8 | 8.0 | 26.4 | 25.9 | 0.16 |
| homelab-vllm-muse-glimmer-30b-fp8-dflash.conc32 | 5.1 | 201.4 | 7.2 | 1884 | 138.6 | 65.0 | 37.5 | 8.0 | 63.0 | 25.5 | 3.21 |
| homelab-vllm-muse-glimmer-30b-fp8-dflash.conc8 | 5.1 | 101.5 | 14.4 | 1011 | 69.6 | 61.7 | 37.5 | 8.0 | 37.1 | 7.4 | 2.77 |
| homelab-vllm-muse-glimmer-30b-fp8-dflash.fill4k | 5.1 | 15.2 | 16.5 | 2191 | 60.7 | 61.7 | 37.5 | 8.0 | 25.4 | 6.7 | 0.61 |
| homelab-vllm-muse-glimmer-30b-fp8-dflash.single | 5.1 | 15.5 | 15.1 | 761 | 66.2 | 61.7 | 37.5 | 8.0 | 22.9 | 6.0 | 0.69 |
| homelab-vllm-muse-glimmer-30b-nvfp4-dflash.conc32 | 29.8 | 127.3 | 4.4 | 3383 | 229.6 | 56.6 | 28.3 | 8.0 | 53.6 | 34.4 | 2.38 |
| homelab-vllm-muse-glimmer-30b-nvfp4-dflash.conc8 | 29.8 | 104.8 | 14.5 | 1405 | 69.1 | 52.5 | 28.3 | 8.0 | 45.9 | 8.9 | 2.30 |
| homelab-vllm-muse-glimmer-30b-nvfp4-dflash.fill4k | 29.8 | 21.0 | 24.1 | 3772 | 41.5 | 52.5 | 28.3 | 8.0 | 31.7 | 6.2 | 0.66 |
| homelab-vllm-muse-glimmer-30b-nvfp4-dflash.single | 29.8 | 27.1 | 28.6 | 1064 | 35.0 | 52.2 | 28.3 | 8.0 | 28.9 | 4.3 | 0.94 |
| homelab-vllm-nemotron3-nano-30b-a3b-nvfp4.conc32 | 19.4 | 383.7 | 12.2 | 803 | 81.9 | 44.2 | 18.7 | 8.0 | 57.9 | 12.3 | 6.67 |
| homelab-vllm-nemotron3-nano-30b-a3b-nvfp4.conc8 | 19.4 | 211.4 | 27.1 | 520 | 37.0 | 44.6 | 18.7 | 8.0 | 53.1 | 5.0 | 4.07 |
| homelab-vllm-nemotron3-nano-30b-a3b-nvfp4.fill4k | 19.4 | 60.0 | 63.4 | 463 | 15.8 | 44.0 | 18.7 | 8.0 | 47.5 | 3.2 | 1.29 |
| homelab-vllm-nemotron3-nano-30b-a3b-nvfp4.single | 19.4 | 62.6 | 63.7 | 159 | 15.7 | 41.3 | 18.7 | 8.0 | 45.3 | 2.9 | 1.42 |
| homelab-vllm-nemotron3-super-120b-a12b-nvfp4-mtp.conc32 | 80.4 | 55.0 | 11.5 | 247242 | 86.6 | 102.5 | 75.1 | 2.0 | 53.4 | 79.1 | 1.04 |
| homelab-vllm-nemotron3-super-120b-a12b-nvfp4-mtp.conc4-32k | 80.4 | 9.9 | 4.9 | 42762 | 203.3 | 105.4 | 75.1 | 2.0 | 45.0 | 9.2 | 0.22 |
| homelab-vllm-nemotron3-super-120b-a12b-nvfp4-mtp.conc8 | 80.4 | 55.0 | 12.0 | 26533 | 83.5 | 102.5 | 75.1 | 2.0 | 50.4 | 18.6 | 1.10 |
| homelab-vllm-nemotron3-super-120b-a12b-nvfp4-mtp.ctx128k | 80.4 | 2.4 | 22.6 | 96929 | 44.3 | 102.8 | 75.1 | 2.0 | 48.0 | 15.5 | 0.05 |
| homelab-vllm-nemotron3-super-120b-a12b-nvfp4-mtp.ctx256k | 80.4 | 1.0 | 21.2 | 240674 | 47.1 | 105.0 | 75.1 | 2.0 | 49.6 | 24.9 | 0.02 |
| homelab-vllm-nemotron3-super-120b-a12b-nvfp4-mtp.ctx32k | 80.4 | 8.4 | 24.2 | 19955 | 41.3 | 104.8 | 75.1 | 2.0 | 41.6 | 5.0 | 0.20 |
| homelab-vllm-nemotron3-super-120b-a12b-nvfp4-mtp.ctx64k | 80.4 | 4.7 | 23.0 | 43104 | 43.5 | 104.8 | 75.1 | 2.0 | 45.0 | 7.4 | 0.10 |
| homelab-vllm-nemotron3-super-120b-a12b-nvfp4-mtp.ctx8k | 80.4 | 15.1 | 21.4 | 4822 | 46.6 | 102.8 | 75.1 | 2.0 | 31.4 | 2.1 | 0.49 |
| homelab-vllm-nemotron3-super-120b-a12b-nvfp4-mtp.fill4k | 80.4 | 20.9 | 24.3 | 2347 | 41.2 | 102.5 | 75.1 | 2.0 | 46.7 | 9.1 | 0.45 |
| homelab-vllm-nemotron3-super-120b-a12b-nvfp4-mtp.single | 80.4 | 24.3 | 25.2 | 802 | 39.7 | 102.1 | 75.1 | 2.0 | 43.4 | 7.2 | 0.56 |
| homelab-vllm-nemotron35-bolt-74b-a9b-24gb-dflash.ctx32k |  | 10.3 | 67.8 | 20451 | 14.8 | 85.4 | 24.1 | 40.7 | 55.3 | 5.4 | 0.19 |
| homelab-vllm-nemotron35-bolt-74b-a9b-24gb-dflash.ctx64k |  | 5.2 | 51.3 | 44187 | 19.5 | 85.4 | 24.1 | 40.7 | 55.2 | 8.1 | 0.10 |
| homelab-vllm-nemotron35-bolt-74b-a9b-24gb-dflash.ctx8k |  | 30.5 | 68.2 | 4711 | 14.7 | 83.4 | 24.1 | 40.7 | 51.7 | 1.7 | 0.60 |
| homelab-vllm-nemotron35-bolt-74b-a9b-24gb-dflash.img1 |  | 17.9 | 82.2 | 2792 | 12.2 | 89.2 | 24.1 | 47.1 | 54.1 | 1.3 | 0.35 |
| homelab-vllm-nemotron35-bolt-74b-a9b-nvfp4-w4a16.conc32 |  | 170.3 | 5.5 | 2818 | 182.2 | 85.9 | 48.4 | 23.4 | 56.3 | 27.0 | 3.04 |
| homelab-vllm-nemotron35-bolt-74b-a9b-nvfp4-w4a16.conc8 |  | 84.5 | 11.0 | 1938 | 91.1 | 85.8 | 48.4 | 23.4 | 48.0 | 11.6 | 1.77 |
| homelab-vllm-nemotron35-bolt-74b-a9b-nvfp4-w4a16.fill4k |  | 16.7 | 17.6 | 1662 | 56.7 | 85.9 | 48.4 | 23.4 | 47.4 | 11.5 | 0.36 |
| homelab-vllm-nemotron35-bolt-74b-a9b-nvfp4-w4a16.single |  | 17.4 | 17.7 | 504 | 56.4 | 85.6 | 48.4 | 23.4 | 44.5 | 10.4 | 0.39 |
| homelab-vllm-qwen3-8b-bf16.conc32 | 16.4 | 347.5 | 11.8 | 3393 | 84.7 | 37.6 | 15.3 | 10.1 | 57.2 | 13.3 | 6.14 |
| homelab-vllm-qwen3-8b-bf16.conc8 | 16.4 | 111.5 | 14.6 | 1651 | 68.4 | 37.2 | 15.3 | 10.1 | 44.6 | 8.1 | 2.52 |
| homelab-vllm-qwen3-8b-bf16.fill4k | 16.4 | 13.7 | 13.9 | 870 | 71.8 | 36.7 | 15.3 | 10.1 | 46.4 | 13.7 | 0.30 |
| homelab-vllm-qwen3-8b-bf16.single | 16.4 | 14.2 | 14.4 | 258 | 69.7 | 36.2 | 15.3 | 10.1 | 45.2 | 13.0 | 0.32 |
| homelab-vllm-qwen3-8b-fp8-runtime.conc32 | 16.4 | 475.8 | 17.3 | 4476 | 57.6 | 31.2 | 8.9 | 10.1 | 52.6 | 8.9 | 9.16 |
| homelab-vllm-qwen3-8b-fp8-runtime.conc8 | 16.4 | 182.3 | 25.2 | 2002 | 39.8 | 30.8 | 8.9 | 10.1 | 45.1 | 5.0 | 4.08 |
| homelab-vllm-qwen3-8b-fp8-runtime.fill4k | 16.4 | 24.7 | 25.7 | 694 | 38.9 | 30.2 | 8.9 | 10.1 | 42.4 | 7.0 | 0.59 |
| homelab-vllm-qwen3-8b-fp8-runtime.single | 16.4 | 25.8 | 26.2 | 135 | 38.2 | 30.1 | 8.9 | 10.1 | 40.2 | 6.3 | 0.65 |
| homelab-vllm-qwen3-8b-fp8.conc32 | 9.4 | 532.6 | 18.1 | 2455 | 55.2 | 31.4 | 8.8 | 10.1 | 56.0 | 8.5 | 9.63 |
| homelab-vllm-qwen3-8b-fp8.conc8 | 9.4 | 166.8 | 21.7 | 1122 | 46.1 | 31.0 | 8.8 | 10.1 | 41.6 | 5.0 | 4.08 |
| homelab-vllm-qwen3-8b-fp8.fill4k | 9.4 | 21.4 | 21.9 | 609 | 45.6 | 30.3 | 8.8 | 10.1 | 39.0 | 7.4 | 0.56 |
| homelab-vllm-qwen3-8b-fp8.single | 9.4 | 22.0 | 22.3 | 141 | 44.9 | 30.1 | 8.8 | 10.1 | 36.4 | 6.7 | 0.61 |
| homelab-vllm-qwen3-coder-30b-a3b-awq.conc32 | 18.1 | 438.6 | 14.1 | 948 | 71.0 | 53.6 | 16.9 | 8.0 | 53.7 | 9.9 | 8.23 |
| homelab-vllm-qwen3-coder-30b-a3b-awq.conc8 | 18.1 | 223.9 | 29.0 | 597 | 34.5 | 44.7 | 16.9 | 8.0 | 49.3 | 4.4 | 4.65 |
| homelab-vllm-qwen3-coder-30b-a3b-awq.fill4k | 18.1 | 67.6 | 73.5 | 630 | 13.6 | 40.6 | 16.9 | 8.0 | 46.6 | 2.7 | 1.50 |
| homelab-vllm-qwen3-coder-30b-a3b-awq.single | 18.1 | 75.3 | 77.2 | 170 | 12.9 | 41.7 | 16.9 | 8.0 | 42.4 | 2.2 | 1.83 |
| homelab-vllm-qwen3-coder-next-fp8.conc32 | 0.0 | 115.7 | 3.7 | 2580 | 272.8 | 94.3 | 75.5 | 2.0 | 52.0 | 36.6 | 2.24 |
| homelab-vllm-qwen3-coder-next-fp8.conc8 | 0.0 | 79.8 | 10.3 | 1793 | 97.2 | 94.2 | 75.5 | 2.0 | 49.2 | 12.6 | 1.63 |
| homelab-vllm-qwen3-coder-next-fp8.fill4k | 0.0 | 36.3 | 40.4 | 1441 | 24.8 | 94.3 | 75.5 | 2.0 | 43.7 | 4.9 | 0.84 |
| homelab-vllm-qwen3-coder-next-fp8.single | 0.0 | 39.2 | 40.9 | 513 | 24.5 | 94.2 | 75.5 | 2.0 | 40.8 | 4.2 | 0.97 |
| homelab-vllm-qwen3-coder-next-nvfp4.conc32 | 47.9 | 264.5 | 8.4 | 1414 | 118.6 | 64.9 | 44.3 | 8.0 | 49.1 | 15.1 | 5.43 |
| homelab-vllm-qwen3-coder-next-nvfp4.conc4-32k | 47.9 | 22.1 | 7.4 | 11481 | 134.8 | 85.2 | 44.3 | 18.0 | 39.2 | 3.6 | 0.57 |
| homelab-vllm-qwen3-coder-next-nvfp4.conc8 | 47.9 | 152.6 | 19.7 | 1007 | 50.6 | 64.8 | 44.3 | 8.0 | 45.9 | 6.1 | 3.37 |
| homelab-vllm-qwen3-coder-next-nvfp4.ctx128k | 47.9 | 3.6 | 27.5 | 62443 | 36.3 | 85.1 | 44.3 | 18.0 | 46.5 | 9.9 | 0.08 |
| homelab-vllm-qwen3-coder-next-nvfp4.ctx256k | 47.9 | 1.2 | 23.1 | 197409 | 43.2 | 87.4 | 44.3 | 18.0 | 50.5 | 20.9 | 0.02 |
| homelab-vllm-qwen3-coder-next-nvfp4.ctx32k | 47.9 | 15.2 | 32.5 | 8958 | 30.8 | 85.0 | 44.3 | 18.0 | 34.0 | 2.2 | 0.47 |
| homelab-vllm-qwen3-coder-next-nvfp4.ctx64k | 47.9 | 8.3 | 30.3 | 22463 | 33.0 | 85.0 | 44.3 | 18.0 | 40.5 | 3.7 | 0.21 |
| homelab-vllm-qwen3-coder-next-nvfp4.ctx8k | 47.9 | 27.3 | 33.8 | 1836 | 29.6 | 87.0 | 44.3 | 18.0 | 26.2 | 1.0 | 1.02 |
| homelab-vllm-qwen3-coder-next-nvfp4.fill4k | 47.9 | 34.9 | 36.9 | 850 | 27.1 | 64.8 | 44.3 | 8.0 | 45.1 | 5.2 | 0.79 |
| homelab-vllm-qwen3-coder-next-nvfp4.single | 47.9 | 36.6 | 37.2 | 265 | 26.9 | 65.4 | 44.3 | 8.0 | 43.7 | 4.8 | 0.85 |
| homelab-vllm-qwen35-9b-fp8.desc1 | 14.0 | 18.4 | 18.7 | 127 | 53.6 | 44.4 | 12.7 | 12.0 | 24.3 | 2.6 | 0.78 |
| homelab-vllm-qwen35-9b-fp8.desc8 | 14.0 | 124.2 | 19.2 | 500 | 52.1 | 48.2 | 12.7 | 12.0 | 31.9 | 3.1 | 3.96 |
| homelab-vllm-qwen35-9b-fp8.img1 | 14.0 | 11.2 | 18.1 | 1526 | 55.2 | 43.0 | 12.7 | 12.0 | 38.0 | 3.4 | 0.30 |
| homelab-vllm-qwen35-9b-fp8.img8 | 14.0 | 30.0 | 6.2 | 4053 | 161.9 | 44.8 | 12.7 | 12.0 | 54.5 | 7.4 | 0.56 |
| homelab-vllm-qwen36-27b-nvfp4.conc32 |  | 171.4 | 5.7 | 5712 | 175.0 | 41.2 | 19.9 | 8.0 | 59.2 | 28.2 | 2.91 |
| homelab-vllm-qwen36-27b-nvfp4.conc8 |  | 75.7 | 10.2 | 3809 | 98.2 | 41.2 | 19.9 | 8.0 | 50.5 | 13.6 | 1.51 |
| homelab-vllm-qwen36-27b-nvfp4.fill4k |  | 11.4 | 12.2 | 3361 | 81.7 | 41.3 | 19.9 | 8.0 | 47.4 | 17.0 | 0.24 |
| homelab-vllm-qwen36-27b-nvfp4.single |  | 12.1 | 12.3 | 860 | 81.1 | 41.0 | 19.9 | 8.0 | 45.2 | 15.2 | 0.27 |
| homelab-vllm-qwen36-35b-a3b-nvfp4-mtp-kvbf16.ctx128k | 23.5 | 4.9 | 26.4 | 42343 | 37.9 | 84.7 | 21.9 | 30.0 | 54.2 | 8.3 | 0.09 |
| homelab-vllm-qwen36-35b-a3b-nvfp4-mtp-kvbf16.ctx32k | 23.5 | 24.9 | 59.8 | 6026 | 16.7 | 84.5 | 21.9 | 30.0 | 41.7 | 1.7 | 0.60 |
| homelab-vllm-qwen36-35b-a3b-nvfp4-mtp.conc32 | 23.5 | 481.7 | 19.0 | 3228 | 52.5 | 55.1 | 21.9 | 8.0 | 57.2 | 9.6 | 8.52 |
| homelab-vllm-qwen36-35b-a3b-nvfp4-mtp.conc4-32k | 23.5 | 31.1 | 14.2 | 13449 | 70.6 | 70.6 | 21.9 | 15.0 | 45.4 | 3.0 | 0.68 |
| homelab-vllm-qwen36-35b-a3b-nvfp4-mtp.conc8 | 23.5 | 301.8 | 40.8 | 330 | 24.5 | 51.1 | 21.9 | 8.0 | 52.6 | 3.5 | 5.88 |
| homelab-vllm-qwen36-35b-a3b-nvfp4-mtp.ctx128k | 23.5 | 4.7 | 78.5 | 50621 | 12.7 | 70.5 | 21.9 | 15.0 | 51.8 | 8.3 | 0.09 |
| homelab-vllm-qwen36-35b-a3b-nvfp4-mtp.ctx256k | 23.5 | 1.5 | 78.6 | 165103 | 12.7 | 72.6 | 21.9 | 15.0 | 55.2 | 18.5 | 0.03 |
| homelab-vllm-qwen36-35b-a3b-nvfp4-mtp.ctx32k | 23.5 | 28.0 | 109.0 | 6679 | 9.2 | 72.3 | 21.9 | 15.0 | 41.8 | 1.5 | 0.68 |
| homelab-vllm-qwen36-35b-a3b-nvfp4-mtp.ctx64k | 23.5 | 12.7 | 91.0 | 17402 | 11.0 | 72.3 | 21.9 | 15.0 | 48.1 | 2.8 | 0.27 |
| homelab-vllm-qwen36-35b-a3b-nvfp4-mtp.ctx8k | 23.5 | 60.7 | 88.9 | 1291 | 11.3 | 72.5 | 21.9 | 15.0 | 29.4 | 0.4 | 2.56 |
| homelab-vllm-qwen36-35b-a3b-nvfp4-mtp.desc1 | 23.5 | 110.4 | 120.3 | 135 | 8.3 | 68.3 | 21.9 | 8.0 | 24.4 | 0.4 | 4.67 |
| homelab-vllm-qwen36-35b-a3b-nvfp4-mtp.desc8 | 23.5 | 238.3 | 42.7 | 382 | 23.4 | 69.5 | 21.9 | 8.0 | 38.5 | 1.9 | 6.28 |
| homelab-vllm-qwen36-35b-a3b-nvfp4-mtp.fill4k | 23.5 | 104.8 | 122.1 | 592 | 8.2 | 50.8 | 21.9 | 8.0 | 47.5 | 1.8 | 2.30 |
| homelab-vllm-qwen36-35b-a3b-nvfp4-mtp.img1 | 23.5 | 23.9 | 128.8 | 1421 | 7.8 | 66.8 | 21.9 | 8.0 | 50.2 | 2.1 | 0.49 |
| homelab-vllm-qwen36-35b-a3b-nvfp4-mtp.img8 | 23.5 | 36.0 | 7.6 | 3256 | 131.1 | 68.5 | 21.9 | 8.0 | 55.5 | 6.2 | 0.66 |
| homelab-vllm-qwen36-35b-a3b-nvfp4-mtp.single | 23.5 | 112.8 | 118.1 | 183 | 8.5 | 50.4 | 21.9 | 8.0 | 43.2 | 1.5 | 2.73 |
| homelab-vllm-qwen36-35b-a3b-nvfp4-nospec.conc32 | 23.5 | 379.3 | 12.1 | 1014 | 82.4 | 60.7 | 20.3 | 8.0 | 28.9 | 6.2 | 13.21 |
| homelab-vllm-qwen36-35b-a3b-nvfp4-nospec.conc8 | 23.5 | 226.6 | 29.3 | 640 | 34.1 | 60.7 | 20.3 | 8.0 | 25.8 | 2.4 | 8.53 |
| homelab-vllm-qwen36-35b-a3b-nvfp4-nospec.single | 23.5 | 72.4 | 74.5 | 176 | 13.4 | 60.7 | 20.3 | 8.0 | 21.1 | 1.1 | 3.72 |
| homelab-vllm-qwen38-27b-bf16-dflash2.conc32 | 3.9 | 42.3 | 11.4 | 324513 | 88.1 | 79.8 | 54.8 | 8.0 | 52.1 | 100.5 | 0.81 |
| homelab-vllm-qwen38-27b-bf16-dflash2.conc8 | 3.9 | 41.1 | 10.6 | 46891 | 94.2 | 79.9 | 54.8 | 8.0 | 51.7 | 25.7 | 0.80 |
| homelab-vllm-qwen38-27b-bf16-dflash2.fill4k | 3.9 | 12.4 | 13.7 | 3343 | 72.9 | 79.9 | 54.8 | 8.0 | 45.1 | 14.9 | 0.28 |
| homelab-vllm-qwen38-27b-bf16-dflash2.single | 3.9 | 13.5 | 15.0 | 1082 | 66.6 | 80.0 | 54.8 | 8.0 | 42.2 | 12.7 | 0.32 |
| homelab-vllm-qwen38-27b-fp8-dflash2.conc32 | 34.7 | 69.8 | 18.7 | 199666 | 53.5 | 57.0 | 32.2 | 8.0 | 47.5 | 55.5 | 1.48 |
| homelab-vllm-qwen38-27b-fp8-dflash2.conc8 | 34.7 | 69.1 | 18.2 | 27844 | 55.1 | 57.0 | 32.2 | 8.0 | 47.7 | 14.0 | 1.46 |
| homelab-vllm-qwen38-27b-fp8-dflash2.ctx128k | 34.7 | 1.7 | 22.7 | 135468 | 44.1 | 89.0 | 32.2 | 37.0 | 55.2 | 24.3 | 0.03 |
| homelab-vllm-qwen38-27b-fp8-dflash2.ctx32k | 34.7 | 8.2 | 23.6 | 20127 | 42.4 | 86.8 | 32.2 | 37.0 | 49.6 | 6.1 | 0.17 |
| homelab-vllm-qwen38-27b-fp8-dflash2.desc1 | 34.7 | 19.5 | 18.4 | 457 | 54.4 | 76.5 | 32.2 | 24.0 | 23.4 | 2.4 | 0.84 |
| homelab-vllm-qwen38-27b-fp8-dflash2.desc8 | 34.7 | 90.5 | 14.3 | 875 | 70.1 | 77.0 | 32.2 | 24.0 | 38.6 | 5.1 | 2.38 |
| homelab-vllm-qwen38-27b-fp8-dflash2.fill4k | 34.7 | 19.7 | 20.7 | 2146 | 48.3 | 57.2 | 32.2 | 8.0 | 43.8 | 9.0 | 0.46 |
| homelab-vllm-qwen38-27b-fp8-dflash2.img1 | 34.7 | 10.1 | 27.3 | 2952 | 36.7 | 75.1 | 32.2 | 24.0 | 47.0 | 4.7 | 0.22 |
| homelab-vllm-qwen38-27b-fp8-dflash2.img8 | 34.7 | 18.1 | 3.7 | 6746 | 271.6 | 76.8 | 32.2 | 24.0 | 58.5 | 13.1 | 0.31 |
| homelab-vllm-qwen38-27b-fp8-dflash2.single | 34.7 | 21.6 | 22.2 | 653 | 45.0 | 57.1 | 32.2 | 8.0 | 40.0 | 7.4 | 0.55 |
| homelab-vllm-qwen38-27b-nvfp4-dflash2.conc32 | 25.8 | 93.4 | 24.7 | 149771 | 40.4 | 49.0 | 23.6 | 8.0 | 55.1 | 48.1 | 1.70 |
| homelab-vllm-qwen38-27b-nvfp4-dflash2.conc4-32k | 25.8 | 14.1 | 6.8 | 37832 | 148.1 | 87.9 | 23.6 | 45.3 | 55.1 | 7.9 | 0.26 |
| homelab-vllm-qwen38-27b-nvfp4-dflash2.conc8 | 25.8 | 97.1 | 26.1 | 20364 | 38.4 | 49.0 | 23.6 | 8.0 | 54.3 | 11.4 | 1.80 |
| homelab-vllm-qwen38-27b-nvfp4-dflash2.ctx128k | 25.8 | 2.1 | 23.4 | 111125 | 42.8 | 87.7 | 23.6 | 45.3 | 56.4 | 20.3 | 0.04 |
| homelab-vllm-qwen38-27b-nvfp4-dflash2.ctx256k | 25.8 | 0.7 | 32.1 | 362622 | 31.1 | 89.8 | 23.6 | 45.3 | 57.7 | 42.6 | 0.01 |
| homelab-vllm-qwen38-27b-nvfp4-dflash2.ctx32k | 25.8 | 11.5 | 33.8 | 15079 | 29.6 | 87.6 | 23.6 | 45.3 | 48.3 | 4.2 | 0.24 |
| homelab-vllm-qwen38-27b-nvfp4-dflash2.ctx64k | 25.8 | 5.3 | 27.9 | 38895 | 35.8 | 89.6 | 23.6 | 45.3 | 52.9 | 7.7 | 0.10 |
| homelab-vllm-qwen38-27b-nvfp4-dflash2.ctx8k | 25.8 | 22.9 | 30.1 | 3052 | 33.3 | 87.5 | 23.6 | 45.3 | 33.1 | 1.5 | 0.68 |
| homelab-vllm-qwen38-27b-nvfp4-dflash2.desc1 | 25.8 | 27.8 | 26.9 | 363 | 37.2 | 69.1 | 23.6 | 24.0 | 25.0 | 1.8 | 1.12 |
| homelab-vllm-qwen38-27b-nvfp4-dflash2.desc8 | 25.8 | 117.5 | 19.4 | 701 | 51.6 | 69.6 | 23.6 | 24.0 | 40.9 | 4.1 | 2.92 |
| homelab-vllm-qwen38-27b-nvfp4-dflash2.fill4k | 25.8 | 28.0 | 28.9 | 1473 | 34.6 | 49.1 | 23.6 | 8.0 | 45.3 | 6.5 | 0.62 |
| homelab-vllm-qwen38-27b-nvfp4-dflash2.img1 | 25.8 | 12.8 | 36.0 | 2333 | 27.8 | 67.7 | 23.6 | 24.0 | 45.8 | 3.6 | 0.28 |
| homelab-vllm-qwen38-27b-nvfp4-dflash2.img8 | 25.8 | 22.5 | 4.5 | 6100 | 219.8 | 69.4 | 23.6 | 24.0 | 56.4 | 10.2 | 0.40 |
| homelab-vllm-qwen38-27b-nvfp4-dflash2.single | 25.8 | 31.4 | 32.6 | 486 | 30.7 | 49.1 | 23.6 | 8.0 | 43.2 | 5.6 | 0.73 |
| homelab-vllm-qwen38-27b-nvfp4-nospec.conc32 | 21.9 | 206.3 | 6.6 | 1216 | 151.7 | 48.7 | 19.8 | 12.0 | 32.4 | 12.8 | 6.40 |
| homelab-vllm-qwen38-27b-nvfp4-nospec.conc8 | 21.9 | 79.9 | 10.2 | 1072 | 98.1 | 48.6 | 19.8 | 12.0 | 26.0 | 6.6 | 3.10 |
| homelab-vllm-qwen38-27b-nvfp4-nospec.single | 21.9 | 11.8 | 11.9 | 328 | 84.4 | 48.7 | 19.8 | 12.0 | 23.3 | 8.0 | 0.51 |
| homelab-vllm-qwen4-35b-a3b-fp8-mtp.conc32 | 68.3 | 148.4 | 6.8 | 26697 | 147.1 | 96.6 | 37.4 | 10.0 | 27.2 | 14.9 | 5.48 |
| homelab-vllm-qwen4-35b-a3b-fp8-mtp.conc4-32k | 68.3 | 21.2 | 9.3 | 20193 | 107.8 | 96.3 | 37.4 | 10.0 | 36.3 | 3.5 | 0.59 |
| homelab-vllm-qwen4-35b-a3b-fp8-mtp.conc8 | 68.3 | 108.2 | 14.3 | 686 | 70.0 | 96.2 | 37.4 | 10.0 | 27.2 | 5.1 | 4.00 |
| homelab-vllm-qwen4-35b-a3b-fp8-mtp.ctx128k | 68.3 | 5.2 | 37.4 | 41866 | 26.8 | 96.3 | 37.4 | 10.0 | 36.4 | 5.3 | 0.14 |
| homelab-vllm-qwen4-35b-a3b-fp8-mtp.ctx256k | 68.3 | 2.8 | 44.0 | 86880 | 22.7 | 96.3 | 37.4 | 10.0 | 37.1 | 6.8 | 0.07 |
| homelab-vllm-qwen4-35b-a3b-fp8-mtp.ctx32k-1 | 68.3 | 32.2 | 37.0 | 970 | 27.0 | 96.3 | 37.4 | 10.0 | 26.2 | 3.3 | 1.25 |
| homelab-vllm-qwen4-35b-a3b-fp8-mtp.ctx32k-4 | 68.3 | 54.6 | 18.4 | 1238 | 54.2 | 96.4 | 37.4 | 10.0 | 30.6 | 9.1 | 1.80 |
| homelab-vllm-qwen4-35b-a3b-fp8-mtp.ctx32k | 68.3 | 14.5 | 35.1 | 10507 | 28.5 | 96.2 | 37.4 | 10.0 | 33.2 | 2.3 | 0.45 |
| homelab-vllm-qwen4-35b-a3b-fp8-mtp.ctx60k-4 | 68.3 | 46.6 | 18.4 | 1166 | 54.4 | 96.4 | 37.4 | 10.0 | 32.0 | 11.1 | 1.47 |
| homelab-vllm-qwen4-35b-a3b-fp8-mtp.ctx64k | 68.3 | 9.3 | 39.2 | 21006 | 25.5 | 96.3 | 37.4 | 10.0 | 35.0 | 2.9 | 0.27 |
| homelab-vllm-qwen4-35b-a3b-fp8-mtp.ctx8k | 68.3 | 26.2 | 36.0 | 2539 | 27.8 | 96.2 | 37.4 | 10.0 | 28.0 | 1.1 | 0.97 |
| homelab-vllm-qwen4-35b-a3b-fp8-mtp.desc1 | 68.3 | 38.2 | 39.8 | 262 | 25.1 | 99.5 | 37.4 | 10.0 | 24.7 | 1.3 | 1.56 |
| homelab-vllm-qwen4-35b-a3b-fp8-mtp.desc8 | 68.3 | 66.2 | 15.7 | 655 | 63.7 | 101.4 | 37.4 | 10.0 | 24.4 | 4.5 | 2.74 |
| homelab-vllm-qwen4-35b-a3b-fp8-mtp.fill4k | 68.3 | 33.8 | 37.7 | 1206 | 26.5 | 96.2 | 37.4 | 10.0 | 25.9 | 3.1 | 1.33 |
| homelab-vllm-qwen4-35b-a3b-fp8-mtp.img1 | 68.3 | 9.3 | 47.7 | 1980 | 21.0 | 100.2 | 37.4 | 10.0 | 30.4 | 3.3 | 0.31 |
| homelab-vllm-qwen4-35b-a3b-fp8-mtp.img8 | 68.3 | 13.0 | 3.0 | 11759 | 336.0 | 101.1 | 37.4 | 10.0 | 29.7 | 9.3 | 0.44 |
| homelab-vllm-qwen4-35b-a3b-fp8-mtp.single | 68.3 | 36.5 | 37.4 | 355 | 26.7 | 95.7 | 37.4 | 10.0 | 24.6 | 2.7 | 1.50 |
| homelab-vllm-qwen4-35b-a3b-fp8-nospec.conc32 | 68.3 | 172.2 | 5.5 | 1789 | 181.7 | 94.0 | 36.5 | 10.0 | 28.3 | 13.3 | 6.16 |
| homelab-vllm-qwen4-35b-a3b-fp8-nospec.conc8 | 68.3 | 100.2 | 12.9 | 1219 | 77.7 | 94.0 | 36.5 | 10.0 | 27.4 | 5.6 | 3.66 |
| homelab-vllm-qwen4-35b-a3b-fp8-nospec.single | 68.3 | 29.1 | 29.6 | 341 | 33.7 | 93.5 | 36.5 | 10.0 | 23.7 | 3.3 | 1.24 |
| homelab-vllm-qwen4-35b-a3b-nvfp4-mtp.conc32 | 46.9 | 329.8 | 15.4 | 13376 | 64.7 | 93.7 | 24.8 | 10.0 | 32.5 | 8.1 | 10.11 |
| homelab-vllm-qwen4-35b-a3b-nvfp4-mtp.conc4-32k | 46.9 | 30.1 | 17.7 | 17007 | 56.5 | 92.3 | 24.8 | 10.0 | 40.7 | 2.7 | 0.76 |
| homelab-vllm-qwen4-35b-a3b-nvfp4-mtp.conc8 | 46.9 | 187.7 | 25.9 | 439 | 38.6 | 92.2 | 24.8 | 10.0 | 28.5 | 3.1 | 6.67 |
| homelab-vllm-qwen4-35b-a3b-nvfp4-mtp.ctx128k | 46.9 | 7.3 | 45.1 | 29552 | 22.2 | 92.3 | 24.8 | 10.0 | 40.7 | 4.2 | 0.18 |
| homelab-vllm-qwen4-35b-a3b-nvfp4-mtp.ctx256k | 46.9 | 3.9 | 64.1 | 62169 | 15.6 | 92.3 | 24.8 | 10.0 | 42.6 | 5.5 | 0.09 |
| homelab-vllm-qwen4-35b-a3b-nvfp4-mtp.ctx32k-1 | 46.9 | 43.3 | 48.8 | 644 | 20.5 | 92.3 | 24.8 | 10.0 | 26.7 | 2.5 | 1.65 |
| homelab-vllm-qwen4-35b-a3b-nvfp4-mtp.ctx32k-4 | 46.9 | 84.7 | 29.6 | 846 | 33.8 | 92.3 | 24.8 | 10.0 | 33.5 | 6.4 | 2.54 |
| homelab-vllm-qwen4-35b-a3b-nvfp4-mtp.ctx32k | 46.9 | 20.7 | 49.3 | 7336 | 20.3 | 92.3 | 24.8 | 10.0 | 35.6 | 1.8 | 0.58 |
| homelab-vllm-qwen4-35b-a3b-nvfp4-mtp.ctx60k-4 | 46.9 | 67.7 | 28.9 | 851 | 34.6 | 92.4 | 24.8 | 10.0 | 35.5 | 8.5 | 1.93 |
| homelab-vllm-qwen4-35b-a3b-nvfp4-mtp.ctx64k | 46.9 | 12.7 | 46.7 | 14579 | 21.4 | 92.3 | 24.8 | 10.0 | 38.5 | 2.3 | 0.33 |
| homelab-vllm-qwen4-35b-a3b-nvfp4-mtp.ctx8k | 46.9 | 33.6 | 40.2 | 1761 | 24.9 | 92.3 | 24.8 | 10.0 | 28.3 | 0.8 | 1.22 |
| homelab-vllm-qwen4-35b-a3b-nvfp4-mtp.desc1 | 46.9 | 52.5 | 53.8 | 171 | 18.6 | 95.9 | 24.8 | 10.0 | 24.3 | 0.9 | 2.23 |
| homelab-vllm-qwen4-35b-a3b-nvfp4-mtp.desc8 | 46.9 | 157.6 | 28.5 | 420 | 35.1 | 98.0 | 24.8 | 10.0 | 33.7 | 2.6 | 4.74 |
| homelab-vllm-qwen4-35b-a3b-nvfp4-mtp.fill4k | 46.9 | 47.1 | 51.6 | 838 | 19.4 | 92.2 | 24.8 | 10.0 | 24.9 | 2.1 | 1.92 |
| homelab-vllm-qwen4-35b-a3b-nvfp4-mtp.img1 | 46.9 | 16.4 | 62.8 | 1657 | 15.9 | 96.6 | 24.8 | 10.0 | 40.7 | 2.5 | 0.41 |
| homelab-vllm-qwen4-35b-a3b-nvfp4-mtp.img8 | 46.9 | 28.5 | 7.2 | 6120 | 138.4 | 97.8 | 24.8 | 10.0 | 48.0 | 6.8 | 0.60 |
| homelab-vllm-qwen4-35b-a3b-nvfp4-mtp.single | 46.9 | 50.5 | 53.5 | 267 | 18.7 | 92.2 | 24.8 | 10.0 | 23.0 | 1.8 | 2.24 |

## Accuracy

| bench | docparse.olmocr | docparse.omnidocbench | docparse.opb_fr | docparse.opb_hw | qualitybench-needle.needle_by_length.think-off | qualitybench-needle.needle_by_length.think-on | qualitybench.bfcl.think-off | qualitybench.bfcl.think-on | qualitybench.gsm8k.think-off | qualitybench.gsm8k.think-on | qualitybench.humaneval.think-off | qualitybench.humaneval.think-on | qualitybench.ifeval.think-off | qualitybench.ifeval.think-on | qualitybench.lcb.think-off | qualitybench.lcb.think-on | qualitybench.lcb_full.think-off | qualitybench.lcb_full.think-on | qualitybench.mbpp.think-off | qualitybench.mbpp.think-on | qualitybench.mmlu_pro.think-off | qualitybench.mmlu_pro.think-on | vqa.chartqa | vqa.docvqa | vqa.mmmu | vqa.ocrbench | SWE-bench solved | looped | step limit | solved/h |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| homelab-docparse-deepseek-ocr2.quality | 75.3 | 90.4 | 36.5 | 33.2 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| homelab-docparse-docling.quality | 53.4 | 47.2 | 41.8 | 21.7 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| homelab-docparse-dots-mocr.quality | 80.6 |  | 54.3 | 57.1 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| homelab-docparse-gemma4-26b-a4b-nvfp4-mtp.quality | 54.5 |  | 35.6 | 55.2 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| homelab-docparse-gemma4-31b-nvfp4-mtp.quality | 54.9 |  | 38.5 | 56.9 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| homelab-docparse-gemma4-e4b.quality | 47.1 |  | 32.2 | 45.6 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| homelab-docparse-glm-ocr.quality | 72.2 |  | 47.1 | 47.0 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| homelab-docparse-granite-docling-258m.quality | 47.9 |  | 24.5 | 18.4 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| homelab-docparse-lightonocr3-0p8b.quality | 72.1 | 88.6 | 53.8 | 61.0 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| homelab-docparse-lightonocr3-4b.quality | 69.8 | 86.6 | 61.1 | 65.9 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| homelab-docparse-mineru25-pro.quality | 69.3 | 92.8 | 49.5 | 41.5 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| homelab-docparse-nanonets-ocr2-3b.quality | 66.7 |  | 55.3 | 59.3 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| homelab-docparse-nemotron35-parse.quality | 33.9 | 28.8 | 19.2 | 30.5 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| homelab-docparse-olmocr2-7b-fp8.quality | 81.4 |  | 47.1 | 65.7 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| homelab-docparse-paddleocr-vl16.quality | 76.8 | 94.0 | 35.1 | 47.5 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| homelab-docparse-ppocrv6.quality | 23.0 | 19.0 | 27.4 | 26.1 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| homelab-docparse-qwen35-2b.quality | 74.0 | 76.6 | 49.0 | 54.1 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| homelab-docparse-qwen36-35b-a3b-nvfp4-mtp.quality | 74.6 |  | 63.5 | 66.8 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| homelab-docparse-qwen3vl-8b-fp8.quality | 73.9 | 81.0 | 52.9 | 59.6 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| homelab-docparse-tesseract.quality | 35.9 | 17.7 | 25.0 | 3.8 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| homelab-llamacpp-bonsai25-27b-q2-bfcl |  |  |  |  |  |  | 92.0 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| homelab-llamacpp-bonsai25-27b-q2-quality |  |  |  |  |  |  |  |  | 96.2 |  | 94.1 |  | 78.2 |  | 44.4 |  |  |  | 73.7 |  | 60.0 |  |  |  |  |  |  |  |  |  |
| homelab-llamacpp-deepseek-v4-flash-q2-bfcl |  |  |  |  |  |  | 92.5 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| homelab-llamacpp-deepseek-v4-flash-q2-quality |  |  |  |  |  |  |  |  | 97.7 |  | 94.1 |  | 74.5 |  | 27.8 |  |  |  | 76.3 |  | 75.0 |  |  |  |  |  |  |  |  |  |
| homelab-llamacpp-drtulu2-4b-bf16-quality |  |  |  |  |  |  |  |  | 95.5 |  | 76.5 |  | 81.8 |  | 27.8 |  |  |  | 68.4 |  | 52.0 |  |  |  |  |  |  |  |  |  |
| homelab-llamacpp-drtulu2-4b-iq2m-quality |  |  |  |  |  |  |  |  | 58.3 |  | 47.1 |  | 56.4 |  | 11.1 |  |  |  | 47.4 |  | 17.0 |  |  |  |  |  |  |  |  |  |
| homelab-llamacpp-drtulu2-4b-iq4xs-quality |  |  |  |  |  |  |  |  | 90.9 |  | 76.5 |  | 74.5 |  | 22.2 |  |  |  | 60.5 |  | 56.0 |  |  |  |  |  |  |  |  |  |
| homelab-llamacpp-drtulu2-4b-q3km-quality |  |  |  |  |  |  |  |  | 94.7 |  | 64.7 |  | 72.7 |  | 33.3 |  |  |  | 63.2 |  | 59.0 |  |  |  |  |  |  |  |  |  |
| homelab-llamacpp-drtulu2-4b-q4km-quality |  |  |  |  |  |  |  |  | 94.7 |  | 64.7 |  | 78.2 |  | 27.8 |  |  |  | 63.2 |  | 51.0 |  |  |  |  |  |  |  |  |  |
| homelab-llamacpp-drtulu2-4b-q5km-quality |  |  |  |  |  |  |  |  | 93.2 |  | 64.7 |  | 78.2 |  | 27.8 |  |  |  | 57.9 |  | 58.0 |  |  |  |  |  |  |  |  |  |
| homelab-llamacpp-drtulu2-4b-q6k-quality |  |  |  |  |  |  |  |  | 91.7 |  | 70.6 |  | 78.2 |  | 27.8 |  |  |  | 63.2 |  | 54.0 |  |  |  |  |  |  |  |  |  |
| homelab-llamacpp-drtulu2-4b-q8-bfcl |  |  |  |  |  |  | 86.0 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| homelab-llamacpp-drtulu2-4b-q8-quality |  |  |  |  |  |  |  |  | 95.5 |  | 82.4 |  | 80.0 |  | 33.3 |  |  |  | 65.8 |  | 57.0 |  |  |  |  |  |  |  |  |  |
| homelab-llamacpp-gemma4-q4-quality |  |  |  |  |  |  |  |  | 97.7 |  | 94.1 |  | 89.1 |  | 50.0 |  | 60.6 |  | 78.9 |  | 72.0 |  |  |  |  |  |  |  |  |  |
| homelab-llamacpp-gptoss-q4xl-quality |  |  |  |  |  |  |  |  |  | 93.9 |  | 88.2 |  | 63.6 |  | 55.6 |  | 57.7 |  | 78.9 |  | 44.0 |  |  |  |  |  |  |  |  |
| homelab-llamacpp-mallard10-27b-bf16-quality |  |  |  |  |  |  |  |  | 97.7 |  | 88.2 |  | 81.8 |  | 38.9 |  |  |  | 78.9 |  | 65.0 |  |  |  |  |  |  |  |  |  |
| homelab-llamacpp-mallard10-27b-q8-quality |  |  |  |  |  |  |  |  | 97.7 |  | 88.2 |  | 81.8 |  | 44.4 |  |  |  | 81.6 |  | 71.0 |  |  |  |  |  |  |  |  |  |
| homelab-llamacpp-mallard10-27b-ud-q2kxl-quality |  |  |  |  |  |  |  |  | 95.5 |  | 94.1 |  | 78.2 |  | 38.9 |  |  |  | 78.9 |  | 63.0 |  |  |  |  |  |  |  |  |  |
| homelab-llamacpp-mallard10-27b-ud-q3kxl-quality |  |  |  |  |  |  |  |  | 97.7 |  | 94.1 |  | 83.6 |  | 38.9 |  |  |  | 76.3 |  | 66.0 |  |  |  |  |  |  |  |  |  |
| homelab-llamacpp-mallard10-27b-ud-q4kxl-bfcl |  |  |  |  |  |  | 85.2 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| homelab-llamacpp-mallard10-27b-ud-q4kxl-quality |  |  |  |  |  |  |  |  | 95.5 |  | 88.2 |  | 85.5 |  | 50.0 |  |  |  | 73.7 |  | 71.0 |  |  |  |  |  |  |  |  |  |
| homelab-llamacpp-mallard10-27b-ud-q6kxl-quality |  |  |  |  |  |  |  |  | 97.7 |  | 88.2 |  | 83.6 |  | 38.9 |  |  |  | 73.7 |  | 69.0 |  |  |  |  |  |  |  |  |  |
| homelab-llamacpp-mallard10-9b-bf16-quality |  |  |  |  |  |  |  |  | 94.7 |  | 70.6 |  | 83.6 |  | 38.9 |  |  |  | 71.1 |  | 63.0 |  |  |  |  |  |  |  |  |  |
| homelab-llamacpp-mallard10-9b-q8-bfcl |  |  |  |  |  |  | 89.2 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| homelab-llamacpp-mallard10-9b-q8-quality |  |  |  |  |  |  |  |  | 93.9 |  | 70.6 |  | 80.0 |  | 38.9 |  |  |  | 68.4 |  | 60.0 |  |  |  |  |  |  |  |  |  |
| homelab-llamacpp-mallard10-9b-ud-q2kxl-quality |  |  |  |  |  |  |  |  | 81.8 |  | 64.7 |  | 65.5 |  | 16.7 |  |  |  | 57.9 |  | 46.0 |  |  |  |  |  |  |  |  |  |
| homelab-llamacpp-mallard10-9b-ud-q3kxl-quality |  |  |  |  |  |  |  |  | 94.7 |  | 82.4 |  | 87.3 |  | 27.8 |  |  |  | 73.7 |  | 60.0 |  |  |  |  |  |  |  |  |  |
| homelab-llamacpp-mallard10-9b-ud-q4kxl-quality |  |  |  |  |  |  |  |  | 94.7 |  | 76.5 |  | 76.4 |  | 38.9 |  |  |  | 68.4 |  | 66.0 |  |  |  |  |  |  |  |  |  |
| homelab-llamacpp-mallard10-9b-ud-q6kxl-quality |  |  |  |  |  |  |  |  | 95.5 |  | 76.5 |  | 78.2 |  | 38.9 |  |  |  | 71.1 |  | 66.0 |  |  |  |  |  |  |  |  |  |
| homelab-llamacpp-mellum21-instruct-bf16-quality |  |  |  |  |  |  |  |  | 95.5 |  | 76.5 |  | 81.8 |  | 44.4 |  |  |  | 68.4 |  | 60.0 |  |  |  |  |  |  |  |  |  |
| homelab-llamacpp-mellum21-instruct-mxfp4-quality |  |  |  |  |  |  |  |  | 96.2 |  | 82.4 |  | 81.8 |  | 38.9 |  |  |  | 60.5 |  | 56.0 |  |  |  |  |  |  |  |  |  |
| homelab-llamacpp-mellum21-instruct-q4km-quality |  |  |  |  |  |  |  |  | 97.0 |  | 70.6 |  | 81.8 |  | 38.9 |  |  |  | 71.1 |  | 64.0 |  |  |  |  |  |  |  |  |  |
| homelab-llamacpp-mellum21-instruct-q8-bfcl |  |  |  |  |  |  | 91.8 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| homelab-llamacpp-mellum21-instruct-q8-quality |  |  |  |  |  |  |  |  | 96.2 |  | 82.4 |  | 85.5 |  | 38.9 |  |  |  | 68.4 |  | 60.0 |  |  |  |  |  |  |  |  |  |
| homelab-llamacpp-mellum21-thinking-q4km-quality |  |  |  |  |  |  |  |  |  | 96.2 |  | 88.2 |  | 87.3 |  | 61.1 |  |  |  | 78.9 |  | 71.0 |  |  |  |  |  |  |  |  |
| homelab-llamacpp-mellum21-thinking-q8-bfcl |  |  |  |  |  |  |  | 91.8 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| homelab-llamacpp-mellum21-thinking-q8-quality |  |  |  |  |  |  |  |  |  | 97.0 |  | 100.0 |  | 89.1 |  | 61.1 |  |  |  | 84.2 |  | 68.0 |  |  |  |  |  |  |  |  |
| homelab-llamacpp-opencodereasoning-nemotron-32b-q8-quality |  |  |  |  |  |  |  |  |  | 84.1 |  |  |  | 29.1 |  | 44.4 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| homelab-llamacpp-openreasoning-nemotron-32b-q8-quality |  |  |  |  |  |  |  |  |  | 95.5 |  | 88.2 |  | 29.1 |  | 38.9 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| homelab-llamacpp-qwen3-30b-q4km-quality |  |  |  |  |  |  |  |  | 95.5 |  | 94.1 |  | 87.3 |  | 38.9 |  |  |  | 86.8 |  | 65.0 |  |  |  |  |  |  |  |  |  |
| homelab-llamacpp-qwen3-8b-q8-quality |  |  |  |  |  |  |  |  | 87.1 |  | 88.2 |  | 83.6 |  | 16.7 |  | 25.1 |  | 57.9 |  | 58.0 |  |  |  |  |  |  |  |  |  |
| homelab-llamacpp-qwen35-9b-q8-quality |  |  |  |  |  |  |  |  | 94.7 |  | 64.7 |  | 83.6 |  | 38.9 |  |  |  | 71.1 |  | 68.0 |  |  |  |  |  |  |  |  |  |
| homelab-llamacpp-qwen35-9b-ud-q4kxl-quality |  |  |  |  |  |  |  |  | 96.2 |  | 64.7 |  | 83.6 |  | 44.4 |  |  |  | 71.1 |  | 58.0 |  |  |  |  |  |  |  |  |  |
| homelab-llamacpp-qwen38-27b-hermes-q8-bfcl |  |  |  |  |  |  | 88.8 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| homelab-llamacpp-qwen38-27b-hermes-q8-quality |  |  |  |  |  |  |  |  | 97.7 |  | 88.2 |  | 81.8 |  | 44.4 |  |  |  | 81.6 |  | 68.0 |  |  |  |  |  |  |  |  |  |
| homelab-llamacpp-qwen38-27b-nvfp4-quality |  |  |  |  |  |  |  |  | 97.7 |  | 94.1 |  | 81.8 |  | 38.9 |  |  |  | 78.9 |  | 75.0 |  |  |  |  |  |  |  |  |  |
| homelab-llamacpp-qwen38-27b-opencode-q8-bfcl |  |  |  |  |  |  | 88.5 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| homelab-llamacpp-qwen38-27b-opencode-q8-quality |  |  |  |  |  |  |  |  | 97.7 |  | 82.4 |  | 85.5 |  | 44.4 |  |  |  | 78.9 |  | 66.0 |  |  |  |  |  |  |  |  |  |
| homelab-llamacpp-qwen38-27b-pi-q8-bfcl |  |  |  |  |  |  | 88.8 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| homelab-llamacpp-qwen38-27b-pi-q8-quality |  |  |  |  |  |  |  |  | 97.7 |  | 88.2 |  | 85.5 |  | 33.3 |  |  |  | 81.6 |  | 67.0 |  |  |  |  |  |  |  |  |  |
| homelab-llamacpp-qwen38-27b-q4km-quality |  |  |  |  |  |  |  |  | 98.5 |  | 88.2 |  | 80.0 |  | 44.4 |  |  |  | 81.6 |  | 68.0 |  |  |  |  |  |  |  |  |  |
| homelab-llamacpp-qwen38-27b-q8-bfcl |  |  |  |  |  |  | 90.2 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| homelab-llamacpp-qwen38-27b-q8-quality |  |  |  |  |  |  |  |  | 97.7 |  | 82.4 |  | 83.6 |  | 44.4 |  |  |  | 81.6 |  | 67.0 |  |  |  |  |  |  |  |  |  |
| homelab-llamacpp-qwen38-27b-super-q8-bfcl |  |  |  |  |  |  | 88.5 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| homelab-llamacpp-qwen38-27b-super-q8-quality |  |  |  |  |  |  |  |  | 98.5 |  | 88.2 |  | 83.6 |  | 44.4 |  |  |  | 81.6 |  | 70.0 |  |  |  |  |  |  |  |  |  |
| homelab-llamacpp-qwen38-27b-think-pi-q8-quality |  |  |  |  |  |  |  |  |  | 98.5 |  | 94.1 |  | 92.7 |  | 66.7 |  |  |  | 78.9 |  | 79.0 |  |  |  |  |  |  |  |  |
| homelab-llamacpp-qwen38-flash-next-q3-bfcl |  |  |  |  |  |  | 78.2 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| homelab-llamacpp-qwen38-flash-next-q3-quality |  |  |  |  |  |  |  |  | 97.0 |  | 100.0 |  | 80.0 |  | 50.0 |  |  |  | 81.6 |  | 71.0 |  |  |  |  |  |  |  |  |  |
| homelab-llamacpp-qwen4-35b-a3b-q4km-bfcl |  |  |  |  |  |  | 80.0 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| homelab-llamacpp-qwen4-35b-a3b-q4km-quality |  |  |  |  |  |  |  |  | 97.0 |  | 94.1 |  | 76.4 |  | 38.9 |  |  |  | 76.3 |  | 74.0 |  |  |  |  |  |  |  |  |  |
| homelab-llamacpp-qwen4-35b-a3b-q8-quality |  |  |  |  |  |  |  |  | 97.0 |  | 88.2 |  | 81.8 |  | 33.3 |  |  |  | 81.6 |  | 72.0 |  |  |  |  |  |  |  |  |  |
| homelab-llamacpp-qwen4-35b-a3b-ud-iq1s-quality |  |  |  |  |  |  |  |  | 95.5 |  | 88.2 |  | 70.9 |  | 33.3 |  |  |  | 76.3 |  | 70.0 |  |  |  |  |  |  |  |  |  |
| homelab-llamacpp-qwen4-35b-a3b-ud-iq4xs-quality |  |  |  |  |  |  |  |  | 97.0 |  | 88.2 |  | 74.5 |  | 33.3 |  |  |  | 78.9 |  | 71.0 |  |  |  |  |  |  |  |  |  |
| homelab-llamacpp-qwen4-35b-a3b-ud-q2kxl-quality |  |  |  |  |  |  |  |  | 97.0 |  | 94.1 |  | 76.4 |  | 44.4 |  |  |  | 78.9 |  | 70.0 |  |  |  |  |  |  |  |  |  |
| homelab-llamacpp-qwen4-35b-a3b-ud-q3kxl-quality |  |  |  |  |  |  |  |  | 95.5 |  | 88.2 |  | 76.4 |  | 38.9 |  |  |  | 78.9 |  | 68.0 |  |  |  |  |  |  |  |  |  |
| homelab-llamacpp-qwen4-35b-a3b-ud-q4kxl-quality |  |  |  |  |  |  |  |  | 97.0 |  | 82.4 |  | 81.8 |  | 27.8 |  |  |  | 78.9 |  | 70.0 |  |  |  |  |  |  |  |  |  |
| homelab-llamacpp-qwen4-35b-a3b-ud-q6kxl-quality |  |  |  |  |  |  |  |  | 95.5 |  | 94.1 |  | 78.2 |  | 27.8 |  |  |  | 78.9 |  | 71.0 |  |  |  |  |  |  |  |  |  |
| homelab-llamacpp-qwen4-35b-a3b-ud-q8kxl-quality |  |  |  |  |  |  |  |  | 95.5 |  | 88.2 |  | 76.4 |  | 44.4 |  |  |  | 73.7 |  | 75.0 |  |  |  |  |  |  |  |  |  |
| homelab-llamacpp-step35-flash-q3-quality |  |  |  |  |  |  |  |  |  | 94.7 |  | 94.1 |  | 87.3 |  | 44.4 |  |  |  | 84.2 |  | 71.0 |  |  |  |  |  |  |  |  |
| homelab-llamacpp-xbai-o4-q8-quality |  |  |  |  |  |  |  |  |  | 96.2 |  | 100.0 |  | 81.8 |  | 50.0 |  |  |  | 76.3 |  |  |  |  |  |  |  |  |  |  |
| homelab-vllm-drtulu2-4b-bf16.quality |  |  |  |  | 100.0 |  | 84.8 |  | 92.9 |  | 79.9 |  | 81.0 |  |  |  | 41.1 |  | 64.0 |  | 62.9 |  |  |  |  |  |  |  |  |  |
| homelab-vllm-drtulu2-4b-fp8-runtime.quality |  |  |  |  | 100.0 | 100.0 | 82.8 | 92.2 | 92.2 | 88.2 | 78.0 | 89.6 | 81.9 | 34.6 |  |  | 46.3 | 22.9 | 65.3 | 70.9 | 61.7 | 73.1 |  |  |  |  |  |  |  |  |
| homelab-vllm-exaone45-33b-awq-mtp.quality |  |  |  |  |  |  | 85.2 |  | 97.0 | 95.5 | 70.6 | 94.1 | 81.8 | 78.2 | 38.9 | 61.1 |  |  | 76.3 | 73.7 | 67.0 | 72.0 |  |  |  |  |  |  |  |  |
| homelab-vllm-exaone45-33b-awq-mtp.swebench |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 0/50 | 0 | 0 | 0.00 |
| homelab-vllm-exaone45-33b-awq-mtp.vqa |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 38.0 | 46.0 | 42.2 | 65.0 |  |  |  |  |
| homelab-vllm-exaone45-33b-fp8-mtp.quality |  |  |  |  |  |  |  |  | 97.7 |  | 76.5 |  | 83.6 |  | 44.4 |  |  |  | 84.2 |  | 62.0 |  |  |  |  |  |  |  |  |  |
| homelab-vllm-gemma4-26b-a4b-nvfp4-mtp.quality |  |  |  |  | 100.0 |  | 87.5 |  | 98.5 | 90.9 | 94.1 | 94.1 | 90.9 | 67.3 | 44.4 | 16.7 | 69.1 |  | 78.9 | 78.9 | 75.0 | 31.0 |  |  |  |  |  |  |  |  |
| homelab-vllm-gemma4-26b-a4b-nvfp4-mtp.swebench |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 12/50 | 28 | 16 | 1.63 |
| homelab-vllm-gemma4-26b-a4b-nvfp4-mtp.terminalbench |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 19/89 |  |  |  |
| homelab-vllm-gemma4-26b-a4b-nvfp4-mtp.vqa |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 60.0 | 86.8 | 48.9 | 80.0 |  |  |  |  |
| homelab-vllm-gemma4-31b-fp8-mtp.quality |  |  |  |  |  |  |  |  | 97.0 |  | 94.1 |  | 90.9 |  | 66.7 |  | 74.3 |  | 78.9 |  | 75.0 |  |  |  |  |  |  |  |  |  |
| homelab-vllm-gemma4-31b-fp8-mtp.vqa |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 59.0 | 90.2 | 48.9 | 80.0 |  |  |  |  |
| homelab-vllm-gemma4-31b-nvfp4-mtp.quality |  |  |  |  | 100.0 |  | 91.8 | 92.2 | 97.0 | 97.7 | 94.1 | 100.0 | 92.7 | 94.5 | 66.7 | 55.6 | 70.3 | 64.6 | 84.2 | 81.6 | 78.0 | 76.0 |  |  |  |  |  |  |  |  |
| homelab-vllm-gemma4-31b-nvfp4-mtp.swebench |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 26/50 | 3 | 1 | 17.59 |
| homelab-vllm-gemma4-31b-nvfp4-mtp.terminalbench |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 25/89 |  |  |  |
| homelab-vllm-gemma4-31b-nvfp4-mtp.vqa |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 58.0 | 89.1 | 57.8 | 80.0 |  |  |  |  |
| homelab-vllm-gemma4-31b-qat-w4a16-mtp.quality |  |  |  |  |  |  |  |  | 95.5 |  | 94.1 |  | 90.9 |  | 66.7 |  | 69.1 |  | 84.2 |  | 79.0 |  |  |  |  |  |  |  |  |  |
| homelab-vllm-gemma4-e2b-bf16-mtp.quality |  |  |  |  |  |  |  |  | 90.2 | 90.9 | 64.7 | 82.4 | 72.7 | 81.8 | 38.9 | 50.0 | 41.1 |  | 44.7 | 71.1 | 54.0 | 56.0 |  |  |  |  |  |  |  |  |
| homelab-vllm-gemma4-e2b-bf16.quality |  |  |  |  |  |  |  |  | 90.2 |  | 64.7 |  | 78.2 |  | 38.9 |  |  |  | 50.0 |  | 47.0 |  |  |  |  |  |  |  |  |  |
| homelab-vllm-gemma4-e2b-bf16.vqa |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 67.0 | 70.7 | 26.7 | 68.0 |  |  |  |  |
| homelab-vllm-gemma4-e2b-fp8-runtime.quality |  |  |  |  |  |  |  |  | 88.6 |  | 64.7 |  | 76.4 |  | 38.9 |  | 41.7 |  | 47.4 |  | 55.0 |  |  |  |  |  |  |  |  |  |
| homelab-vllm-gemma4-e4b-bf16-mtp.quality |  |  |  |  |  |  | 87.8 |  | 93.2 | 93.2 | 76.5 | 94.1 | 85.5 | 85.5 | 38.9 | 50.0 |  |  | 60.5 | 68.4 | 59.0 | 65.0 |  |  |  |  |  |  |  |  |
| homelab-vllm-gemma4-e4b-bf16.quality |  |  |  |  |  |  |  |  | 90.9 |  | 70.6 |  | 85.5 |  | 44.4 |  |  |  | 57.9 |  | 63.0 |  |  |  |  |  |  |  |  |  |
| homelab-vllm-gemma4-e4b-bf16.vqa |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 62.0 | 75.4 | 42.2 | 71.0 |  |  |  |  |
| homelab-vllm-gemma4-e4b-fp8-runtime.quality |  |  |  |  |  |  |  |  | 93.2 |  | 76.5 |  | 83.6 |  | 44.4 |  | 50.3 |  | 60.5 |  | 61.0 |  |  |  |  |  |  |  |  |  |
| homelab-vllm-gemma4-fp8.quality |  |  |  |  |  |  |  |  | 97.0 |  | 94.1 |  | 89.1 |  | 55.6 |  | 69.1 |  | 78.9 |  | 80.0 |  |  |  |  |  |  |  |  |  |
| homelab-vllm-gptoss-120b-mxfp4.quality |  |  |  |  |  |  |  | 42.2 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| homelab-vllm-inkling2-mini-dspark.quality |  |  |  |  |  |  |  | 88.0 | 97.0 | 96.2 | 100.0 | 100.0 | 87.3 | 81.8 | 50.0 | 55.6 | 52.6 | 52.6 | 81.6 | 73.7 | 79.0 | 69.0 |  |  |  |  |  |  |  |  |
| homelab-vllm-inkling2-mini-dspark.swebench |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 27/50 | 9 | 1 | 3.88 |
| homelab-vllm-inkling2-mini-dspark.terminalbench |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 34/89 |  |  |  |
| homelab-vllm-kimi-linear-48b-a3b-awq.quality |  |  |  |  |  |  |  |  | 85.6 |  | 76.5 |  | 80.0 |  | 27.8 |  |  |  | 71.1 |  | 40.0 |  |  |  |  |  |  |  |  |  |
| homelab-vllm-llama8b-bf16.quality |  |  |  |  |  |  |  |  | 82.6 |  | 41.2 |  | 74.5 |  | 22.2 |  |  |  | 47.4 |  | 46.0 |  |  |  |  |  |  |  |  |  |
| homelab-vllm-llama8b-fp8-runtime.quality |  |  |  |  |  |  |  |  | 75.8 |  | 41.2 |  | 74.5 |  | 22.2 |  |  |  | 55.3 |  | 41.0 |  |  |  |  |  |  |  |  |  |
| homelab-vllm-llama8b-fp8.quality |  |  |  |  |  |  |  |  | 81.8 |  | 52.9 |  | 76.4 |  | 11.1 |  |  |  | 50.0 |  | 34.0 |  |  |  |  |  |  |  |  |  |
| homelab-vllm-minicpmv47-35b-a3b-int4.vqa |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 86.0 | 95.0 | 62.2 | 91.0 |  |  |  |  |
| homelab-vllm-muse-glimmer-30b-bf16-dflash.quality |  |  |  |  |  |  |  |  |  | 34.1 |  | 100.0 |  | 92.7 |  | 50.0 |  | 61.1 |  | 84.2 |  | 61.0 |  |  |  |  |  |  |  |  |
| homelab-vllm-muse-glimmer-30b-bf16-dflash.swebench |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 32/50 | 0 | 0 | 5.43 |
| homelab-vllm-muse-glimmer-30b-fp8-dflash.quality |  |  |  |  |  |  |  |  |  | 34.8 |  | 100.0 |  | 94.5 |  | 55.6 |  | 62.3 |  | 78.9 |  | 61.0 |  |  |  |  |  |  |  |  |
| homelab-vllm-muse-glimmer-30b-nvfp4-dflash.quality |  |  |  |  |  |  |  | 46.8 |  | 36.4 |  | 100.0 |  | 90.9 |  | 44.4 |  |  |  | 76.3 |  | 69.0 |  |  |  |  |  |  |  |  |
| homelab-vllm-muse-glimmer-30b-nvfp4-dflash.terminalbench |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 30/89 |  |  |  |
| homelab-vllm-nemotron3-nano-30b-a3b-nvfp4.quality |  |  |  |  |  |  |  |  | 87.9 | 93.2 | 82.4 | 82.4 | 70.9 | 83.6 | 33.3 | 61.1 |  |  | 63.2 | 73.7 | 63.0 | 69.0 |  |  |  |  |  |  |  |  |
| homelab-vllm-nemotron3-nano-30b-a3b-nvfp4.swebench |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 7/50 | 3 | 3 | 0.80 |
| homelab-vllm-nemotron3-super-120b-a12b-nvfp4-mtp.quality |  |  |  |  | 100.0 |  | 49.0 |  | 97.7 | 93.9 | 82.4 | 100.0 | 72.7 | 85.5 | 44.4 | 33.3 | 59.4 |  | 78.9 | 84.2 | 68.0 | 75.0 |  |  |  |  |  |  |  |  |
| homelab-vllm-nemotron3-super-120b-a12b-nvfp4-mtp.terminalbench |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 19/89 |  |  |  |
| homelab-vllm-nemotron35-bolt-74b-a9b-nvfp4-w4a16.quality |  |  |  |  |  |  |  |  | 93.2 | 98.5 | 82.4 | 100.0 | 89.1 | 70.9 | 33.3 | 44.4 |  |  | 71.1 | 81.6 | 66.0 | 76.0 |  |  |  |  |  |  |  |  |
| homelab-vllm-qwen3-8b-bf16.quality |  |  |  |  |  |  |  |  | 89.4 |  | 88.2 |  | 80.0 |  | 22.2 |  |  |  | 68.4 |  | 58.0 |  |  |  |  |  |  |  |  |  |
| homelab-vllm-qwen3-8b-fp8-runtime.quality |  |  |  |  |  |  |  |  | 88.6 |  | 82.4 |  | 81.8 |  | 27.8 |  | 25.7 |  | 60.5 |  | 58.0 |  |  |  |  |  |  |  |  |  |
| homelab-vllm-qwen3-8b-fp8.quality |  |  |  |  |  |  | 92.2 |  | 87.1 | 97.0 | 82.4 | 88.2 | 78.2 | 87.3 | 27.8 | 33.3 | 26.3 |  | 57.9 | 78.9 | 59.0 | 57.0 |  |  |  |  |  |  |  |  |
| homelab-vllm-qwen3-coder-30b-a3b-awq.quality |  |  |  |  |  |  | 90.0 |  | 88.6 |  | 88.2 |  | 78.2 |  | 33.3 |  |  |  | 71.1 |  | 60.0 |  |  |  |  |  |  |  |  |  |
| homelab-vllm-qwen3-coder-next-fp8.quality |  |  |  |  |  |  |  |  | 97.0 |  | 88.2 |  | 81.8 |  | 38.9 |  |  |  | 84.2 |  | 62.0 |  |  |  |  |  |  |  |  |  |
| homelab-vllm-qwen3-coder-next-nvfp4.quality |  |  |  |  | 100.0 |  | 91.2 |  | 95.5 |  | 88.2 |  | 83.6 |  | 38.9 |  | 53.7 |  | 86.8 |  | 68.0 |  |  |  |  |  |  |  |  |  |
| homelab-vllm-qwen3-coder-next-nvfp4.swebench |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 16/50 | 7 | 10 | 1.86 |
| homelab-vllm-qwen3-coder-next-nvfp4.terminalbench |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 27/89 |  |  |  |
| homelab-vllm-qwen35-9b-fp8.vqa |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 85.0 | 96.1 | 45.6 | 88.0 |  |  |  |  |
| homelab-vllm-qwen36-27b-nvfp4.quality |  |  |  |  |  |  |  |  | 98.5 | 97.0 | 94.1 | 88.2 | 87.3 | 90.9 | 22.2 | 11.1 |  |  | 76.3 | 73.7 | 71.0 | 81.0 |  |  |  |  |  |  |  |  |
| homelab-vllm-qwen36-35b-a3b-nvfp4-mtp-kvbf16.quality |  |  |  |  | 100.0 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| homelab-vllm-qwen36-35b-a3b-nvfp4-mtp-tbsmoke.terminalbench |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 3/3 |  |  |  |
| homelab-vllm-qwen36-35b-a3b-nvfp4-mtp.quality |  |  |  |  | 100.0 |  | 90.0 | 91.8 | 97.7 | 97.0 | 94.1 | 94.1 | 85.5 | 85.5 | 44.4 | 50.0 | 56.0 |  | 76.3 | 78.9 | 67.0 | 81.0 |  |  |  |  |  |  |  |  |
| homelab-vllm-qwen36-35b-a3b-nvfp4-mtp.swebench |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 20/50 | 10 | 8 | 6.15 |
| homelab-vllm-qwen36-35b-a3b-nvfp4-mtp.terminalbench |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 31/89 |  |  |  |
| homelab-vllm-qwen36-35b-a3b-nvfp4-mtp.vqa |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 86.0 | 96.5 | 46.7 | 87.0 |  |  |  |  |
| homelab-vllm-qwen38-27b-bf16-dflash2.quality |  |  |  |  |  |  |  |  | 97.7 |  | 88.2 |  | 87.3 |  | 38.9 |  |  |  | 81.6 |  | 68.0 |  |  |  |  |  |  |  |  |  |
| homelab-vllm-qwen38-27b-fp8-dflash2.quality |  |  |  |  | 100.0 |  |  |  | 97.7 |  | 82.4 |  | 83.6 |  | 38.9 |  | 56.0 |  | 78.9 |  | 68.0 |  |  |  |  |  |  |  |  |  |
| homelab-vllm-qwen38-27b-fp8-dflash2.vqa |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 85.0 | 96.6 | 68.9 | 87.0 |  |  |  |  |
| homelab-vllm-qwen38-27b-nvfp4-dflash2.quality |  |  |  |  | 100.0 |  | 88.8 | 91.0 | 97.0 | 96.2 | 88.2 | 100.0 | 81.8 | 87.3 | 33.3 | 72.2 |  | 62.3 | 78.9 | 84.2 | 69.0 | 79.0 |  |  |  |  |  |  |  |  |
| homelab-vllm-qwen38-27b-nvfp4-dflash2.swebench |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 32/50 | 1 | 1 | 6.68 |
| homelab-vllm-qwen38-27b-nvfp4-dflash2.terminalbench |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 28/89 |  |  |  |
| homelab-vllm-qwen38-27b-nvfp4-dflash2.vqa |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 86.0 | 96.4 | 60.0 | 86.0 |  |  |  |  |
| homelab-vllm-qwen4-35b-a3b-fp8-mtp.quality |  |  |  |  |  |  | 79.2 | 92.0 | 94.0 | 94.1 | 90.9 | 92.7 | 81.9 | 83.0 |  |  | 43.4 | 57.7 | 76.7 | 71.2 | 72.8 | 81.8 |  |  |  |  |  |  |  |  |
| homelab-vllm-qwen4-35b-a3b-fp8-mtp.swebench |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 42/50 | 0 | 0 | 11.04 |
| homelab-vllm-qwen4-35b-a3b-fp8-mtp.terminalbench |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 26/89 |  |  |  |
| homelab-vllm-qwen4-35b-a3b-fp8-mtp.vqa |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 80.0 | 96.7 | 38.9 | 87.0 |  |  |  |  |
| homelab-vllm-qwen4-35b-a3b-nvfp4-mtp.quality |  |  |  |  |  |  | 79.0 | 91.8 | 94.5 | 94.2 | 88.4 | 92.1 | 80.8 | 81.7 |  |  | 37.1 | 54.9 | 78.0 | 71.4 | 74.3 | 83.0 |  |  |  |  |  |  |  |  |
| homelab-vllm-qwen4-35b-a3b-nvfp4-mtp.swebench |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 42/50 | 0 | 0 | 14.90 |
| homelab-vllm-qwen4-35b-a3b-nvfp4-mtp.terminalbench |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 34/89 |  |  |  |
| homelab-vllm-qwen4-35b-a3b-nvfp4-mtp.vqa |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 82.0 | 96.9 | 44.4 | 84.0 |  |  |  |  |

## Other benchmarks

| bench | metric | mean | disk GB | mem peak GiB | power W | temp °C | energy kJ |
|---|---|---|---|---|---|---|---|
| homelab-asr-whisper | audio samples/s | 1.131 |  | 21.8 | 31.7 | 78 | 14.8 |
| homelab-comfyui-ace-step15 | generations/s (images, clips or songs) | 0.073 | 10.0 | 32.4 | 43.3 | 82 | 6.0 |
| homelab-comfyui-flux-dev-fp8 | generations/s (images, clips or songs) | 0.034 | 17.2 | 26.9 | 53.4 | 80 | 47.4 |
| homelab-comfyui-flux-schnell | generations/s (images, clips or songs) | 0.144 | 17.2 | 27.1 | 48.4 | 76 | 10.3 |
| homelab-comfyui-krea2-turbo | generations/s (images, clips or songs) | 0.070 | 18.6 | 26.4 | 51.8 | 79 | 22.3 |
| homelab-comfyui-stable-audio3-music | generations/s (images, clips or songs) | 0.317 | 12.7 | 22.7 | 49.1 | 79 | 3.3 |
| homelab-comfyui-stable-audio3-sfx | generations/s (images, clips or songs) | 2.603 | 12.7 | 16.3 | 22.3 | 58 | 0.4 |
| homelab-comfyui-wan22-5b-ti2v | generations/s (images, clips or songs) | 0.003 | 47.0 | 40.2 | 69.6 | 83 | 116.8 |
| homelab-comfyui-wan22-a14b-t2v | generations/s (images, clips or songs) | 0.001 | 47.0 | 51.6 | 73.8 | 84 | 227.1 |
| homelab-comfyui-z-image-turbo | generations/s (images, clips or songs) | 0.128 | 20.9 | 30.1 | 55.9 | 78 | 13.3 |
| homelab-llm-chat | tokens/s, prompt + generated | 680.523 |  | 36.1 | 28.9 | 77 | 4.7 |
| homelab-llm-ft-unsloth | items/s | 10934.270 | 2.5 |  |  |  | 1.0 |
| homelab-omni-flux-dev-fp8-cachedit | generations/s | 0.093 | 57.9 | 36.6 | 57.1 | 79 | 18.5 |
| homelab-omni-flux-dev-fp8 | generations/s | 0.046 | 57.9 | 36.2 | 59.1 | 80 | 38.8 |
| homelab-omni-flux-schnell-fp8 | generations/s | 0.201 | 57.9 | 36.2 | 54.5 | 77 | 8.1 |
| homelab-omni-z-image-turbo | generations/s | 0.152 | 32.9 | 32.1 | 65.0 | 81 | 12.7 |

## Failures

- `homelab-docparse-chandra-ocr2.quality`: missing-end (return code None)
- `homelab-llamacpp-gemma4-q4-vulkan-conc1`: failed (return code 1)
- `homelab-llamacpp-gemma4-q4-vulkan-conc8`: failed (return code 1)
- `homelab-llamacpp-glm53-flash-q2-bfcl`: failed (return code 1)
- `homelab-llamacpp-glm53-flash-q2-conc4`: killed-oom (return code -15)
- `homelab-llamacpp-glm53-flash-q2-quality`: killed-oom (return code -15)
- `homelab-llamacpp-gptoss-q4xl-vulkan-conc1`: failed (return code 1)
- `homelab-llamacpp-gptoss-q4xl-vulkan-conc8`: failed (return code 1)
- `homelab-llamacpp-kolibri11-iq4xs-conc1`: failed (return code 1)
- `homelab-llamacpp-kolibri11-iq4xs-conc4`: failed (return code 1)
- `homelab-llamacpp-kolibri11-iq4xs-quality`: failed (return code 1)
- `homelab-llamacpp-kolibri11-q2k-conc1`: failed (return code 1)
- `homelab-llamacpp-kolibri11-q2k-conc4`: failed (return code 1)
- `homelab-llamacpp-kolibri11-q2k-quality`: failed (return code 1)
- `homelab-llamacpp-kolibri11-q4km-bfcl`: failed (return code 1)
- `homelab-llamacpp-kolibri11-q4km-conc1`: failed (return code 1)
- `homelab-llamacpp-kolibri11-q4km-conc4`: failed (return code 1)
- `homelab-llamacpp-kolibri11-q4km-quality`: failed (return code 1)
- `homelab-llamacpp-qwen3-30b-q4km-vulkan-conc1`: failed (return code 1)
- `homelab-llamacpp-qwen3-30b-q4km-vulkan-conc8`: failed (return code 1)
- `homelab-llamacpp-qwen3-8b-q8-vulkan-conc1`: failed (return code 1)
- `homelab-llamacpp-qwen3-8b-q8-vulkan-conc8`: failed (return code 1)
- `homelab-llamacpp-raon1-mini-iq4xs-conc1`: failed (return code 1)
- `homelab-llamacpp-raon1-mini-iq4xs-conc4`: failed (return code 1)
- `homelab-llamacpp-raon1-mini-iq4xs-quality`: failed (return code 1)
- `homelab-llamacpp-raon1-mini-q4km-conc1`: failed (return code 1)
- `homelab-llamacpp-raon1-mini-q4km-conc4`: failed (return code 1)
- `homelab-llamacpp-raon1-mini-q4km-quality`: failed (return code 1)
- `homelab-llamacpp-raon1-mini-q6k-conc1`: failed (return code 1)
- `homelab-llamacpp-raon1-mini-q6k-conc4`: failed (return code 1)
- `homelab-llamacpp-raon1-mini-q6k-quality`: failed (return code 1)
- `homelab-llamacpp-raon1-mini-q8-bfcl`: failed (return code 1)
- `homelab-llamacpp-raon1-mini-q8-conc1`: failed (return code 1)
- `homelab-llamacpp-raon1-mini-q8-conc4`: failed (return code 1)
- `homelab-llamacpp-raon1-mini-q8-dflash-conc1`: failed (return code 1)
- `homelab-llamacpp-raon1-mini-q8-dflash-conc4`: failed (return code 1)
- `homelab-llamacpp-raon1-mini-q8-quality`: failed (return code 1)
- `homelab-omni-wan22-5b-ti2v`: missing-end (return code None)
- `homelab-sglang-exaone45-33b-awq.single`: missing-end (return code None)
- `homelab-sglang-gemma4-26b-a4b-nvfp4-standalone.single`: missing-end (return code None)
- `homelab-sglang-gemma4-26b-a4b-nvfp4.single`: missing-end (return code None)
- `homelab-sglang-gemma4-31b-nvfp4-standalone.single`: missing-end (return code None)
- `homelab-sglang-inkling2-mini.single`: missing-end (return code None)
- `homelab-sglang-qwen36-35b-a3b-nvfp4-mtp.single`: missing-end (return code None)
- `homelab-sglang-qwen36-35b-a3b-nvfp4.single`: missing-end (return code None)
- `homelab-sglang-qwen38-27b-nvfp4-dflash2.conc32`: killed-oom (return code -15)
- `homelab-sglang-qwen38-27b-nvfp4-dflash2.conc8`: killed-oom (return code -15)
- `homelab-vllm-drtulu2-4b-bf16.quality`: missing-end (return code None)
- `homelab-vllm-exaone45-33b-awq-mtp.swebench`: failed (return code -15)
- `homelab-vllm-gptoss-120b-mxfp4.quality`: failed (return code 1)
- `homelab-vllm-nemotron35-bolt-74b-a9b-24gb-dflash.conc32`: failed (return code 1)
- `homelab-vllm-nemotron35-bolt-74b-a9b-24gb-dflash.conc4-32k`: killed-oom (return code 1)
- `homelab-vllm-nemotron35-bolt-74b-a9b-24gb-dflash.conc8`: failed (return code 1)
- `homelab-vllm-nemotron35-bolt-74b-a9b-24gb-dflash.ctx128k`: killed-oom (return code -15)
- `homelab-vllm-nemotron35-bolt-74b-a9b-24gb-dflash.ctx256k`: killed-oom (return code -15)
- `homelab-vllm-nemotron35-bolt-74b-a9b-24gb-dflash.desc1`: killed-oom (return code 1)
- `homelab-vllm-nemotron35-bolt-74b-a9b-24gb-dflash.desc8`: failed (return code 1)
- `homelab-vllm-nemotron35-bolt-74b-a9b-24gb-dflash.fill4k`: failed (return code 1)
- `homelab-vllm-nemotron35-bolt-74b-a9b-24gb-dflash.img8`: killed-oom (return code -15)
- `homelab-vllm-nemotron35-bolt-74b-a9b-24gb-dflash.quality`: failed (return code 1)
- `homelab-vllm-nemotron35-bolt-74b-a9b-24gb-dflash.ruler`: failed (return code 1)
- `homelab-vllm-nemotron35-bolt-74b-a9b-24gb-dflash.single`: failed (return code -15)
- `homelab-vllm-nemotron35-bolt-74b-a9b-24gb-dflash.vqa`: failed (return code 1)
- `homelab-embed-embeddinggemma2`: failed (return code 1)
- memguard: MemAvailable 6.0 GiB < 6.0 GiB — killed /usr/local/cuda//bin/../nvvm/bin/cicc --c++17 --host-stub-li, /usr/local/cuda//bin/../nvvm/bin/cicc --c++17 --host-stub-li
- memguard: MemAvailable 6.0 GiB < 6.0 GiB — killed /usr/local/cuda//bin/../nvvm/bin/cicc --c++17 --host-stub-li, /usr/local/cuda//bin/../nvvm/bin/cicc --c++17 --host-stub-li
- memguard: NVIDIA driver: NVRM: nvCheckOkFailedNoLog: Check failed: Out of memory [NV_ERR_NO_MEMORY] (0x00000051) returned from _memdescAllocInternal(pMemDesc) @ mem_desc.c:1359 — killed VLLM::EngineCore, /opt/milabench/venv/homelab-serving/bin/python3 /opt/milaben
- memguard: NVIDIA driver: NVRM: nvCheckOkFailedNoLog: Check failed: Out of memory [NV_ERR_NO_MEMORY] (0x00000051) returned from _memdescAllocInternal(pMemDesc) @ mem_desc.c:1359 — killed 
- memguard: NVIDIA driver: NVRM: nvCheckOkFailedNoLog: Check failed: Out of memory [NV_ERR_NO_MEMORY] (0x00000051) returned from _memdescAllocInternal(pMemDesc) @ mem_desc.c:1359 — killed VLLM::EngineCore, /opt/milabench/venv/homelab-serving/bin/python3 /opt/milaben
- memguard: MemAvailable 5.7 GiB < 6.0 GiB — killed VLLM::EngineCore, /opt/milabench/venv/homelab-serving/bin/python3 /opt/milaben
- memguard: MemAvailable 5.7 GiB < 6.0 GiB — killed /opt/milabench/extra/llamacpp/llama.cpp-b12284/build-cuda/bi, /opt/milabench/venv/homelab-serving/bin/python3 /opt/milaben
- memguard: MemAvailable 6.0 GiB < 6.0 GiB — killed /opt/milabench/extra/llamacpp/llama.cpp-b12284/build-cuda/bi, /opt/milabench/venv/homelab-serving/bin/python3 /opt/milaben
- memguard: NVIDIA driver: NVRM: nvCheckOkFailedNoLog: Check failed: Out of memory [NV_ERR_NO_MEMORY] (0x00000051) returned from _memdescAllocInternal(pMemDesc) @ mem_desc.c:1359 — killed /opt/milabench//extra/llamacpp/llama.cpp/build-cuda/bin/llam, /opt/milabench/venv/homelab-serving/bin/python3 /opt/milaben
- memguard: NVIDIA driver: NVRM: nvCheckOkFailedNoLog: Check failed: Out of memory [NV_ERR_NO_MEMORY] (0x00000051) returned from _memdescAllocInternal(pMemDesc) @ mem_desc.c:1359 — killed /opt/milabench/venv/homelab-serving/bin/python3 /opt/milaben, /opt/milabench//extra/llamacpp/llama.cpp/build-cuda/bin/llam
- memguard: NVIDIA driver: NVRM: nvCheckOkFailedNoLog: Check failed: Out of memory [NV_ERR_NO_MEMORY] (0x00000051) returned from _memdescAllocInternal(pMemDesc) @ mem_desc.c:1359 — killed /opt/milabench/venv/homelab-serving/bin/python3 /opt/milaben, /opt/milabench//extra/llamacpp/llama.cpp/build-cuda/bin/llam
- memguard: NVIDIA driver: NVRM: nvCheckOkFailedNoLog: Check failed: Out of memory [NV_ERR_NO_MEMORY] (0x00000051) returned from _memdescAllocInternal(pMemDesc) @ mem_desc.c:1359 — killed /opt/milabench/venv/homelab-serving/bin/python3 /opt/milaben, /opt/milabench//extra/llamacpp/llama.cpp/build-cuda/bin/llam
- memguard: NVIDIA driver: NVRM: nvCheckOkFailedNoLog: Check failed: Out of memory [NV_ERR_NO_MEMORY] (0x00000051) returned from _memdescAllocInternal(pMemDesc) @ mem_desc.c:1359 — killed /opt/milabench//extra/llamacpp/llama.cpp/build-cuda/bin/llam, /opt/milabench/venv/homelab-serving/bin/python3 /opt/milaben
- memguard: memory pressure full avg10 20% > 20% — killed VLLM::EngineCore, /opt/milabench/venv/homelab-serving/bin/python3 /opt/milaben
- memguard: memory pressure full avg10 20% > 20% — killed VLLM::EngineCore, /opt/milabench/venv/homelab-serving/bin/python3 /opt/milaben
- memguard: memory pressure full avg10 20% > 20% — killed VLLM::EngineCore, /usr/bin/python3 /usr/local/bin/vllm serve thinkingmachines/
- memguard: memory pressure full avg10 23% > 20% — killed VLLM::EngineCore, /opt/milabench/venv/homelab-serving/bin/python3 /opt/milaben
- memguard: memory pressure full avg10 20% > 20% — killed VLLM::EngineCore, /opt/milabench/venv/homelab-serving/bin/python3 /opt/milaben
- memguard: memory pressure full avg10 21% > 20% — killed VLLM::EngineCore, /opt/milabench/venv/homelab-serving/bin/python3 /opt/milaben
- memguard: NVIDIA driver: NVRM: nvCheckOkFailedNoLog: Check failed: Out of memory [NV_ERR_NO_MEMORY] (0x00000051) returned from _memdescAllocInternal(pMemDesc) @ mem_desc.c:1359 — killed VLLM::EngineCore, /opt/milabench/venv/homelab-serving/bin/python3 /opt/milaben
- memguard: NVIDIA driver: NVRM: nvCheckOkFailedNoLog: Check failed: Out of memory [NV_ERR_NO_MEMORY] (0x00000051) returned from _memdescAllocInternal(pMemDesc) @ mem_desc.c:1359 — killed 
- memguard: NVIDIA driver: NVRM: nvCheckOkFailedNoLog: Check failed: Out of memory [NV_ERR_NO_MEMORY] (0x00000051) returned from _memdescAllocInternal(pMemDesc) @ mem_desc.c:1359 — killed /opt/milabench/venv/homelab-serving/bin/python3 /opt/milaben, /opt/milabench//extra/llamacpp/llama.cpp/build-cuda/bin/llam
- memguard: NVIDIA driver: NVRM: nvCheckOkFailedNoLog: Check failed: Out of memory [NV_ERR_NO_MEMORY] (0x00000051) returned from _memdescAllocInternal(pMemDesc) @ mem_desc.c:1359 — killed VLLM::StageEngineCoreProc_stage1_replica0_DP0, VLLM::StageEngineCoreProc_stage0_replica0_DP0
- memguard: MemAvailable 5.0 GiB < 6.0 GiB — killed /opt/milabench//extra/llamacpp/llama.cpp/build-cuda/bin/llam, /usr/local/bin/python3.11 /usr/local/bin/evalplus.evaluate -
- memguard: memory pressure full avg10 21% > 20% — killed VLLM::EngineCore, /usr/bin/python3 /usr/local/bin/vllm serve thinkingmachines/
- memguard: memory pressure full avg10 21% > 20% — killed VLLM::EngineCore, /opt/milabench/venv/homelab-serving/bin/python3 /opt/milaben
- memguard: memory pressure full avg10 20% > 20% — killed VLLM::EngineCore, /opt/milabench/venv/homelab-serving/bin/python3 /opt/milaben
- memguard: memory pressure full avg10 20% > 20% — killed VLLM::EngineCore, /opt/milabench/venv/homelab-serving/bin/python3 /opt/milaben
- memguard: memory pressure full avg10 22% > 20% — killed VLLM::EngineCore, /opt/milabench/venv/homelab-serving/bin/python3 /opt/milaben
- memguard: NVIDIA driver: NVRM: nvCheckOkFailedNoLog: Check failed: Out of memory [NV_ERR_NO_MEMORY] (0x00000051) returned from _memdescAllocInternal(pMemDesc) @ mem_desc.c:1359 — killed /opt/milabench/venv/homelab-serving/bin/python3 /opt/milaben, /opt/milabench//extra/llamacpp/llama.cpp/build-cuda/bin/llam
- memguard: NVIDIA driver: NVRM: nvCheckOkFailedNoLog: Check failed: Out of memory [NV_ERR_NO_MEMORY] (0x00000051) returned from _memdescAllocInternal(pMemDesc) @ mem_desc.c:1359 — killed VLLM::StageEngineCoreProc_stage1_replica0_DP0, VLLM::StageEngineCoreProc_stage0_replica0_DP0
- memguard: NVIDIA driver: NVRM: nvCheckOkFailedNoLog: Check failed: Out of memory [NV_ERR_NO_MEMORY] (0x00000051) returned from _memdescAllocInternal(pMemDesc) @ mem_desc.c:1359 — killed /opt/milabench//extra/llamacpp/llama.cpp/build-cuda/bin/llam, /opt/milabench/venv/homelab-serving/bin/python3 /opt/milaben
- memguard: memory pressure full avg10 23% > 20% — killed VLLM::EngineCore, /usr/bin/python3 /usr/local/bin/vllm serve thinkingmachines/
- memguard: MemAvailable 5.9 GiB < 6.0 GiB — killed /opt/milabench//extra/llamacpp/llama.cpp/build-cuda/bin/llam, /usr/local/bin/python3.11 /usr/local/bin/evalplus.evaluate -
- memguard: NVIDIA driver: NVRM: Xid (PCI:000f:01:00): 13, Graphics SM Warp Exception on (GPC 0, TPC 0, SM 0): Out Of Range Register — killed VLLM::EngineCore, /opt/milabench/venv/homelab-serving/bin/python3 /opt/milaben
- memguard: NVIDIA driver: NVRM: Xid (PCI:000f:01:00): 13, pid=78097, name=VLLM::EngineCor, Graphics Exception: channel 0x0000000d, Class 0000cec0, Offset 00000000, Data 00000000 — killed /opt/milabench/venv/homelab-serving/bin/python3 /opt/milaben, python /opt/work/benchdevenv/milabench/milabench/scripts/tor
- memguard: NVIDIA driver: NVRM: nvCheckOkFailedNoLog: Check failed: Out of memory [NV_ERR_NO_MEMORY] (0x00000051) returned from _memdescAllocInternal(pMemDesc) @ mem_desc.c:1359 — killed VLLM::EngineCore, /usr/bin/python3 /usr/local/bin/vllm serve Qwen/Qwen4-35B-A3
- memguard: memory pressure full avg10 21% > 20% — killed VLLM::EngineCore, python /k/lcb_gen.py --base http://127.0.0.1:36877 --model m
- memguard: NVIDIA driver: NVRM: nvCheckOkFailedNoLog: Check failed: Out of memory [NV_ERR_NO_MEMORY] (0x00000051) returned from _memdescAllocInternal(pMemDesc) @ mem_desc.c:1359 — killed sglang::scheduler, python3 -m sglang.launch_server --model-path nvidia/Qwen3.8-
