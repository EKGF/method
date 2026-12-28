# Method diagrams

GraphArch renders the PlantUML sources in `docs/diagrams/src/`. Each
collector in `.grapharch/grapharch.ttl` specifies the light and dark
themes and the two generated SVG paths.

Embed interactive SVG diagrams using the `<object>` element with the
`#darkable` suffix. Reusable Markdown snippets live in `docs/fragment/`.

The Process overview diagram is authored in Fletcher. Edit
`docs/diagrams/fletcher/process-flow-template.typ`, then compile both
Typst entry points to their corresponding SVG files with Typst:

```sh
typst compile docs/diagrams/fletcher/process-flow.typ \
  docs/diagrams/fletcher/process-flow.svg
typst compile docs/diagrams/fletcher/process-flow-dark.typ \
  docs/diagrams/fletcher/process-flow_dark.svg
```

Run `make docs-build` to verify both variants in the published site.
