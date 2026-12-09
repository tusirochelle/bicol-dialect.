# Model Documentation

- Base model: `facebook/nllb-200-distilled-600M`
- Source token: `eng_Latn`
- Target token: `tgl_Latn` (experimental proxy only; not native Bato/Caramoran support)
- Fine-tuning: Hugging Face Transformers with PEFT/LoRA
- LoRA target modules: `q_proj`, `v_proj`
- Epochs: 15
- Learning rate: 3e-4
- LoRA rank: 8
- LoRA alpha: 16
- LoRA dropout: 0.05
- Maximum source/target length: 128 tokens
- Random seed: 42

The training cell writes adapters/checkpoints under `phase2_outputs_leakage_free/`. The backend currently expects adapters at `/content/phase2_outputs_leakage_free/adapters/bato_adapter` and `/content/phase2_outputs_leakage_free/adapters/caramoran_adapter`. Update paths for other environments.
