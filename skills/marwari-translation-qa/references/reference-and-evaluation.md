# Marwari reference resources and evaluation

The biggest lesson from our translation work is that good Marwari is not achieved simply by replacing Hindi words with मारवाड़ी words such as रो, री, रा, अर, सूं and कोनी. The sentence itself must sound natural to a Marwari-speaking reader while retaining the exact meaning of the source.

For your use case, I would target broadly understandable Marwari, particularly the conversational register used by Marwari families from the Jodhpur–Marwar region, rather than highly literary Rajasthani.

You can use the master prompt as a persistent system instruction for GLM. This will guide its behavior during inference; permanent model training would additionally require fine-tuning with curated translation pairs.

## 2. Reference resources for GLM

I would ingest these resources in the following priority order.

| Priority | Resource | Purpose |
|---|---|---|
| 1 | [Marwari.info](https://marwari.info/) | Vocabulary and grammar |
| 1 | GitHub dictionary repository ([REDACTED: repository URL]) | Local dictionary retrieval |
| 1 | Marwari–English dictionary entries ([REDACTED: repository URL]) | Contextual word lookup |
| 2 | [SIL Marwari Dictionary](https://www.webonary.org/marwari/) | Additional lexical coverage |
| 2 | [SIL dictionary documentation](https://nepal.sil.org/ne/resources/archives/63768) | Linguistic reference |
| 2 | [Project BoLI Marwari dataset](https://boli.unreal-tece.co.in/showcase/boli-marwari-translation?recordPage=1&recordType=linguistic_unit) | Parallel sentences and grammatical patterns |
| 3 | [Marwari Baatein](https://marwaribaatein.com/marwari-language/marwari-dictionary/) | Everyday vocabulary |
| 3 | [Marwari Swadesh word list](https://selindia.org/wp-content/uploads/2025/05/SWL-Marwari_IPA.pdf) | Fundamental vocabulary and pronunciation |

The Marwari.info repository is particularly valuable because it includes grammatical classifications, verb conjugations, noun declensions and usage examples.

The SIL dictionary documentation lists 49,978 entries, although the compilers describe it as a work in progress.

Project BoLI is especially interesting for training because it contains English–Marwari sentence pairs, transcriptions and speech recordings. Its published preview contains 200 sentences, and the full dataset is described as containing at least 1,000 translated sentences. Check its noncommercial licensing restrictions before using it for training.

## 3. Recommended GLM translation architecture

Rather than immediately fine-tuning GLM, I would first establish a dictionary-assisted translation and review pipeline.

```text
English authoritative source
Hindi context + existing Marwari draft
                ↓
Dictionary RAG                  Translation memory
Marwari.info + SIL              Glossary + reviewed examples
                ↓
GLM translation
Master prompt + retrieved linguistic context
                ↓
Independent semantic review
English fidelity, naturalness, legal accuracy
                ↓
Python deterministic validation
Schema, IDs, numbers, redactions, URLs
                ↓
Native-speaker feedback
Corrections feed the glossary and training dataset
```

## 4. How to use our previous translations for actual training

The translations we have already reviewed can become a supervised fine-tuning dataset after additional quality checks.

I recommend maintaining records like this:

```json
{
  "id": "example_001",
  "english": "I don't know.",
  "hindi": "मुझे पता नहीं है।",
  "original_marwari": "मैं नहीं जाणतो।",
  "corrected_marwari": "मन्ने पता कोनी।",
  "domain": "conversation",
  "correction_types": [
    "naturalness",
    "gender_neutrality"
  ],
  "review_status": "machine_reviewed",
  "native_speaker_approved": false
}
```

For preference training, you can also prepare chosen/rejected pairs:

```json
{
  "prompt": "Translate into conversational Marwari: In a few days.",
  "chosen": "कुछ दिनां में।",
  "rejected": "छै दिनां में।"
}
```

This teaches the model not just what good Marwari looks like, but also which errors to avoid.

## 5. Proposed knowledge repository

```text
marwari-translation/
├── SYSTEM_PROMPT.md
├── STYLE_GUIDE.md
├── references/
│   ├── marwari-info/
│   ├── sil-dictionary/
│   └── reference-index.json
├── glossary/
│   ├── everyday.json
│   ├── legal.json
│   ├── financial.json
│   ├── religious.json
│   └── website-ui.json
├── translation-memory/
│   ├── machine-reviewed.jsonl
│   └── native-approved.jsonl
├── training/
│   ├── supervised.jsonl
│   └── preferences.jsonl
├── evaluation/
│   ├── held-out-test.jsonl
│   └── regression-tests.jsonl
└── scripts/
    ├── retrieve_dictionary.py
    ├── validate_translation.py
    └── merge_batches.py
```

## 6. Quality evaluation framework

Before fine-tuning, evaluate GLM using a fixed set of representative translations.

| Quality dimension | Proposed weight |
|---|---:|
| English semantic fidelity | 30% |
| Natural Marwari | 25% |
| Legal and financial precision | 15% |
| Protected token preservation | 15% |
| Gender neutrality and safeguarding | 10% |
| Tone and register | 5% |
| **Total** | **100%** |

Any missing redaction, changed financial amount, reversed negation, invented identity or missing record should constitute an automatic failure, regardless of the overall score.

**My recommendation:** Start with the master prompt, local dictionary retrieval and our reviewed translation pairs. Establish a baseline for GLM before spending resources on fine-tuning. Then collect native-speaker corrections and use those as the highest-quality training examples.

Our existing translations are useful machine-reviewed material, but they should not automatically be treated as linguistic ground truth. Also, exclude private family information and sensitive legal records from external training services unless you have appropriate authorization and privacy protections.
