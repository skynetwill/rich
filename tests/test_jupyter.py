from rich.console import Console
from rich.jupyter import _render_segments
from rich.segment import Segment
from rich.style import Style


def test_jupyter():
    console = Console(force_jupyter=True)
    assert console.width == 115
    assert console.height == 100
    assert console.color_system == "truecolor"


def test_jupyter_columns_env():
    console = Console(_environ={"JUPYTER_COLUMNS": "314"}, force_jupyter=True)
    assert console.width == 314
    # width take precedence
    console = Console(width=40, _environ={"JUPYTER_COLUMNS": "314"}, force_jupyter=True)
    assert console.width == 40
    # Should not fail
    console = Console(
        width=40, _environ={"JUPYTER_COLUMNS": "broken"}, force_jupyter=True
    )


def test_jupyter_lines_env():
    console = Console(_environ={"JUPYTER_LINES": "220"}, force_jupyter=True)
    assert console.height == 220
    # height take precedence
    console = Console(height=40, _environ={"JUPYTER_LINES": "220"}, force_jupyter=True)
    assert console.height == 40
    # Should not fail
    console = Console(
        width=40, _environ={"JUPYTER_LINES": "broken"}, force_jupyter=True
    )


def test_jupyter_render_segments_escapes_link_url_quotes() -> None:
    """Jupyter HTML rendering must escape quotes in link URLs.

    Regression test for https://github.com/Textualize/rich/issues/4285
    """
    html = _render_segments(
        [
            Segment(
                "Click",
                Style(link='https://example.org/" onmouseover="alert(1)'),
            )
        ]
    )
    assert 'href="https://example.org/&quot; onmouseover=&quot;alert(1)"' in html
    assert 'onmouseover="alert(1)"' not in html
