# General Science Book — Editorial and Accuracy Audit

## Coverage check

| Chapter | Past BCS questions | Sample questions | Total |
|---|---:|---:|---:|
| Light | 32 | 25 | 57 |
| Sound | 24 | 20 | 44 |
| Magnetism | 20 | 15 | 35 |
| Water | 20 | 32 | 52 |
| Acids, Bases and Salts | 38 | 25 | 63 |
| **Total** | **134** | **117** | **251** |

The build script fails if the question count changes from 251, if a referenced image is missing, or if the expected 22 embedded visuals are not present.

## Editorial changes

- Reworked the electromagnetic-spectrum answers so questions asking for parts, order, solar wavelengths, uses and the meaning of spectrum no longer repeat one generic answer.
- Replaced repeated prose in the BOD/COD comparison with a comparison table and a short explanation of why COD is generally at least as high as BOD.
- Rewrote the redox classification answer to list combination, decomposition, displacement and disproportionation with examples.
- Completed the answer on acid, base, alkali and aqua regia so every term in the question is defined.
- Removed duplicated wording in the answers on acidity, neutralization and aqua regia.
- Added variable explanations below selected formulas. Formula cards use separate display lines rather than squeezing multiple equations into one line.
- Changed cross-references to chapter-wise question numbers so they match the PDF's numbering.
- Applied different answer layouts for definitions, causes, processes, comparisons, lists, sub-questions and calculations. Important terms are highlighted once per answer.
- Kept repeated source questions in the book. Where the same question appears again, the later answer refers to the earlier chapter question instead of copying the same long explanation.
- Kept the unclear lens question visible and labelled it as requiring a clearer source image; no guessed wording or answer was added.

## Science checks and corrections

The following high-risk or easily confused areas were checked against textbooks, government guidance and specialist references:

1. **Electromagnetic spectrum:** separated wavelength order from photon-energy order; clarified that all electromagnetic waves travel at the same speed in vacuum and that wavelength boundaries are approximate.
2. **Solar radiation at the surface:** clarified that the atmosphere absorbs almost all UV-C and much UV-B; the surface receives mostly UV-A and some UV-B, alongside visible and infrared radiation.
3. **Echo and sound:** retained the round-trip factor \`d = vt/2\`; stated the approximately 0.1 s persistence condition and the corresponding roughly 17 m minimum reflector distance in air at 340 m/s.
4. **Harmonics and overtones:** clarified that the fundamental is the first harmonic, not an overtone; higher harmonics are harmonic overtones, while some overtones can be inharmonic.
5. **Reverberation:** distinguished reverberation from resonance; they are different acoustic phenomena.
6. **Classroom noise:** described 35 dB LAeq as the WHO 1999 guideline for indoor classroom background noise during class, not as a universal legal limit or personal exposure limit.
7. **Groundwater arsenic:** explained reductive dissolution of iron oxyhydroxide as a major process in Bangladesh's young alluvial aquifers, while noting it is not the only possible mechanism. WHO's provisional drinking-water guideline is 10 μg/L.
8. **Water quality:** distinguished BOD, COD, DO and TDS. TDS alone does not prove water is safe; microbiological and chemical tests are also needed.
9. **Acid–base chemistry:** corrected the acid/base/alkali distinction, buffer explanation, Henderson–Hasselbalch variables and pH calculation when \`[H⁺]\` increases tenfold.
10. **Redox:** stated that oxidizing agents accept electrons and are reduced; reducing agents donate electrons and are oxidized.
11. **Sitakunda depot fire:** described reported safety failures and hazardous chemical handling as risk factors, without presenting an unconfirmed ignition source as fact.
12. **Soft drinks and digestion:** removed the unsupported claim that carbonated soft drinks treat indigestion; noted that carbonation can worsen symptoms for some people.

## Image and diagram check

- 12 photographs are downloaded by the build workflow, resized for the PDF, and embedded as local files.
- 11 high-resolution PNG teaching diagrams are generated from editable local SVG source.
- Each photograph has creator, source page, license link and a note that it was resized/compressed.
- The PDF build fails if any of the 23 images is missing. This prevents the old problem where image links appeared in the HTML but the actual pictures were absent from the PDF.

## References used for verification

- OpenStax, *College Physics 2e* — geometrical optics, wave motion and sound.
- OpenStax, *University Physics* — magnetism and electromagnetic waves.
- OpenStax, *Chemistry 2e* — acid–base equilibria and buffers.
- WHO, *Guidelines for Community Noise* (1999) — classroom background-noise guideline.
- WHO, *Arsenic* fact sheet and UNICEF/WHO *Arsenic Primer* — health effects, drinking-water guideline and groundwater mobilization.
- Bangladesh Department of Public Health Engineering — drinking-water quality parameters.
- U.S. Geological Survey — dissolved oxygen and biochemical oxygen demand.
- CDC/NIOSH, NASA/SPDF, USGS, Pexels and Unsplash — source photographs and their usage terms.

This audit records the review scope and the corrections made. It does not claim that every possible scientific nuance in every answer has been independently peer-reviewed.


## Second editorial pass — question-specific corrections

Reworked the repeated or mismatched answers in the Light, Sound, Water, and Acid/Base/Salt chapters. The edits cover the photoelectric effect, ruby laser, refraction, complementary colours, infrared and radio waves, Doppler effect, noise pollution, echo, reverberation, water-quality testing, algal bloom, BOD/COD, Bangladesh water pollution, Sitakunda depot fire, acid-control laws, amphiprotic water, Arrhenius theory, rust, non-redox reactions and pH calculation. Five additional diagrams are included. The revised book has 12 credited photographs and 16 original teaching diagrams.
