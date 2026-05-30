# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

NLP text classification (sentiment analysis) pipeline for Chinese reviews. Supports 12 model architectures ranging from simple FastText to BERT-based models. Binary classification: 0 = positive (好评), 1 = negative (差评).

## Commands

```bash
# Train a single model (edit config.py or main.py to set model_type)
python main.py

# Run full grid search across all model types/hyperparameters
python main.py  # uncomment the grid search section at bottom of main.py

# Test data loading
python loader.py

# Test a model standalone
python model.py
```

## Architecture

| File | Purpose |
|------|---------|
| `config.py` | Central config dict: data paths, model type, hyperparameters |
| `loader.py` | CSV → tokenized sequences → DataLoader. BERT uses `BertTokenizer`; others use char-level vocab from `chars.txt` |
| `model.py` | `TorchModel` wrapper dispatching to 12 encoder backends: `fast_text`, `lstm`, `gru`, `rnn`, `cnn`, `gated_cnn`, `stack_gated_cnn`, `rcnn`, `bert`, `bert_lstm`, `bert_cnn`, `bert_mid_layer`. All use pooling + linear classifier head. |
| `evaluate.py` | Validation loop: argmax prediction vs label, reports accuracy |
| `main.py` | Entry point: seeds, training loop, optional grid search writing results to `model_config_results.csv` |

## Key Details

- **Data**: CSV with columns `label,text`. Training data in `文本分类练习.csv`, validation in `测试类.csv`
- **BERT models** load a local pretrained checkpoint specified by `pretrain_model_path` in config
- **Non-BERT models** use a char-level vocabulary from `chars.txt` with index 0 reserved for padding
- **Grid search** in `main.py` sweeps model_type × learning_rate × hidden_size × batch_size × pooling_style
- **CUDA**: detected automatically but commented-out `.cuda()` calls need re-enabling for GPU training
- **Logging**: uses Python `logging` module at INFO level
