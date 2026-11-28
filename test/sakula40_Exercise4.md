# CS 6795: Cognitive Science - Fall 2026 — Exercise 4

**Sai Kiran Akula**
sakula40@gatech.edu

---

## 1. How Does a Mind Reader Work?

The way I picture this system is that it takes in raw neural data, fMRI voxel readings or electrode signals, and treats each recording site as one input unit in a connectionist network. The activation pattern across all those units is the system's representation of what the brain is doing at that moment [1]. These are distributed representations: no single unit means "giraffe." The meaning is spread across the whole pattern, similar to how a word embedding spreads meaning across hundreds of dimensions rather than one cell.

Hidden layers compress that raw signal into something more structured. Through backpropagation, the network tunes its weights until the brain activity pattern for thinking about a giraffe consistently maps to "giraffe" at the output, whether as a word or an image [2]. The core computation is learning a mapping: neural activation space on one end, mental content on the other.

If we want to improve the system in CRUM terms, the focus should be on representations and processes, not biological realism. Encoding how the neural signal changes over time rather than treating each scan as a frozen snapshot would give richer input representations, since thoughts do not happen all at once. An attention mechanism that weights visual cortex more for imagery and language areas more for inner speech would sharpen the mapping. CRUM does not care if the system resembles a brain. It cares whether the representations capture the right information and the computations do the right thing with it [3].

## 2. Does Reading the Brain Explain the Brain?

It is easy to see why the "brain" school would be drawn to this system. It operates directly on neural data, not on abstract symbols that some theorist decided were a good approximation. Every voxel or channel maps onto a real physical location in the brain [4]. That is about as biologically grounded as you can get.

But working with neural data does not automatically give you a brain-level explanation. There is an important distinction between decoding what someone is thinking and explaining how their brain produces that thought. Decoding is a prediction task: given this pattern, output that word. Explaining is a mechanistic question: how do synaptic interactions and circuit dynamics generate the pattern in the first place? A barometer reliably tells you rain is coming without knowing why low-pressure systems cause precipitation. A mind-reading network could do the same, translate neural patterns into words perfectly while having zero insight into the biological machinery behind those patterns.

Can the system still be CRUM even though it runs on biological data? I think so. It uses distributed activation vectors as representations and weight-based transformations as processes. The data comes from a brain, but the explanatory framework is computational through and through. CRUM asks what is represented and how it gets processed. This system answers both without needing to be a biological model [3].

## 3. The Connectionist's Conundrum

The strong claim is that brains are connectionist systems, full stop. Neurons connect to each other, activation flows through those connections, information gets stored in connection strengths. That is what an artificial neural network does. If you take this seriously, connectionism is not an analogy. It is a description.

The weak claim says connectionist models are good tools for relating mental states to neural activity, but the brain does not literally operate like a backpropagation-trained network. The model captures useful regularities without committing to how the brain actually computes.

The strong claim pushes connectionism toward the "brain" school. The weak claim keeps it inside CRUM. So how does the conundrum resolve?

Connectionism fits inside CRUM because it operates at the computational and algorithmic levels [3]. It asks what representations the system uses (distributed activation patterns) and what processes transform them (spreading activation, weight adjustment). It abstracts away biological specifics like ion channels, neurotransmitter types, dendritic structure. A connectionist model takes the architectural metaphor from neuroscience but leaves the biology behind.

The "brain" school challenges CRUM because it insists those biological details *are* the explanation [4]. Understanding cognition means understanding which circuits, with their biochemistry, produce a given behavior. "A network of connected units processes information" is too vague. You need to know which neurons, which connections, which mechanisms.

What it comes down to is a disagreement about adequate explanation and level of analysis. CRUM says: get the representations and computations right, and you have explained cognition regardless of implementation. The brain school says: cognition cannot be separated from its biological implementation. Connectionism sits inside CRUM because its models are abstract computational tools, not biological descriptions. Brains can look connectionist at one level while requiring biological explanation at another. The two schools are not arguing about what brains look like. They are arguing about what it takes to explain the mind.

---

## References

[1] A. G. Huth, W. A. de Heer, T. L. Griffiths, F. E. Theunissen, and J. L. Gallant, "Natural speech reveals the semantic maps that tile human cerebral cortex," *Nature*, vol. 532, no. 7600, pp. 453-458, 2016.

[2] D. E. Rumelhart, J. L. McClelland, and the PDP Research Group, *Parallel Distributed Processing: Explorations in the Microstructure of Cognition*, vol. 1. Cambridge, MA: MIT Press, 1986.

[3] P. Thagard, *Mind: Introduction to Cognitive Science*, 2nd ed. Cambridge, MA: MIT Press, 2005.

[4] P. S. Churchland, *Neurophilosophy: Toward a Unified Science of the Mind-Brain*. Cambridge, MA: MIT Press, 1989.

[5] D. Marr, *Vision: A Computational Investigation into the Human Representation and Processing of Visual Information*. San Francisco, CA: W.H. Freeman, 1982.
