from typing import List
from pytest import fixture
from textual.pilot import Pilot
from dooit.api import Todo
from dooit.ui.tui import Dooit
from dooit.ui.widgets.trees.model_tree import ModelTree
from tests.test_ui.ui_base import create_and_move_to_todo, run_pilot


def shown(tree: ModelTree) -> List[str]:
    """
    The items of the list, in order, with everything below them
    """

    def names(items, prefix=""):
        for i in items:
            yield prefix + i.description
            yield from names(i.todos, prefix + i.description + "/")

    return list(names(tree.model.todos))


@fixture
def messages(monkeypatch):
    result = []
    monkeypatch.setattr(
        "dooit.ui.api.DooitAPI.notify",
        lambda self, message, level="info": result.append((level, message)),
    )
    return result


async def fill(pilot: Pilot, tree: ModelTree, names: str):
    for name in names:
        todo = tree.model.add_todo()
        todo.description = name
        todo.save()

    tree.force_refresh()
    await pilot.pause()


async def copy(pilot: Pilot, tree: ModelTree, todo: Todo):
    tree.highlight_id(todo.uuid)
    await pilot.pause()
    tree.copy_model_to_clipboard()
    await pilot.pause()


async def test_paste_next_to_the_first_item():
    async with run_pilot() as pilot:
        tree = await create_and_move_to_todo(pilot)
        await fill(pilot, tree, "abc")
        await copy(pilot, tree, tree.model.todos[2])

        tree.highlighted = 0
        new = tree.paste_model_from_clipboard("below")
        assert shown(tree) == ["a", "c", "b", "c"]
        assert tree.current_model == new

        tree.highlighted = 0
        tree.paste_model_from_clipboard("above")
        assert shown(tree) == ["c", "a", "c", "b", "c"]


async def test_paste_next_to_a_nested_item():
    async with run_pilot() as pilot:
        tree = await create_and_move_to_todo(pilot)
        await fill(pilot, tree, "ab")
        a, b = tree.model.todos
        child = a.add_todo()
        child.description = "child"
        child.save()

        await copy(pilot, tree, b)
        tree.highlighted = 0
        tree.expand_node()
        tree.highlight_id(child.uuid)
        new = tree.paste_model_from_clipboard("below")

        assert shown(tree) == ["a", "a/child", "a/b", "b"]
        assert tree.current_model == new


async def test_paste_an_item_inside_itself():
    async with run_pilot() as pilot:
        tree = await create_and_move_to_todo(pilot)
        await fill(pilot, tree, "a")
        a = tree.model.todos[0]
        child = a.add_todo()
        child.description = "child"
        child.save()

        await copy(pilot, tree, a)
        tree.expand_node()
        tree.highlight_id(child.uuid)
        tree.paste_model_from_clipboard("below")

        assert shown(tree) == ["a", "a/child", "a/a", "a/a/child"]


async def test_paste_in_another_workspace():
    async with run_pilot() as pilot:
        app = pilot.app
        assert isinstance(app, Dooit)

        tree = await create_and_move_to_todo(pilot)
        await fill(pilot, tree, "a")
        await copy(pilot, tree, tree.model.todos[0])

        app.api.switch_focus()
        await pilot.pause()
        other = await create_and_move_to_todo(pilot)
        assert other is not tree
        assert shown(other) == []

        other.paste_model_from_clipboard()
        assert shown(other) == ["a"]
        assert shown(tree) == ["a"]


async def test_nothing_to_paste(messages):
    async with run_pilot() as pilot:
        app = pilot.app
        assert isinstance(app, Dooit)

        tree = await create_and_move_to_todo(pilot)
        await fill(pilot, tree, "ab")

        assert tree.paste_model_from_clipboard() is None
        assert messages.pop() == ("error", "No model in clipboard")

        await copy(pilot, tree, tree.model.todos[0])
        assert app.workspace_tree.paste_model_from_clipboard() is None
        assert messages.pop() == ("error", "A todo can't be pasted here")

        tree.highlighted = 1
        await pilot.pause()
        tree.model.todos[0].drop()
        tree.force_refresh()
        await pilot.pause()
        assert tree.paste_model_from_clipboard() is None
        assert messages.pop() == ("error", "The copied model was removed")
        assert shown(tree) == ["b"]


async def test_paste_a_workspace():
    async with run_pilot() as pilot:
        app = pilot.app
        assert isinstance(app, Dooit)

        tree = await create_and_move_to_todo(pilot)
        await fill(pilot, tree, "ab")

        wtree = app.workspace_tree
        wtree.copy_model_to_clipboard()
        new = wtree.paste_model_from_clipboard("above")
        assert new is not None
        assert [i.uuid for i in wtree.model.workspaces] == [new.uuid, tree.model.uuid]
        assert [i.description for i in new.todos] == ["a", "b"]
