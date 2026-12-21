
# GBM Vision-RAG-LLM
### An Integrated AI Pipeline for Glioblastoma MRI Segmentation and Clinical Report Generation

An AI-powered medical imaging application integrating **Deep Learning, Retrieval-Augmented Generation (RAG), and Large Language Models (LLMs)** to support the analysis of Glioblastoma (GBM) MRI scans and the generation of structured clinical reports.

The system combines automated tumour segmentation with clinical information retrieval and language-model-based report generation in a unified web application.

---

## Overview

Glioblastoma (GBM) is an aggressive form of brain tumour that requires detailed analysis of medical imaging and clinical information.

This project explores an integrated approach to GBM analysis through three interconnected components:

- **Medical Image Segmentation:** Identifies and visualises tumour regions from multi-modal brain MRI scans using Swin UNETR.
- **Clinical Information Retrieval:** Retrieves relevant clinical information from the Chinese Glioma Genome Atlas (CGGA) using semantic embeddings and FAISS similarity search.
- **Clinical Report Generation:** Uses the Qwen language model to generate a structured report based on segmentation results and retrieved clinical context.

The complete workflow is accessible through a NiceGUI-based web interface.

## Key Features

- Multi-modal MRI input processing.
- Deep learning-based tumour segmentation using Swin UNETR.
- Visualisation of MRI images and segmentation overlays.
- Semantic clinical information retrieval using BGE embeddings.
- Efficient similarity search using FAISS.
- Context-aware report generation using Qwen.
- Integrated web interface for running the analysis pipeline.

## System Architecture

```mermaid
flowchart TB
    A(["MRI SCAN INPUT<br/>FLAIR · T1 · T1CE · T2"])

    subgraph UI["USER INTERFACE"]
        B["NiceGUI Web Application"]
        C["Upload MRI Scans"]
        B --> C
    end

    subgraph VISION["01 · VISION MODULE"]
        D["MRI Preprocessing"]
        E["Swin UNETR<br/>Deep Learning Segmentation"]
        F["Tumour Segmentation<br/>& Visual Overlay"]
        D --> E --> F
    end

    subgraph RAG["02 · RAG MODULE"]
        G["CGGA Clinical Dataset<br/>mRNAseq 693 · mRNAseq 325"]
        H["BGE Embedding Model"]
        I[("FAISS Vector Index")]
        J["Similarity Search<br/>Relevant Clinical Context"]
        G --> H
        H --> I
        I --> J
    end

    subgraph LLM["03 · LLM MODULE"]
        K["Combine Segmentation Results<br/>+ Retrieved Clinical Context"]
        L["Qwen Language Model"]
        M["Structured Clinical Report"]
        K --> L --> M
    end

    subgraph OUTPUT["FINAL OUTPUT"]
        N["MRI Visualisations"]
        O["Segmentation Overlay"]
        P["AI-Generated Clinical Report"]
    end

    A --> C
    C --> D
    F --> K
    J --> K
    F --> N
    F --> O
    M --> P

    N --> Q(["Results Displayed in NiceGUI"])
    O --> Q
    P --> Q
```

## Modules

### 1. Vision Module – MRI Segmentation

**Model:** Swin UNETR  
**Framework:** PyTorch and MONAI

The Vision Module processes four MRI modalities:

- FLAIR
- T1
- T1CE
- T2

A pretrained Swin UNETR model is used to perform tumour segmentation. The module processes uploaded MRI volumes and produces segmentation outputs, which are used to generate visual overlays for inspection.

### 2. RAG Module – Clinical Information Retrieval

**Components:** BGE Embeddings and FAISS

The RAG Module connects the segmentation workflow with clinical information from the CGGA dataset.

Its main operations include:

1. Loading clinical documents and metadata.
2. Generating semantic embeddings using BGE.
3. Performing similarity-based retrieval using FAISS.
4. Returning relevant clinical information for the report-generation stage.

### 3. LLM Module – Clinical Report Generation

**Model:** Qwen

The LLM Module combines information from the Vision and RAG modules to generate a structured clinical report.

The report-generation process uses segmentation results and retrieved clinical context as input to the Qwen model.

## Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Deep Learning | PyTorch |
| Medical Imaging | MONAI |
| Segmentation Architecture | Swin UNETR |
| Embedding Model | BGE |
| Vector Similarity Search | FAISS |
| Language Model | Qwen |
| Web Application | NiceGUI |
| Numerical Processing | NumPy, SciPy |
| Data Processing | Pandas |
| Visualisation | Matplotlib |

## Repository Structure

```text
GBM_vision_rag_llm/
│
├── comp1/
│   └── inference.py
│
├── comp2/
│   └── rag.py
│
├── comp3/
│   └── llm.py
│
├── models/
│   └── Model checkpoints
│
├── uploads/
│   └── Uploaded MRI scans
│
├── app.py
├── ui.py
├── requirements.txt
├── .gitignore
└── README.md
```

*The structure highlights the main application modules and files. Additional supporting files and resources may be present.*

## Installation and Setup

### Prerequisites

- Python 3.12
- NVIDIA GPU with compatible CUDA support (recommended for GPU inference)
- Git
- Required datasets and pretrained model checkpoints

### 1. Clone the Repository

```bash
git clone https://github.com/ChickenSwab/GBM_vision_rag_llm.git
cd GBM_vision_rag_llm
```

### 2. Create a Virtual Environment

```bash
python3.12 -m venv myenv
source myenv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

For GPU acceleration, install a PyTorch build compatible with your CUDA environment.

Refer to the official installation instructions:

https://pytorch.org/get-started/locally/

### 4. Configure Datasets and Model Checkpoints

The project requires external datasets and pretrained model resources that are not included in the repository.

**CGGA Clinical Datasets**

Download the following datasets from the official CGGA website:

https://www.cgga.org.cn/download.jsp

Required resources:

- `mRNAseq_693`
- `mRNAseq_325`

**Swin UNETR Checkpoint**

The Vision Module uses a pretrained `.pth` checkpoint from the following implementation:

https://github.com/reddydravya/BraTs_SWIN-Unetr

> Note: The referenced repository documentation may require updates to work with the current project environment.

**BGE and Qwen Models**

The RAG and LLM modules load their respective pretrained models when the application runs. Ensure that the required model access and download dependencies are available.

Place external resources in the locations expected by the module configurations.

### 5. Launch the Application

```bash
python ui.py
```

Access the application at:

```text
http://localhost:8080
```

## Application Workflow

1. Launch the NiceGUI application.
2. Upload the four required MRI modalities.
3. Start the analysis through the web interface.
4. The Vision Module performs MRI segmentation.
5. The RAG Module retrieves relevant CGGA clinical information.
6. The LLM Module generates the clinical report.
7. Review the segmentation visualisations and generated report in the interface.

## Output

The application produces:

- Original MRI visualisations.
- Tumour segmentation results.
- Segmentation overlay images.
- Retrieved clinical context.
- AI-generated clinical reports.

## Model and Dataset References

| Resource | Reference |
|---|---|
| CGGA Dataset | [Official CGGA Portal](https://www.cgga.org.cn/download.jsp) |
| Swin UNETR Checkpoint Reference | [BraTs Swin-UNETR Repository](https://github.com/reddydravya/BraTs_SWIN-Unetr) |
| PyTorch | [Official Website](https://pytorch.org/) |
| MONAI | [Official Documentation](https://monai.io/) |
| FAISS | [GitHub Repository](https://github.com/facebookresearch/faiss) |

## Limitations and Considerations

- Model performance depends on MRI image quality, preprocessing and compatibility with the expected input format.
- Clinical retrieval results depend on the available CGGA data and retrieval configuration.
- Generated reports may contain inaccuracies and require independent verification.
- The pretrained segmentation checkpoint and external datasets must be obtained separately.
- The current implementation is intended for research and academic evaluation, not autonomous clinical diagnosis.

## Future Development

Potential areas for further development include:

- Improved segmentation accuracy and robustness.
- Expanded clinical datasets and retrieval capabilities.
- More comprehensive report validation.
- Enhanced MRI visualisation and interaction.
- Improved model optimisation and inference efficiency.
- Additional evaluation using clinically reviewed cases.

## Disclaimer

This project is intended for **academic research and experimental purposes only**.

The segmentation outputs and AI-generated reports are not validated medical diagnoses and must not be used as a substitute for professional medical assessment or clinical decision-making. All outputs require review by qualified healthcare professionals.

---

## References

- [Chinese Glioma Genome Atlas (CGGA)](https://www.cgga.org.cn/download.jsp)
- [Swin UNETR Implementation](https://github.com/reddydravya/BraTs_SWIN-Unetr)
- [PyTorch](https://pytorch.org/)
- [MONAI](https://monai.io/)
- [FAISS](https://github.com/facebookresearch/faiss)
