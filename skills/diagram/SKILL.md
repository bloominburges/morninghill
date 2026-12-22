---
name: diagram
description: "Use $diagram for a flowchart, storyboard, system map or decision tree rendered locally with D2."
---

# Diagrams with D2

Identify the relationship the reader needs to understand. Trace each step and decision back to the supplied material. Mark any uncertain connections. For an outline request, return the steps and labeled branches in text.

## How to use this skill

For a render, adapt this review flow to the project. Run in a writable project directory with D2 installed. The command creates a fresh folder and stops if the folder already exists.

```sh
(
  mkdir review-01 && cd review-01 || exit 1
  cat > flow.d2 <<'D2'
direction: down
style.fill: "#ffffff"
**.style.font-size: 26
(** -> **)[*].style.font-size: 26
draft: Prepare draft
review: Approved? {shape: diamond}
revise: Revise draft
ready: Ready to share
draft -> review
review -> revise: No
review -> ready: Yes
D2
  d2 --sketch --theme 0 flow.d2 flow.svg
)
```

Use short action labels and reserve diamonds for decisions. Label every branch. Keep both font rules because D2 sizes arrow labels separately. Let D2 route the arrows. Use a vertical layout for long flows and split crowded diagrams into phases. Add a legend for color codes or unfamiliar shapes.

Open the SVG at its intended display size. Trace each branch against the source and check arrowheads, small labels, contrast and overlaps. Correct the source and inspect the next render before sharing. Keep the editable D2 file with the result.

If PNG is requested and the local PNG renderer is already available, use a fresh output path such as `d2 --sketch --theme 0 flow.d2 flow.png` inside the new folder. Inspect that file too. If rendering is unavailable, give the D2 source and a numbered text outline with arrows and labeled branches. Say which checks remain.
