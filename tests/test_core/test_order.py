from pytest import fixture, mark
from tests.test_core.core_base import *  # noqa


@fixture(params=["todos", "workspaces"])
def items(request, create_workspace):
    """
    A list with the items a, b, c and d, and a function that shows its order
    """

    parent = create_workspace("parent")

    def add(desc):
        kind = request.param[:-1]
        item = getattr(parent, f"add_{kind}")()
        item.description = desc
        item.save()
        return item

    def order():
        return "".join(i.description for i in getattr(parent, request.param))

    return {i: add(i) for i in "abcd"}, add, order


def test_shift_after_removing_an_item(items):
    item, _, order = items
    item["b"].drop()
    assert order() == "acd"

    assert item["c"].shift_up()
    assert order() == "cad"

    assert item["c"].shift_down()
    assert order() == "acd"

    assert item["d"].shift_up()
    assert item["d"].shift_up()
    assert order() == "dac"
    assert not item["d"].shift_up()


def test_shift_with_equal_indexes(items):
    # older versions could give two items the same index
    item, _, order = items
    for i in item.values():
        i.order_index = 1
        i.save()

    before = order()
    assert item[before[2]].shift_up()
    assert order() == before[0] + before[2] + before[1] + before[3]


def test_new_item_is_last_after_removing_an_item(items):
    item, add, order = items
    item["a"].drop()
    add("e")
    assert order() == "bcde"


def test_sibling_comes_after_the_current_item(items):
    item, _, order = items
    item["b"].drop()
    new = item["a"].add_sibling()
    new.description = "x"
    new.save()
    assert order() == "axcd"


@mark.parametrize("kind", ["todo", "workspace"])
def test_adding_an_item_keeps_other_lists(create_workspace, kind):
    first, second = create_workspace("first"), create_workspace("second")
    others = [getattr(second, f"add_{kind}")() for _ in range(3)]

    item = getattr(first, f"add_{kind}")()
    item.add_sibling()
    item.add_sibling()

    assert [i.order_index for i in others] == [0, 1, 2]
