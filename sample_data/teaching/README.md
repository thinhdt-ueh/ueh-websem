# Teaching dataset: continuance of an AI-assisted SEM tool

**Simulated data for teaching only. It is not survey data and must not be reported as empirical findings.**
Dữ liệu mô phỏng chỉ dùng để giảng dạy, không phải dữ liệu khảo sát và không được báo cáo như kết quả thực nghiệm.

The data were generated from known population values (sheet `True_parameters`), so every exercise has an answer key. The model combines UTAUT2, task–technology fit and the DeLone and McLean information systems success model: eight beliefs about AI-SEM predict continuance intention, which drives use, perceived research capability, research productivity and perceived sustainable digital transformation.

| File | Content |
|---|---|
| `AI-SEM_teaching_data.xlsx` | Sheet `Data` (n = 400, read by AI-SEM), plus `Teaching_notes` (Vietnamese), `Codebook` (item wording in English and Vietnamese), `Model` (hypotheses), `True_parameters`, and AI-SEM's results as the answer key (`AI-SEM_results`, `AI-SEM_measurement`) |
| `AI-SEM_teaching_data.csv` | The `Data` sheet as CSV |
| `AI-SEM_teaching_model.json` | Main model: 13 constructs, 14 paths (H1–H14). Import it in Step 2 |
| `AI-SEM_teaching_model_moderation.json` | Adds statistical background and the interaction effort expectancy × statistical background → continuance intention |
| `make_teaching_sample.py` | Generator (seed 20261123). Rerunning it rewrites the data, the two models and the first sheets of the workbook; the answer-key sheets were added afterwards |

## What the data let students practise

| Topic | What they should find (PLS-SEM, AI-SEM) |
|---|---|
| Measurement model | Loadings above .70 except TAI4 (about .54), a candidate for deletion; AVE ≥ .61, CR ≥ .86, largest HTMT about .57 |
| Hypothesis testing | H1–H7 and H9–H14 supported; H8 (price value → continuance intention) not supported (p ≈ .11); H7 negative |
| Mediation | Continuance intention and use as serial mediators |
| Moderation | Effort expectancy × statistical background → continuance intention about −.13 (p ≈ .005) |
| PLS-MGA | `Role`: performance expectancy → continuance intention, PhD students .33 vs lecturers .08; `Institution_type`: use → sustainable digital transformation, public .41 vs private −.04 |
| Other | Dummy coding of `Role` or `Gender`, CB-SEM comparison, power analysis with the population calibrated to the data |

Estimates are a little smaller than the true values (for example, system quality .16 → .11) because of measurement error and correlated predictors, which is itself a teaching point.
