# Ad Variant Evolution Engine 🚀

An end-to-end synthetic asset generation pipeline designed to solve creative production scaling constraints using structured LLM outputs and evolutionary performance feedback metrics.

## 📊 System Architecture & Data Flow

```mermaid
graph TD
    A[Input Creative Ad Brief] --> B(src/generator.py: Structured LLM Layer)
    B --> C{100+ Asset Variations Generated}
    C --> D(src/evaluator.py: Performance Feedback Loop)
    D --> E[Simulated Marketing Signals: CTR / CVR]
    E --> F[Output Analytics Layer: Evolved High-Performing Patterns]