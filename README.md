# BioComply360 – Agents Module

This directory contains the core agents responsible for document ingestion, compliance checking, gap detection, and report generation within the BioComply360 platform. These agents work together to automate the analysis of compliance documents and generate actionable insights.

## 📁 Contents

| File | Description |
|------|-------------|
| `compliance_checker.py` | Evaluates documents against compliance standards. |
| `document_ingestor.py` | Handles ingestion and preprocessing of input documents. |
| `embedder.py` | Embeds document content for semantic analysis. |
| `gap_detector.py` | Identifies gaps between current practices and compliance requirements. |
| `iso_ingestor.py` | Specialized ingestor for ISO standard documents. |
| `iso_sources.py` | Provides source references for ISO standards. |
| `mitigation_planner.py` | Suggests mitigation strategies for detected compliance gaps. |
| `report_generator.py` | Compiles findings into structured compliance reports. |

## 🚀 Getting Started

To use these agents, ensure you have the necessary dependencies installed and integrate them into the main BioComply360 pipeline.

```bash
# Example: Running the compliance checker
python agents/compliance_checker.py
