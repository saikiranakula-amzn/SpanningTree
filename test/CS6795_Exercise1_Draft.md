# 1. Raven's Matrix Solution

I selected **option 5**. Each cell in the matrix contains a circle decorated with small curly loops — some external (protruding outward), some internal (drawn inside the circle). I assigned a sign convention: external loops are positive, internal loops are negative. Counting each cell:

| | C1 | C2 | C3 |
|---|---|---|---|
| R1 | +3 (external) | -4 (internal) | -1 (internal) |
| R2 | +2 (external) | +1 (external) | +3 (external) |
| R3 | +5 (external) | -3 (internal) | **?** |

The rule across each row is simple addition: C1 + C2 = C3. Row 1: +3 + (-4) = -1. Row 2: +2 + 1 = +3. Applying this to Row 3: +5 + (-3) = +2, meaning the missing cell needs two external loops. Option 5 — a circle with two outward-facing protrusions — is the only answer choice that fits.

# 2. Representation

**Analogical reasoning:** This is useful but not strictly required. The problem lends itself to analogical thinking — you can map the relationship between R1C1 and R1C2 onto the relationship between R3C2 and the missing cell, treating rows as analogous sequences. However, you could also solve it purely through rule extraction without ever drawing an explicit analogy between rows [1].

**Imagistic representations and reasoning:** This is required. The problem is fundamentally visual — the patterns are spatial arrangements of shapes, curves, and orientations that resist easy verbal description. Solving it demands mentally inspecting the images, tracking how shapes rotate or reconfigure across cells, and mentally "placing" candidate answers into the blank to check visual fit. Without engaging with the spatial and visual properties directly, the relevant transformations are difficult to detect [2].

**Conceptual representations and reasoning:** This is required. You need to categorize what you're seeing — recognizing something as "a circle" versus "a crescent," noticing "there are two elements here versus one," or identifying that "this arrow points right." These are conceptual abstractions that organize raw visual input into features you can compare across cells. Without forming these categories, the visual information stays too unstructured to extract a rule [3].

# 3. Solution Approach

## a. Primary reasoning strategy

I relied most on **logical/rules-based reasoning**. After visually scanning the matrix, I decomposed each cell into countable attributes — number of curly loops and whether they sat inside or outside the circle. I assigned external loops a positive value and internal loops a negative value, then looked for an arithmetic relationship across columns. Once I found that C1 + C2 = C3 held for the first two rows, I applied it to Row 3 to solve for the missing value. This let me arrive at a single answer rather than relying on what "looked right."

## b. Additional strategies

**Imagistic reasoning** played a supporting role throughout. Before I could extract any rules, I had to visually inspect each cell and mentally compare spatial features — noticing which loops sat inside versus outside the circle, estimating counts, and tracking how they changed cell to cell. I also used imagistic reasoning at the end: I mentally placed option 6 into the blank and checked whether the completed matrix "looked" consistent, which served as a gut check on my rule-based analysis. **Analogical reasoning** contributed in a minor way — I initially noticed that Row 3 seemed to follow the same kind of progression I'd already identified in Row 1, which is an analogical mapping between rows. But I didn't rely on this; it just helped me notice the pattern faster.

## c. Sufficiency of approach

My primary strategy — rules-based reasoning — was not fully sufficient on its own. It depended on imagistic reasoning to get off the ground. The rules I extracted were about visual features (shape type, count, orientation), and identifying those features required spatial inspection that's inherently imagistic. Rules-based reasoning alone, without that perceptual front end, would have had nothing to operate on. Once the visual features were identified, though, the logical analysis was sufficient to determine the answer without further imagistic input, except for a final visual confirmation step.

---

## References

[1] P. A. Carpenter, M. A. Just, and P. Shell, "What one intelligence test measures: A theoretical account of the processing in the Raven Progressive Matrices Test," *Psychological Review*, vol. 97, no. 3, pp. 404-431, 1990.

[2] S. M. Kosslyn, *Image and Brain: The Resolution of the Imagery Debate*. Cambridge, MA: MIT Press, 1994.

[3] J. R. Anderson, *Cognitive Psychology and Its Implications*, 8th ed. New York, NY: Worth Publishers, 2015.
