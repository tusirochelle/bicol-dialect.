# Team 5 — Bikol Dialect Translator

An experimental low-resource Neural Machine Translation workflow for English-to-Bato and English-to-Caramoran translation.

## Workflow
The complete workflow is in `notebooks/Tusi_Chavez.ipynb`:
1. Phase 1 — corpus cleaning, grouped 70/15/15 split, leakage checks, and corpus statistics.
2. Phase 2 — NLLB-200 fine-tuning using PEFT/LoRA.
3. Phase 3 — FastAPI backend and browser translation interface.
4. Phase 4 — BLEU, chrF++, TER benchmarking and preliminary error analysis.

## Important model limitation
The notebook uses `facebook/nllb-200-distilled-600M`, `eng_Latn` as source, and `tgl_Latn` as an experimental target proxy. This is **not native NLLB support for Bato or Caramoran**. Disclose this limitation when reporting results.

## Dataset
The notebook currently expects `Flood_Control_Chavez_Tusi(3)(20261120-114352).xlsx` with columns `English`, `Bato`, and `Caramoran`. Upload the actual workbook when prompted, or update `DATA_FILE` if its filename differs.

After running Phase 1, export the actual cleaned corpus and split CSVs to `data/`. Do not upload data unless you have permission to publish it.

## Run
1. Open `notebooks/Tusi_Chavez.ipynb` in Google Colab.
2. Upload the Excel corpus.
3. Run the cells in order and verify the leakage checks.
4. Train with a GPU runtime.
5. Save the trained adapters and actual evaluation outputs.

## Web application
The backend and frontend source files are in `phase3_app/`. Update adapter paths in `phase3_app/backend/main.py` to match your environment before running the API.

## Package contents
This upload package includes the notebook, documentation, and Phase 3 source files extracted from the notebook. It does not include the Excel corpus, trained adapter weights, or evaluation outputs because those must come from an actual project run.
