# Agentic RAG: Essential Resources

Resources specifically focused on Agentic RAG - systems where agents autonomously manage retrieval, evaluate results, and make decisions about information gathering.

## What is Agentic RAG?

Agentic RAG extends traditional RAG by giving the system agency:
- **When to retrieve**: Agent decides if retrieval is needed
- **What to retrieve**: Agent chooses search strategies and queries
- **How to use results**: Agent evaluates quality and relevance
- **Iterative refinement**: Agent re-retrieves if results are insufficient

## Table of Contents

1. [Core Agentic RAG Papers](#core-agentic-rag-papers)
2. [RAG Foundation (Context)](#rag-foundation-context)
3. [Implementation Repositories](#implementation-repositories)
4. [Technical Guides & Tutorials](#technical-guides--tutorials)
5. [Agentic Patterns for RAG](#agentic-patterns-for-rag)

---
## Document Focus

This resource list specifically targets **Agentic RAG** - retrieval systems where agents make autonomous decisions about:
- When to retrieve
- What retrieval strategy to use
- How to evaluate and refine results
- When iteration is complete

**Teaching Approach**:
1. Start with RAG fundamentals (context)
2. Understand agent patterns (ReAct as foundation)
3. Focus on papers where agents control retrieval
4. Build from simple (conditional retrieval) to complex (multi-step planning)

---

## Core Agentic RAG Papers

These papers specifically address agent-driven retrieval systems.

### Self-Reflective Retrieval

**Self-RAG: Learning to Retrieve, Generate, and Critique through Self-Reflection**
- Authors: Asai et al. (University of Washington, IBM)
- Year: 2023
- Link: https://arxiv.org/abs/2310.11511
- Key Contribution: Model decides when to retrieve and critiques its own outputs
- Implementation: https://github.com/AkariAsai/self-rag
- Why Agentic: Agent autonomously determines retrieval necessity and evaluates output quality

**Active Retrieval Augmented Generation (FLARE)**
- Authors: Jiang et al. (Google DeepMind)
- Year: 2023
- Link: https://arxiv.org/abs/2305.06983
- Key Contribution: Forward-looking active retrieval based on predicted needs
- Why Agentic: Agent anticipates future information needs and retrieves proactively

### Self-Reflective Retrieval

**Self-RAG: Learning to Retrieve, Generate, and Critique through Self-Reflection**
- Authors: Asai et al. (University of Washington, IBM)
- Year: 2023
- Link: https://arxiv.org/abs/2310.11511
- Key Contribution: Model decides when to retrieve and critiques its own outputs
- Implementation: https://github.com/AkariAsai/self-rag
- Relevance: Agent determines retrieval necessity dynamically

**Active Retrieval Augmented Generation**
- Authors: Jiang et al. (Google DeepMind)
- Year: 2023
- Link: https://arxiv.org/abs/2305.06983
- Key Contribution: FLARE - forward-looking active retrieval
- Relevance: Predictive retrieval based on what information is needed next

### Corrective RAG

**Corrective Retrieval Augmented Generation (CRAG)**
- Authors: Yan et al.
- Year: 2024
- Link: https://arxiv.org/abs/2401.15884
- Key Contribution: Evaluates retrieved documents and corrects poor retrievals
- Implementation: https://github.com/HuskyInSalt/CRAG
- Why Agentic: Agent grades retrieval quality and decides to re-retrieve, use web search, or proceed

**Adaptive-RAG: Learning to Adapt Retrieval-Augmented Large Language Models through Question Complexity**
- Authors: Jeong et al.
- Year: 2024
- Link: https://arxiv.org/abs/2403.14403
- Key Contribution: Routes queries based on complexity to different RAG strategies
- Why Agentic: Agent classifies query complexity and selects appropriate retrieval strategy

### Multi-Step Retrieval

**Chain-of-Note: Enhancing Robustness in Retrieval-Augmented Language Models**
- Authors: Yu et al. (Tencent AI Lab)
- Year: 2023
- Link: https://arxiv.org/abs/2311.09210
- Key Contribution: Sequential note-taking about retrieved documents
- Why Agentic: Agent iteratively builds understanding through structured analysis of retrieved content

**Interleaving Retrieval with Chain-of-Thought Reasoning**
- Authors: Trivedi et al.
- Year: 2023
- Link: https://arxiv.org/abs/2212.10509
- Key Contribution: IRCoT - retrieval triggered by reasoning steps
- Why Agentic: Agent determines when additional context is needed during multi-step reasoning

---

## RAG Foundation (Context)

Brief background on RAG and agent patterns that enable Agentic RAG.

**Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks**
- Authors: Lewis et al. (Meta AI), 2020
- Link: https://arxiv.org/abs/2005.11401
- Context: Original RAG architecture - fixed retrieval before generation

**ReAct: Synergizing Reasoning and Acting in Language Models**
- Authors: Yao et al. (Princeton, Google), 2022
- Link: https://arxiv.org/abs/2210.03629
- Context: Interleaving reasoning with actions - foundation for agent-driven retrieval decisions

---

## Implementation Repositories

### Agentic RAG Implementations

**LangGraph - Agentic RAG Examples**
- Link: https://github.com/langchain-ai/langgraph/tree/main/examples
- Examples:
  - `adaptive-rag/` - Query complexity routing
  - `self-rag/` - Self-reflective retrieval
  - `crag/` - Corrective RAG with grading
- Focus: Production-ready agentic RAG patterns

**LlamaIndex - Agent Query Engines**
- Link: https://github.com/run-llama/llama_index
- Paths: `docs/examples/agent/`, `docs/examples/query_engine/`
- Highlights: Sub-question decomposition, multi-document agents, reasoning loops

---

## Implementation Repositories

### Reference Implementations

**LlamaIndex - Agentic RAG Examples**
- Link: https://github.com/run-llama/llama_index
- Relevant Paths:
  - `docs/examples/agent/`
  - `docs/examples/query_engine/`
- Highlights: OpenAI agent, ReAct agent, Sub-question query engine

### Research Implementations

**Self-RAG Official**
- Link: https://github.com/AkariAsai/self-rag
- What: Agent decides when to retrieve and critiques outputs
- Note: Research code - shows concepts, not production-ready

**CRAG Official**
- Link: https://github.com/HuskyInSalt/CRAG
- What: Document quality grading and corrective retrieval
- Components: Relevance grader, query rewriter, web fallback

### Production Examples

**Anthropic Cookbook - Contextual RAG**
- Link: https://github.com/anthropics/anthropic-cookbook
- Relevant: Contextual retrieval examples with tool use
- What: Agent-driven citation, source tracking, multi-source synthesis

---

## Technical Guides & Tutorials

### Agentic RAG Tutorials

**LlamaIndex - Agentic RAG Guide**
- Link: https://docs.llamaindex.ai/en/stable/understanding/agent/
- Focus: Query engines vs agents, when to use agentic patterns
- Topics: Sub-question decomposition, multi-document reasoning

**LangGraph - Agentic RAG Tutorial**
- Link: https://langchain-ai.github.io/langgraph/tutorials/rag/
- Examples: Adaptive RAG, Corrective RAG, Self-RAG
- Focus: State machines for complex retrieval workflows

**Anthropic - Contextual Retrieval**
- Link: https://www.anthropic.com/engineering/contextual-retrieval
- Focus: Using Claude to enhance chunks with context
- Pattern: Agent adds context before embedding

**OpenAI - Building Agents**
- Link: https://developers.openai.com/tracks/building-agents
- Focus: Using OpenAI to build agents and RAG 


### Framework Documentation

**LlamaIndex Query Engines**
- Link: https://docs.llamaindex.ai/en/stable/module_guides/deploying/query_engine/
- Relevant: Router query engine, Sub-question engine
- Agentic Component: Dynamic routing, question decomposition

**LangChain Self-Query Retriever**
- Link: https://python.langchain.com/docs/modules/data_connection/retrievers/self_query/
- What: Agent constructs structured queries from natural language
- Use Case: Metadata filtering, semantic + structured search

---

## Learning Path for Agentic RAG

### Stage 1: Understand Static RAG
1. Read original RAG paper (Lewis et al.) - baseline
2. Build basic RAG: embed → retrieve → generate
3. Understand limitations: when does static RAG fail?

### Stage 2: Add Agency
1. **Paper**: Self-RAG - when should we retrieve?
2. **Implement**: Retrieval decision logic (always vs conditional)
3. **Paper**: CRAG - what if retrieval quality is poor?
4. **Implement**: Quality grading and fallback strategies

### Stage 3: Multi-Step Patterns
1. **Paper**: FLARE - anticipate future information needs
2. **Implement**: Iterative retrieval loops
3. **Paper**: Chain-of-Note - structured reasoning over documents
4. **Implement**: Note-taking and synthesis patterns

### Stage 4: Routing and Optimization
1. **Paper**: Adaptive-RAG - match strategy to query type
2. **Implement**: Query classification and strategy routing
3. **Optimize**: Balance quality, cost, and latency

---

## Key Agentic RAG Concepts

### What Makes RAG "Agentic"?

**Static RAG** (traditional):
```
Query → Retrieve (always) → Generate
```

**Agentic RAG**:
```
Query → Assess need → Route to strategy → Retrieve → Grade quality
     → If insufficient: Re-retrieve/Refine
     → If sufficient: Generate with sources
```

### Core Capabilities

1. **Decision Making**
   - Should I retrieve? (Self-RAG)
   - Which retrieval method? (Adaptive-RAG)
   - Is quality good enough? (CRAG)

2. **Iterative Refinement**
   - Retrieve → Analyze gaps → Retrieve more
   - Continue until information is sufficient
   - Example: FLARE, Chain-of-Note

3. **Strategy Selection**
   - Simple queries: Direct retrieval
   - Complex queries: Decompose + multi-retrieval
   - Ambiguous queries: Web search fallback

### Evaluation for Agentic RAG

**Traditional RAG Metrics**:
- Retrieval precision/recall
- Answer accuracy

**Additional Agentic Metrics**:
- Retrieval decision accuracy (when to retrieve)
- Strategy selection accuracy (which method)
- Iteration efficiency (converge to answer quickly)
- Quality assessment accuracy (grade retrieved docs correctly)

---

## Additional Resources

### Surveys and Taxonomies

**Retrieval-Augmented Generation for Large Language Models: A Survey**
- Link: https://arxiv.org/abs/2312.10997
- Year: 2023
- Scope: Comprehensive overview of RAG landscape

### Benchmarks

**RGB: Retrieval-Augmented Generation Benchmark**
- Coverage: Standard evaluation datasets for RAG systems

**KILT: A Benchmark for Knowledge Intensive Language Tasks**
- Link: https://arxiv.org/abs/2009.02252
- Relevance: Evaluation framework for knowledge-grounded generation

---