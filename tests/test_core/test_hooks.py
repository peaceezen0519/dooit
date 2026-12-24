from pytest import fixture
from tests.test_core.core_base import *  # noqa


def test_todo_status_update_children(todo1):
    assert todo1.is_pending

    for child_todo in todo1.todos:
        child_todo.toggle_complete()

    assert not todo1.is_pending


@fixture
def tree(create_todo):
    """
    a
    ├── b
    │   ├── d
    │   └── e
    └── c
    """

    a = create_todo("a")
    b, c = create_todo("b", parent_todo=a), create_todo("c", parent_todo=a)
    d, e = create_todo("d", parent_todo=b), create_todo("e", parent_todo=b)
    todos = dict(zip("abcde", (a, b, c, d, e)))

    def completed():
        return "".join(name for name, t in todos.items() if t.is_completed)

    return todos, completed


def test_completing_a_todo_completes_everything_below(tree):
    todos, completed = tree
    todos["a"].toggle_complete()
    assert completed() == "abcde"

    todos["a"].toggle_complete()
    assert completed() == ""


def test_completing_the_last_todo_completes_everything_above(tree):
    todos, completed = tree
    todos["c"].toggle_complete()
    todos["d"].toggle_complete()
    assert completed() == "cd"

    todos["e"].toggle_complete()
    assert completed() == "abcde"


def test_reopening_a_todo_reopens_everything_above(tree):
    todos, completed = tree
    todos["a"].toggle_complete()
    todos["d"].toggle_complete()
    assert completed() == "ce"


def test_new_todo_reopens_everything_above(tree):
    todos, completed = tree
    todos["a"].toggle_complete()
    todos["b"].add_todo()
    assert completed() == "cde"


def test_other_changes_keep_the_status(tree):
    todos, completed = tree
    todos["d"].toggle_complete()
    todos["a"].description = "new"
    todos["a"].save()
    assert completed() == "d"
