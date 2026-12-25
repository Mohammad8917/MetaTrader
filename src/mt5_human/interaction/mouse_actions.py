"""Translates approved mouse intents into typed input commands.

Sole responsibility:
    Map semantic pointer actions such as move, click, press, drag and release
    into platform-neutral mouse command values with bounded parameters.

Does not own:
    Pixel/price/time conversion, coordinate freshness validation, drawing
    tool choice, gesture sequence orchestration, OS mouse APIs, or dispatch.

Boundary:
    coordinate_clicks validates screen-coordinate provenance.
    drawing_interactor/chart_navigation construct sequences.
    visual_controller alone dispatches commands through the input port.
"""