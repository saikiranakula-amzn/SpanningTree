# Exercise 5: Brain-Computer Interfaces and the Distribution of Control

## 1. Abstractions of Behavior

When the robot walks, runs, dribbles, or shoots, responsibility for its behavior does not sit neatly with one part of the system. It is distributed, but unevenly.

My intentions are the origin of the behavior. I decide to sprint toward the ball, to fake left, to shoot at the far post. Without those decisions, nothing happens. But my intentions alone do not produce the movement. The BCI translates what I want into signals the robot can act on, and the robot's own motor system figures out how to actually do it — keeping balance on uneven grass, compensating for a gust of wind, coordinating dozens of joints to execute a kick. These are not trivial adjustments. They are real-time problem solving that I never consciously perform.

So causal responsibility is shared. My intentions cause the behavior in the sense that they initiate and direct it. The BCI causes it in the sense that it bridges two very different systems. The robot's control system causes it in the sense that it produces the actual physical movement. But explanatory responsibility — what best explains why the robot did what it did — depends on the level you are asking about. If you ask why the robot shot toward the far post, the best explanation is my intention. If you ask why the robot kept its balance on a wet patch of grass mid-stride, the best explanation is the robot's motor control system. The BCI rarely explains behavior on its own; it is a translator, not a decision-maker.

This mirrors how we think about our own bodies. I decide to kick a ball, but I do not consciously calculate muscle activations. My motor cortex and spinal reflexes handle that. We still say I kicked the ball [1]. The same logic applies here.

## 2. Levels of Indirection

### A. Full-Body Motion Capture

With motion capture, the information transmitted is the position and movement of my entire body over time. The system maps my physical motions onto the robot's body — when I run, the robot runs; when I swing my leg, the robot swings its leg.

The key transformation is spatial mapping: my movements in an open field in China are scaled and translated to the robot's environment in Brazil. The robot's motor system still handles balance and fine adjustments, but it receives much more detailed movement information than in the BCI case. More of the control lives in my body. My muscles, reflexes, and physical coordination now play an active role in shaping the robot's behavior.

This shifts some explanatory responsibility. In the BCI setup, my body was irrelevant — only my thoughts mattered. Here, my physical skill matters. If I am clumsy, the robot is clumsy. If I have good footwork, the robot benefits. So my body becomes part of what explains the robot's behavior, not just my intentions. The motion-capture interface itself is still a translator, like the BCI, and does not hold much explanatory responsibility on its own [2].

### B. Game Controller

With a game controller, the information transmitted is a set of discrete button presses and joystick positions. These are abstract commands — "move forward," "turn left," "shoot" — not detailed movement data.

The transformation here is significant. The robot's control system must interpret these sparse inputs and generate all of the actual movement. The controller gives direction and timing, but almost none of the physical execution. This is similar to the BCI case, except that my body is now involved in a different way — my thumbs and fingers operate the controller, but that physical skill (thumb dexterity) has little to do with football skill.

The controller itself is not responsible for the behavior. It is an intermediary, a relay point. It does not decide anything or solve any problems. Explanatory responsibility shifts further toward the robot's motor system compared to the motion-capture case, because the robot is doing more of the work of turning sparse commands into complex movement [3]. My role is more like a strategist giving orders than a player executing moves.

## 3. Boundaries of Intelligence

### A. Defining Intelligence

I will use a functional definition: intelligence is the ability to adapt behavior to achieve goals in varying and unpredictable circumstances [4]. This fits the BCI scenario because playing football is full of novel situations — no two moments on the pitch are identical. One limitation is that this definition says nothing about awareness or understanding. A thermostat adapts to temperature changes to maintain a goal, but most people would not call it intelligent.

### B. Locating Intelligence

Under this definition, both I and the robot's control system show intelligence. I adapt my strategy based on what opponents do, recognize patterns, and form new plans. The robot's motor system adapts its physical execution to unpredictable terrain, wind, and collisions. The BCI and controller interfaces do not adapt in this goal-directed way — they translate, but they do not adjust their behavior to pursue goals.

### C. Intelligent Behavior

Most of the intelligent behavior in playing the game comes from the combined system, but the human contributes the larger share. Football is primarily a game of perception, decision-making, and strategy — reading the game, anticipating opponents, choosing when and where to act. These are mine. The robot contributes intelligent motor adaptation, which is genuinely complex, but it operates within the goals I set. It is like asking whether a skilled driver or the car's traction control system is more responsible for winning a race. Both contribute, but the driver's intelligence is what wins or loses [5].

## References

[1] M. A. Goodale and A. D. Milner, "Separate visual pathways for perception and action," *Trends in Neurosciences*, vol. 15, no. 1, pp. 20–25, 1992.

[2] D. C. Dennett, "The intentional stance," in *The Intentional Stance*. Cambridge, MA: MIT Press, 1987, pp. 13–35.

[3] R. A. Brooks, "Intelligence without representation," *Artificial Intelligence*, vol. 47, no. 1–3, pp. 139–159, 1991.

[4] R. J. Sternberg, "A broad view of intelligence: The theory of successful intelligence," *Consulting Psychology Journal: Practice and Research*, vol. 55, no. 3, pp. 139–154, 2003.

[5] A. Clark, *Supersizing the Mind: Embodiment, Action, and Cognitive Extension*. New York, NY: Oxford University Press, 2008.
