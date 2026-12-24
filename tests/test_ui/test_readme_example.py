from pathlib import Path
from textual.pilot import Pilot
from dooit.ui.tui import Dooit

README = Path(__file__).parents[2] / "README.md"
KEYS = ("a", "A", "c", "d", "enter", "tab")


async def type_keys(pilot: Pilot, text: str):
    names = {" ": "space", "-": "minus", ":": "colon"}
    for key in [text] if text in KEYS else [names.get(i, i) for i in text]:
        await pilot.press(key)
        await pilot.pause()


async def test_example_in_readme():
    example = README.read_text(encoding="utf-8").split("## Example")[1]
    steps = [i.split("|")[1] for i in example.splitlines() if i.startswith("| `")]
    expected = example.split("```\n")[1].splitlines()
    assert len(steps) == 8

    app = Dooit(db_path=":memory:")
    async with app.run_test(size=(90, 16)) as pilot:
        for step in steps:
            for text in step.split("`")[1::2]:
                await type_keys(pilot, text)

        strips = app.screen._compositor.render_strips()
        screen = ["".join(i.text for i in strip) for strip in strips]
        assert screen[: len(expected)] == expected
