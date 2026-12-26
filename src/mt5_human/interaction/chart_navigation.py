"""Compose ordered visual navigation sequences from explicit pan/zoom intent.

Sole responsibility:
    Translate a high-level navigation intent and validated viewport
    preconditions into an ordered, platform-neutral navigation sequence.

Owns:
    - Navigation-step ordering and correlation to the originating intent.
    - Use of existing canonical pointer/keyboard command values.

Does not own:
    - Compiling semantic pointer or keyboard intents into command Contracts;
      mouse_actions.py and keyboard_actions.py are the sole command builders.
    - Analytical zoom/pan policy, market interpretation or drawing-tool choice.
    - Coordinate-transform mathematics, direct input dispatch or execution.

Boundary:
    Application supplies the intent and authorization. Domain geometry and
    viewport values supply coordinate semantics. This module composes the
    already constructed command values into a navigation sequence;
    visual_controller.py executes it.
"""