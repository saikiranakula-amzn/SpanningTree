#!/usr/bin/env python3
from docx import Document
from docx.shared import Pt, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH

doc = Document()

for section in doc.sections:
    section.top_margin = Inches(0.75)
    section.bottom_margin = Inches(0.75)
    section.left_margin = Inches(0.625)
    section.right_margin = Inches(0.625)

style = doc.styles['Normal']
font = style.font
font.name = 'Times New Roman'
font.size = Pt(10)
style.paragraph_format.space_after = Pt(0)
style.paragraph_format.space_before = Pt(0)
style.paragraph_format.line_spacing = 1.0

title = doc.add_paragraph()
title.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = title.add_run('Exercise 2: Qualia, Zombies, and CRUM Accounts of Emotion')
run.bold = True
run.font.size = Pt(14)
run.font.name = 'Times New Roman'

author = doc.add_paragraph()
author.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = author.add_run('CS 6795: Cognitive Science — Fall 2026')
run.font.size = Pt(10)
run.font.name = 'Times New Roman'

doc.add_paragraph()

def add_heading(text, level=1):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.space_after = Pt(3)
    if level == 1:
        run = p.add_run(text)
        run.bold = True
        run.font.size = Pt(10)
        run.font.name = 'Times New Roman'
        run.font.all_caps = True
    else:
        run = p.add_run(text)
        run.bold = True
        run.italic = True
        run.font.size = Pt(10)
        run.font.name = 'Times New Roman'

def add_body(text):
    p = doc.add_paragraph()
    p.paragraph_format.first_line_indent = Inches(0.25)
    p.paragraph_format.space_after = Pt(2)
    parts = text.split('*')
    for i, part in enumerate(parts):
        run = p.add_run(part)
        run.font.size = Pt(10)
        run.font.name = 'Times New Roman'
        if i % 2 == 1:
            run.italic = True

# --- Content ---

add_heading('I. Imagine Zombies')

add_heading("A. Lazarus's Appraisal Theory in CRUM", level=2)
add_body(
    "I chose Lazarus’s appraisal theory because it fits into CRUM naturally. "
    "The idea is that emotions come from how we evaluate events, not the events themselves. "
    "In CRUM terms, the representations are appraisal variables — does this matter to me? "
    "Is it helping or hurting my goals? Can I deal with it? [1] The processes are primary "
    "appraisal, where you assess significance by checking input against your goals, and "
    "secondary appraisal, where you figure out options and decide what to do [2]. If you "
    "run into a predator, primary appraisal flags it as a survival threat, secondary appraisal "
    "weighs whether to run or freeze, and the output is fear plus matching behavior. The "
    "emotion just is the evaluation and what follows from it."
)

add_heading('B. Zombie Emotion Processing', level=2)
add_body(
    "A zombie could go through this same process — taking in sensory input, building a "
    "picture of the situation, evaluating it against its goals, picking a response — all "
    "without qualia. This should work because appraisal runs on representations of goals "
    "and situations, not on what anything feels like. The zombie ends up with the same "
    "evaluations and the same behavior. But there’s a reasonable pushback: maybe qualia add "
    "urgency. The felt awfulness of fear might make a threat register more forcefully than a "
    "dry “this is bad for my goals” ever could. Whether that urgency is doing real work or "
    "just comes along for the ride is the core question [3]."
)

add_heading('II. Can You Surprise a Zombie?')

add_heading('A. Surprise in CRUM', level=2)
add_body(
    "Surprise involves two kinds of representations: expectations about what’s going to "
    "happen next (built from context and experience) and perceptual representations of what "
    "actually happens. The process: you generate a prediction, compare it to what you "
    "encounter, notice a mismatch if it’s big enough, and redirect attention to update your "
    "understanding [4]."
)

add_heading('B. Semantic vs. Sensory Processing', level=2)
add_body(
    "I’d argue the meaning side does most of the work. Surprise is about violated "
    "expectations, and to have one violated you need to have understood what you were "
    "expecting. A light getting a little brighter doesn’t really surprise you. But running "
    "into a friend at an airport in another country does, not because the visual input is "
    "weird, but because it clashes with your understanding of where that person should be. "
    "The senses deliver raw information, but surprise comes from the meaning you make of it."
)

add_heading('C. Zombie Surprise', level=2)
add_body(
    "A zombie could probably handle surprise fine. Generating predictions, comparing them "
    "to what shows up, and flagging mismatches can all be described in terms of "
    "representations and processes without needing what it feels like. This strengthens "
    "Part 1’s case — surprise shows that even an involved emotional response breaks into "
    "steps that don’t obviously need qualia. The startle reflex is worth mentioning, but "
    "that’s more of a motor reflex than something requiring conscious experience."
)

add_heading('III. Do Zombies Know “Eww”?')

add_heading('A. Disgust in CRUM', level=2)
add_body(
    "Disgust draws on different representations: sensory features (how something smells, "
    "tastes, or feels), stored templates of things that are harmful or contaminating, and "
    "avoidance tendencies. The process: pick up on sensory features, match them against "
    "contamination templates, judge whether contact has happened or is about to, and trigger "
    "withdrawal [5]."
)

add_heading('B. Semantic vs. Sensory Processing', level=2)
add_body(
    "Here the sensory side plays the bigger role. What usually triggers disgust is a raw "
    "sensory quality — the smell of something rotting, the feel of something slimy — and "
    "it kicks in before you’ve thought about why it’s bad. It’s bottom-up in a way surprise "
    "isn’t. Moral disgust shows the meaning side can get there on its own, but even then "
    "people report physical sensations like nausea, suggesting the sensory side still gets "
    "pulled in [5]."
)

add_heading('C. Zombie Disgust', level=2)
add_body(
    "This is where things get trickier. The zombie could match sensory patterns against "
    "contamination templates and produce the right avoidance behavior. But if what rotting "
    "flesh actually smells like plays a role in how fast those contamination representations "
    "kick in, the zombie might process things differently in speed or intensity even if the "
    "end behavior looks the same. For emotions where sensation is doing a lot of the driving, "
    "qualia might not be just a side effect — they might shape how the evaluation unfolds."
)

add_heading('IV. CRUM-y Zombies')

add_heading("A. Sensory vs. Semantic Across Plutchik's Wheel", level=2)
add_body(
    "Comparing surprise and disgust, what stands out is how unevenly meaning and sensation "
    "contribute across emotions. Surprise runs on meaning; disgust runs on sensation. This "
    "holds elsewhere on Plutchik’s wheel too. Fear and anger involve a lot of meaning-level "
    "evaluation (sizing up threats, assigning blame), while physical joy — like enjoying a "
    "good meal — leans on the senses. Anticipation and trust are almost entirely "
    "meaning-driven: you can’t anticipate without a model of the future, and you can’t trust "
    "without some sense of someone’s reliability."
)

add_heading('B. What Qualia Add', level=2)
add_body(
    "I’d argue qualia matter most where sensation dominates. For surprise, the zombie’s "
    "CRUM account seems complete — predicting and updating don’t need anything to feel like "
    "anything. But for disgust, qualia might shape how sensory representations form and how "
    "strongly they register, actually influencing the process rather than just tagging "
    "along [3]. The human-zombie gap isn’t the same across all emotions — it’s widest for "
    "sensation-heavy ones like disgust and smallest for meaning-heavy ones like surprise. "
    "CRUM captures how emotions work pretty well, but fully accounting for human experience "
    "might mean treating qualia as something that genuinely shapes sensory processing, not "
    "just a byproduct."
)

# References
add_heading('References')
refs = [
    '[1] R. S. Lazarus, Emotion and Adaptation. New York, NY: Oxford University Press, 1991.',
    '[2] R. S. Lazarus, “Cognition and motivation in emotion,” American Psychologist, vol. 46, no. 4, pp. 352–367, 1991.',
    '[3] D. J. Chalmers, The Conscious Mind: In Search of a Fundamental Theory. New York, NY: Oxford University Press, 1996.',
    '[4] L. Itti and P. Baldi, “Bayesian surprise attracts human attention,” Vision Research, vol. 49, no. 10, pp. 1295–1306, 2009.',
    '[5] P. Rozin, J. Haidt, and C. R. McCauley, “Disgust,” in Handbook of Emotions, 3rd ed., M. Lewis, J. M. Haviland-Jones, and L. F. Barrett, Eds. New York, NY: Guilford Press, 2008, pp. 757–776.',
]
for ref in refs:
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(1)
    run = p.add_run(ref)
    run.font.size = Pt(8)
    run.font.name = 'Times New Roman'

doc.save('/Users/saakla/Downloads/SpanningTree/test/sakula40_Exercise2.docx')
print('Done: sakula40_Exercise2.docx')
