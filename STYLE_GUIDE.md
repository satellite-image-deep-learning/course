# Writing a chapter

Assume readers know basic Python and tensors. Start with a decision someone could make from an image. Tell readers what they can do after the lesson. Use the [glossary](glossary.qmd) consistently.

## Chapter template

Copy this outline into a root-level .qmd file. Replace the prompts with descriptive headings.

1. **Question and image.** Show the input and name the prediction unit. Give prerequisites, expected download size and a direct Colab link.
2. **Data and labels.** Describe the sensor, channels, scale, labels and limitations. Cite a primary source from references.bib with Pandoc citation syntax such as [@helber2019].
3. **Experiment.** Specify the split unit, possible leakage and a simple baseline before introducing the network.
4. **Worked example.** Trace the tensor shapes and connect the explanation to a runnable notebook cell.
5. **Evaluation.** Define each metric and interpret a concrete failure. Include a figure with useful alternative text and credit.
6. **Exercise and answer.** Ask for a prediction or calculation. Use a native `<details class="course-answer">` with a short `<summary>` so readers can reveal the answer by keyboard. Leave blank lines around the Markdown body.
7. **Further reading.** Annotate a small selection of primary sources and reference implementations. Describe any unresolved reproduction gaps.
8. **Run notes and credits.** Identify the execution environment, review status, AI use and relevant licences. End with a References heading for Quarto.

## Editing checks

Keep paragraphs short. Explain abbreviations on first use. Show the numerator and denominator of an unfamiliar percentage. Use the same train, validation and test terminology across lessons. Check prose and figures against an actual run. Distinguish data observations from hypotheses about model behaviour.

Give each page a short `description` in the front matter for link previews. Give each figure meaningful `fig-alt` text and each video a descriptive `title`. Use Markdown images and Quarto’s `{{< video >}}` shortcode for YouTube embeds. The HTML filter loads the first figure immediately and lets the browser load later figures and videos as readers approach them. Put the opening example first.

Keep chapter sources and editorial notes outside the rendered site. Register new chapters in _quarto.yml and use relative .qmd links so the site works under /course/.
