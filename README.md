[README.md](https://github.com/user-attachments/files/35655831/README.md)# ISY503 Assessment 3 – Review Sentiment Analyser (NLP)

**Team:** Yuvraj Singh (A00231274) · Sheetal (A00232360)
**Subject:** ISY503 Intelligent Systems, Torrens University Australia

Two neural networks trained on the Multi-Domain Sentiment Dataset of Amazon product
reviews (books, DVDs, electronics, kitchen): a **Bi-LSTM built and trained from scratch**, and a
**re-architected model** (ELECTRA-small, fine-tuned on our cleaned data), which is the final model. It is served through a simple website: type a
sentence, click **Analyse sentiment**, and the page shows **"Positive review"** or **"Negative review"**.

## Quick start (marker / facilitator)

```bash
git clone <this repo>
cd isy503-sentiment
pip install -r requirements.txt
python app.py                         # open http://127.0.0.1:5000
```

Command-line version: `python src/predict.py "The battery died after two days"`

The trained models are already in `artifacts_transformer/` (final) and `artifacts/` (Bi-LSTM),
so you don't need to retrain. To retrain, open
`notebooks/ISY503_Sentiment_Colab.ipynb` in Google Colab, or run:

```bash
python src/train.py --data data/sorted_data_acl --out artifacts                       # Bi-LSTM
python src/train_transformer.py --data data/sorted_data_acl --out artifacts_transformer # final model
```

## Project structure

| Path | What it does | Main author |
|---|---|---|
| `src/data_prep.py` | load, clean, encode labels, outlier removal, split, vocabulary, padding, DataLoaders | Yuvraj |
| `src/model.py` | `SentimentLSTM` model class (network architecture) | Sheetal |
| `src/train.py` | training loop, early stopping, test metrics, plots, label audit | Sheetal (label audit: Yuvraj) |
| `src/model_transformer.py`, `src/train_transformer.py` | re-architected model: fine-tuned ELECTRA-small | Both (pair programmed) |
| `src/predict.py` | prediction function + command-line executable, spelling correction | Sheetal (spelling: Yuvraj) |
| `app.py`, `templates/index.html` | Flask website | Sheetal (page design: Yuvraj) |
| `tests/sample_sentences.csv` | 40 sentences we wrote ourselves to test unseen inputs | Both |
| `notebooks/ISY503_Sentiment_Colab.ipynb` | end-to-end run on Colab, experiments, demo | Both |
| `artifacts/` | trained model, vocabulary, metrics, plots | generated |

## Pipeline (mapped to the brief)

1. **Load** all positive/negative reviews from 4 categories (8,000 hand-labeled).
2. **Clean**: HTML entities, URLs, lower-case, contractions expanded (`isn't` → `is not`, so negation survives), punctuation removed, letter elongation (`sooo` → `soo`), common misspellings fixed (`excellant` → `excellent`). Stop-words are kept because `not`, `never` and `but` carry sentiment.
3. **Encode labels**: positive = 1, negative = 0.
4. **Outlier removal**: reviews under 10 tokens, over 1,500 tokens, duplicates (148 in the hand-labeled set), identical texts with contradictory labels, and 3-star neutral reviews.
5. **Mix, randomise and split**: test set = 20 % of the hand-labeled reviews (never trained on); the rest is split 90/10 into train/validation.
6. **Encode words**: vocabulary (30,000 words, min frequency 2) built on the training set only.
7. **Pad/truncate** to 200 tokens (median review is 92 tokens). Long reviews keep their first 100 and last 100 tokens, because the verdict is often at the end.
8. **Batches** with PyTorch `DataLoader`s.
9. **Model**: Embedding (128) → 2-layer Bi-LSTM (128) → masked mean + max pooling → Dense (64) → 1 logit. Trained with `BCEWithLogitsLoss`, Adam, gradient clipping and early stopping.
10. **Test**: accuracy, precision/recall/F1, confusion matrix, accuracy for each product category, our own 40 unseen sentences.
11. **Re-train / re-architect**: (a) the baseline (hand-labeled reviews only) was improved with weak labels and title samples; (b) the Bi-LSTM still failed on negation and contrast ("not bad at all"), so we re-architected with a pretrained transformer (ELECTRA-small, 14M parameters, small enough for a laptop CPU and for GitHub), fine-tuned on the same cleaned data and scored on the same test set.

## Our contributions beyond the base exercise (marked `# [GROUP]` in the code)

* **Weak labels:** the `unlabeled.review` files still contain star ratings. We label them with the same rule the dataset authors used and balance the classes per category, which adds about 17,000 reviews.
* **Titles as short samples:** web users type short sentences, but the reviews are long. Training on titles fixes that mismatch.
* Head + tail truncation, masked pooling, spelling correction of unknown words at prediction time.
* A **label audit** (`suspicious_labels.csv`) listing reviews where the star-based label looks wrong. This is used in our ethics discussion.

## Results

*(from `metrics.json` in each artifacts folder)*

| Model | Test accuracy | F1 | Short-title accuracy | Our 40 sentences |
|---|---|---|---|---|
| 1. Baseline Bi-LSTM (8k hand-labeled only) | 79.6 % | 0.807 | 72.2 % | 82.5 % |
| 2. Improved Bi-LSTM (+ weak labels + titles) | 86.1 % | 0.859 | 79.6 % | 95.0 % |
| **3. ELECTRA-small fine-tuned (final)** | **89.5 %** | **0.895** | **81.5 %** | **97.5 %** |

All three are scored on the same 1,565 held-out hand-labeled reviews. The final model's test
accuracy by category: books 88.8 %, DVD 88.4 %, electronics 88.8 %, kitchen 92.1 %.
The only one of our 40 sentences it misses is *"I expected it to be terrible but it turned out great"*
(p = 0.42), a contrast sentence. Validation loss was lowest after epoch 1 and rose after that, while
training loss kept falling (overfitting), so the epoch-1 checkpoint is the one saved.

## Ethical considerations (summary)

* **Labels come from star ratings, not from the text.** 2-star reviews can praise the product, and 4-star reviews can be complaints. Our label audit shows examples.
* **Neutral and mixed opinions are forced into two classes.** 3-star reviews were dropped by the authors and by us, so the model always answers positive or negative, even for neutral text.
* **Class and domain imbalance:** the raw data is about 80 % positive. We balanced it per category and report accuracy for each category.
* **Domain shift:** the model was trained on 4 Amazon categories, 2007-era US English. Accuracy on other domains, dialects or slang is lower.
* **Sarcasm and negation** remain hard. Contractions are expanded so negation is not lost.
* **Privacy:** reviews contain reviewer names and locations. We use only the text and rating.

## Sources

* Blitzer, J., Dredze, M., & Pereira, F. (2007). Biographies, Bollywood, boom-boxes and blenders: Domain adaptation for sentiment classification. *Proceedings of ACL 2007*, 440–447.
* Udacity. (2019). *Sentiment analysis with an RNN* [Source code]. GitHub. https://github.com/udacity/deep-learning-v2-pytorch (base structure of `pad_features` and the Embedding→LSTM→Linear model).
* Clark, K., Luong, M.-T., Le, Q. V., & Manning, C. D. (2020). ELECTRA: Pre-training text encoders as discriminators rather than generators. *International Conference on Learning Representations (ICLR)*.
* Wolf, T., et al. (2020). Transformers: State-of-the-art natural language processing. *Proceedings of EMNLP 2020: System Demonstrations*, 38–45.
* Paszke, A., et al. (2019). PyTorch: An imperative style, high-performance deep learning library. *NeurIPS 32*.

