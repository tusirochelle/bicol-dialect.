# Project Overview

This project develops an experimental low-resource Neural Machine Translation workflow for English-to-Bato and English-to-Caramoran translation.

- **Phase 1:** validate and clean the aligned corpus, split source groups into training/validation/testing sets, check leakage, and inspect corpus statistics.
- **Phase 2:** fine-tune NLLB-200 using PEFT/LoRA.
- **Phase 3:** provide a FastAPI translation API and browser-based interface.
- **Phase 4:** compare baseline and fine-tuned model performance and conduct preliminary error analysis.

Expected data columns: `English`, `Bato`, and `Caramoran`.

**Limitation:** The notebook uses `tgl_Latn` as an experimental target-language proxy. This does not mean NLLB natively supports Bato or Caramaran.
