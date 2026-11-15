# 기술 의존관계 지도 초안

> JSON에서 생성. 데이터 0.8.1; 기준일 2026-11-16 (Asia/Seoul). 직접 편집하지 않는다.

총 352개 관계를 JSON/CSV에 보존한다. 아래는 읽기 쉬운 부분 그래프다. 모두 설계 제안이며 Stanford 공식 선수과목 관계가 아니다.

JSON의 `requires`는 의존 기술 → 필요한 기술이다. 그림은 학습 흐름을 위해 **필요한 기술 → 의존 기술**로 뒤집고 `required knowledge`로 표기한다. 동일한 relation 이름을 반대 방향으로 사용하지 않는다.

## API 기반 agent 구현 경로

```mermaid
flowchart LR
  tech_agent_evaluation["Agent Evaluation"]
  tech_agent_harness["Agent Harness"]
  tech_agent_memory["Agent Memory"]
  tech_agent_state["Agent State"]
  tech_algorithms["Algorithms & Data Structures"]
  tech_architecture["Software Architecture & Design"]
  tech_data_storage["Data Storage & Modeling"]
  tech_evaluation_methodology["Evaluation Methodology"]
  tech_information_retrieval["Information Retrieval"]
  tech_llm_api["LLM API Integration"]
  tech_probability["Probability"]
  tech_programming["Programming & Python"]
  tech_rag["Retrieval-Augmented Generation"]
  tech_state_storage["State, Storage & Transactions"]
  tech_statistics["Statistics & Inference"]
  tech_tool_use["Tool Use & Function Calling"]
  tech_probability -->|required knowledge| tech_statistics
  tech_programming -->|required knowledge| tech_architecture
  tech_programming -->|required knowledge| tech_state_storage
  tech_algorithms -->|required knowledge| tech_information_retrieval
  tech_programming -->|required knowledge| tech_llm_api
  tech_architecture -->|required knowledge| tech_llm_api
  tech_llm_api -->|required knowledge| tech_rag
  tech_information_retrieval -->|required knowledge| tech_rag
  tech_llm_api -->|required knowledge| tech_tool_use
  tech_architecture -->|required knowledge| tech_tool_use
  tech_state_storage -->|required knowledge| tech_agent_state
  tech_tool_use -->|required knowledge| tech_agent_harness
  tech_agent_state -->|required knowledge| tech_agent_harness
  tech_agent_state -->|required knowledge| tech_agent_memory
  tech_information_retrieval -->|required knowledge| tech_agent_memory
  tech_data_storage -->|required knowledge| tech_agent_memory
  tech_statistics -->|required knowledge| tech_evaluation_methodology
  tech_evaluation_methodology -->|required knowledge| tech_agent_evaluation
  tech_agent_state -->|required knowledge| tech_agent_evaluation
```

이 부분 그래프에 모델 사전훈련 구현은 필수로 포함되지 않는다. F2와 평가를 작업 초기부터 함께 적용한다.

## 모델 개발과 시스템 최적화 경로

```mermaid
flowchart LR
  tech_algorithms["Algorithms & Data Structures"]
  tech_architecture["Software Architecture & Design"]
  tech_calculus["Multivariable Calculus"]
  tech_data_collection["Data Collection & Processing"]
  tech_data_pipelines["Data Engineering & Pipelines"]
  tech_deep_learning["Deep Learning Practice"]
  tech_distributed_systems["Distributed Systems"]
  tech_distributed_training["Distributed Training Systems"]
  tech_gpu_computing["GPU & Parallel Computing"]
  tech_gpu_kernels["GPU Kernels"]
  tech_linear_algebra["Linear Algebra"]
  tech_machine_learning["Machine Learning Fundamentals"]
  tech_neural_networks["Neural Networks & Backpropagation"]
  tech_optimization["Optimization"]
  tech_pretraining["Pretraining"]
  tech_probability["Probability"]
  tech_programming["Programming & Python"]
  tech_state_storage["State, Storage & Transactions"]
  tech_statistics["Statistics & Inference"]
  tech_tokenization["Tokenization"]
  tech_training_optimization["Training Optimization"]
  tech_transformers["Transformers & Attention"]
  tech_triton["Triton Programming"]
  tech_calculus -->|required knowledge| tech_optimization
  tech_linear_algebra -->|required knowledge| tech_optimization
  tech_probability -->|required knowledge| tech_statistics
  tech_statistics -->|required knowledge| tech_machine_learning
  tech_optimization -->|required knowledge| tech_machine_learning
  tech_calculus -->|required knowledge| tech_neural_networks
  tech_linear_algebra -->|required knowledge| tech_neural_networks
  tech_neural_networks -->|required knowledge| tech_deep_learning
  tech_machine_learning -->|required knowledge| tech_deep_learning
  tech_programming -->|required knowledge| tech_architecture
  tech_programming -->|required knowledge| tech_state_storage
  tech_data_collection -->|required knowledge| tech_data_pipelines
  tech_programming -->|required knowledge| tech_data_pipelines
  tech_programming -->|required knowledge| tech_tokenization
  tech_algorithms -->|required knowledge| tech_tokenization
  tech_neural_networks -->|required knowledge| tech_transformers
  tech_linear_algebra -->|required knowledge| tech_transformers
  tech_optimization -->|required knowledge| tech_training_optimization
  tech_deep_learning -->|required knowledge| tech_training_optimization
  tech_transformers -->|required knowledge| tech_pretraining
  tech_training_optimization -->|required knowledge| tech_pretraining
  tech_data_pipelines -->|required knowledge| tech_pretraining
  tech_tokenization -->|required knowledge| tech_pretraining
  tech_programming -->|required knowledge| tech_gpu_computing
  tech_gpu_computing -->|required knowledge| tech_distributed_training
  tech_distributed_systems -->|required knowledge| tech_distributed_training
  tech_deep_learning -->|required knowledge| tech_distributed_training
  tech_architecture -->|required knowledge| tech_distributed_systems
  tech_state_storage -->|required knowledge| tech_distributed_systems
  tech_gpu_computing -->|required knowledge| tech_gpu_kernels
  tech_gpu_kernels -->|required knowledge| tech_triton
```

## 학습 권장과 피드백은 별도 관계

| 관계 | 출발 | 도착 | 의미 |
| --- | --- | --- | --- |
| recommended_before | Programming & Python | Agent-Assisted Coding | 학습 설계상 권장 순서이며 등록 제한이나 기술 필수 조건을 뜻하지 않는다. |
| recommended_before | LLM Fundamentals | LLM API Integration | 학습 설계상 권장 순서이며 등록 제한이나 기술 필수 조건을 뜻하지 않는다. |
| recommended_before | Requirements Engineering | AI Product Engineering & Prototyping | 학습 설계상 권장 순서이며 등록 제한이나 기술 필수 조건을 뜻하지 않는다. |
| recommended_before | Testing & Verification | Coding Agent Engineering | 학습 설계상 권장 순서이며 등록 제한이나 기술 필수 조건을 뜻하지 않는다. |
| recommended_before | Model Evaluation | Agent Evaluation | 학습 설계상 권장 순서이며 등록 제한이나 기술 필수 조건을 뜻하지 않는다. |
| recommended_before | Problem Definition | AI Product Design | 학습 설계상 권장 순서이며 등록 제한이나 기술 필수 조건을 뜻하지 않는다. |
| recommended_before | Data Quality | Pretraining | 학습 설계상 권장 순서이며 등록 제한이나 기술 필수 조건을 뜻하지 않는다. |
| improves | Error Analysis | Data Curation & Filtering | 실행과 평가 결과가 개선으로 돌아오는 관계. 순환이 허용된다. |
| improves | Error Analysis | Prompt & Context Engineering | 실행과 평가 결과가 개선으로 돌아오는 관계. 순환이 허용된다. |
| improves | Product Evaluation | Problem Definition | 실행과 평가 결과가 개선으로 돌아오는 관계. 순환이 허용된다. |
| improves | Agent Evaluation | Agent Harness | 실행과 평가 결과가 개선으로 돌아오는 관계. 순환이 허용된다. |
