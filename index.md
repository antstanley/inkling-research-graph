---
okf_version: "0.2"
---

# Inkling research graph

Start with the two seed documents to trace the engine, its cartridge experiments and their research references. The crawl is in progress.

![Links among summarized works in the seed and academic bibliographies](graph/overview.svg)

Arrows connect sources to referenced works or documents they contain. The diagram shows recorded relationships with summaries at both ends. The [edge list](graph/citations.tsv) includes external targets and unresolved citations from the [paper bibliographies](notes/papers/frontier.md).

## Research article

- [Pre-processed KV cartridges & sparse paging](notes/article/inkling-ikv.md)

## Repository documents

- [inkling-ikv controlled benchmark matrix](notes/github/benchmark-matrix.md)
- [erisinky](notes/github/erisinky.md)
- [Shadow IKV serving design](notes/github/harness-design.md)
- [inkling-ikv](notes/github/inkling-ikv.md)
- [inkling-ikv research notes and prior art](notes/github/research-notes.md)
- [erisinky technical report](notes/github/technical-report.md)

## Serving and cache reuse

- [Autellix: An Efficient Serving Engine for LLM Agents as General Programs](notes/papers/autellix.md)
- [CacheBlend: Fast Large Language Model Serving for RAG with Cached Knowledge Fusion](notes/papers/cacheblend.md)
- [Cost-Efficient Large Language Model Serving for Multi-turn Conversations with CachedAttention](notes/papers/cachedattention.md)
- [CacheGen: KV Cache Compression and Streaming for Fast Large Language Model Serving](notes/papers/cachegen.md)
- [DroidSpeak: KV Cache Sharing for Cross-LLM Communication and Multi-LLM Serving](notes/papers/droidspeak.md)
- [EPIC: Efficient Position-Independent Caching for Serving Large Language Models](notes/papers/epic.md)
- [KVComm: Online Cross-context KV-cache Communication for Efficient LLM-based Multi-agent Systems](notes/papers/kvcomm.md)
- [KVLink: Accelerating Large Language Models via Efficient KV Cache Reuse](notes/papers/kvlink.md)
- [LMCache: An Efficient KV Cache Layer for Enterprise-Scale LLM Inference](notes/papers/lmcache.md)
- [LRAgent: Efficient KV Cache Sharing for Multi-LoRA LLM Agents](notes/papers/lragent.md)
- [Mooncake: A KVCache-centric Disaggregated Architecture for LLM Serving](notes/papers/mooncake.md)
- [Efficient Memory Management for Large Language Model Serving with PagedAttention](notes/papers/pagedattention.md)
- [Prompt Cache: Modular Attention Reuse for Low-Latency Inference](notes/papers/prompt-cache.md)
- [Taming Throughput-Latency Tradeoff in LLM Inference with Sarathi-Serve](notes/papers/sarathi-serve.md)
- [ScaleSim: Serving Large-Scale Multi-Agent Simulation with Invocation Distance-Based Memory Management](notes/papers/scalesim.md)
- [SGLang: Efficient Execution of Structured Language Model Programs](notes/papers/sglang.md)
- [TokenCake: A KV-Cache-centric Serving Framework for LLM-based Multi-Agent Applications](notes/papers/tokencake.md)
- [TokenDance: Scaling Multi-Agent LLM Serving via Collective KV Cache Sharing](notes/papers/tokendance.md)

## Cache quantization

- [KIVI: A Tuning-Free Asymmetric 2bit Quantization for KV Cache](notes/quantization/kivi.md)
- [KVQuant: Towards 10 Million Context Length LLM Inference with KV Cache Quantization](notes/quantization/kvquant.md)
- [PolarQuant: Quantizing KV Caches with Polar Transformation](notes/quantization/polarquant.md)
- [QJL: 1-Bit Quantized JL Transform for KV Cache Quantization with Zero Overhead](notes/quantization/qjl.md)
- [QuaRot: Outlier-Free 4-Bit Inference in Rotated LLMs](notes/quantization/quarot.md)
- [SpinQuant: LLM Quantization with Learned Rotations](notes/quantization/spinquant.md)
- [TurboQuant: Online Vector Quantization with Near-optimal Distortion Rate](notes/quantization/turboquant.md)

## Further reading

- [Hierarchical Graph Representation Learning with Differentiable Pooling](notes/expanded/W2811124557.md)
- [Language Models are Few-Shot Learners](notes/expanded/W3030163527.md)
- [Measuring Massive MultitaskLanguage Understanding](notes/expanded/W3083410900.md)
- [Rethinking pooling in graph neural networks](notes/expanded/W3094309150.md)
- [Measuring Mathematical Problem Solving With theMATH Dataset](notes/expanded/W3134642945.md)
- [The Lipschitz Constant of Self-Attention](notes/expanded/W3169537799.md)
- [Evaluating Large Language Models Trained on Code](notes/expanded/W3177813494.md)
- [FlexGen: High-Throughput Generative Inference of Large Language Models with a Single GPU](notes/expanded/W4324297016.md)
- [GPT-4 Technical Report](notes/expanded/W4327810158.md)
- [Voyager: An Open-Ended Embodied Agentwith Large Language Models](notes/expanded/W4378505261.md)
- [ToolLLM: Facilitating Large Language Models to Master 16000+ Real-world APIs](notes/expanded/W4385474529.md)
- [MetaGPT: Meta Programming for a Multi-Agent Collaborative Framework](notes/expanded/W4385963839.md)
- [AutoGen: Enabling Next-Gen LLM Applications via Multi-Agent Conversation](notes/expanded/W4385965642.md)
- [Model Tells You What to Discard: Adaptive KV Cache Compression for LLMs](notes/expanded/W4387355950.md)
- [LLM Augmented Hierarchical Agents](notes/expanded/W4388585638.md)
- [Fast Inference of Mixture-of-Experts Language Models with Offloading](notes/expanded/W4390438324.md)
- [MoE-Infinity: Efficient MoE Inference on Personal Machines with Sparsity-Aware Expert Cache](notes/expanded/W4391272939.md)
- [GPTSwarm: Language Agents as Optimizable Graphs](notes/expanded/W4392270477.md)
- [Prepacking: A Simple Method for Fast Prefilling and Increased Throughput in Large Language Models](notes/expanded/W4394866620.md)
- [DeepSeek-V2: A Strong, Economical, and Efficient Mixture-of-Experts Language Model](notes/expanded/W4396815229.md)
- [Parrot: Efficient Serving of LLM-based Applications with Semantic Variable](notes/expanded/W4399252473.md)
- [Conveyor: Efficient Tool-aware LLM Serving with Tool Partial Execution](notes/expanded/W4399354023.md)
- [InfiniGen: Efficient Generative Inference of Large Language Models with Dynamic KV Cache Management](notes/expanded/W4400222625.md)
- [Teola: Towards End-to-End Optimization of LLM-based Applications](notes/expanded/W4400267284.md)
- [The Llama 3 Herd of Models](notes/expanded/W4401306886.md)
- [FlashInfer: Efficient and Customizable Attention Engine for LLM Inference Serving](notes/expanded/W4406032994.md)

## Web documents

- [AIME 2022–2025 dataset listing](notes/web/aime-22-25.md)
- [Claude sign-in and product page](notes/web/anthropic-claude.md)
- [Anthropic Research announcement](notes/web/anthropic-research.md)
- [Amazon CodeWhisperer reference](notes/web/aws-codewhisperer.md)
- [Amazon EC2 P4 instances](notes/web/aws-ec2-p4.md)
- [Amazon EC2 pricing](notes/web/aws-ec2-pricing.md)
- [Amazon S3 pricing](notes/web/aws-s3-pricing.md)
- [Amazon Bedrock pricing](notes/web/bedrock-pricing.md)
- [Amazon Bedrock overview](notes/web/bedrock.md)
- [Character.AI home page](notes/web/character-ai.md)
- [Cohere Command A](notes/web/command-a.md)
- [Gemini context caching](notes/web/gemini-caching.md)
- [Gemini 1.5 introduction](notes/web/gemini-fifteen.md)
- [ggml tensor library](notes/web/ggml.md)
- [GGUF format specification](notes/web/gguf.md)
- [Google Custom Search JSON API](notes/web/google-custom-search.md)
- [Thinking Machines Inkling 2 Mini announcement](notes/web/inkling-announcement.md)
- [NVIDIA Dynamo Inkling 2 Mini recipe](notes/web/inkling-dynamo.md)
- [Miles Inkling 2 Mini recipe](notes/web/inkling-miles.md)
- [Inkling 2 Mini model card](notes/web/inkling-model-card.md)
- [NeMo AutoModel Inkling 2 Mini support](notes/web/inkling-nemo.md)
- [Inkling 2 Mini on Ollama](notes/web/inkling-ollama.md)
- [SGLang Inkling 2 Mini recipe](notes/web/inkling-sglang.md)
- [SkyRL Inkling 2 support](notes/web/inkling-skyrl.md)
- [Unsloth Inkling 2 documentation index](notes/web/inkling-unsloth.md)
- [vLLM Inkling 2 Mini recipe](notes/web/inkling-vllm.md)
- [Inkling 2 Mini weight repository](notes/web/inkling-weights.md)
- [Meta Llama 4](notes/web/llama-4.md)
- [llama.cpp model catalog](notes/web/llama-cpp-models.md)
- [llama.cpp](notes/web/llama-cpp.md)
- [Meta Llama model repository](notes/web/llama-models.md)
- [Meta Llama 4 model card](notes/web/llama4-card.md)
- [Meta Llama 3.2 release](notes/web/meta-llama-3-2.md)
- [Moltbook home page](notes/web/moltbook.md)
- [NVIDIA Collective Communications Library](notes/web/nccl.md)
- [NVIDIA matrix multiplication background](notes/web/nvidia-matmul.md)
- [NVIDIA Triton model configuration](notes/web/nvidia-triton-model-config.md)
- [OpenClaw project](notes/web/openclaw.md)
- [SmolLM3-3B model card](notes/web/smollm3-checkpoint.md)
- [SmolLM3-3B checkpoint configuration](notes/web/smollm3-config.md)
- [SmolLM3 Transformers documentation](notes/web/smollm3.md)
- [Tinker Cookbook repository](notes/web/tinker-cookbook.md)
- [Thinking Machines renderers package](notes/web/tml-renderers.md)
- [NVIDIA Dynamo-Triton](notes/web/triton.md)
- [Unsloth Inkling 2 Mini local inference](notes/web/unsloth-mini-local.md)
- [Unsloth Inkling 2 Mini fine-tuning](notes/web/unsloth-mini-training.md)
- [Unsloth vision fine-tuning](notes/web/unsloth-vision.md)
