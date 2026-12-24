from typing import Union
from sqlalchemy import event, update
from ..workspace import Workspace
from ..todo import Todo


def _next_index(target: Union[Workspace, Todo]) -> int:
    """
    The index after the last sibling. Indexes can have gaps (e.g. after an item
    was removed), so the number of siblings is not enough.
    """

    indexes = [i.order_index for i in target.siblings if i is not target]
    return max((i for i in indexes if i is not None), default=-1) + 1


def _make_room(connection, target: Union[Workspace, Todo], *same_parent) -> None:
    """
    Move the siblings from the target's index on one place down
    """

    model = target.__class__
    connection.execute(
        update(model)
        .where(model.order_index >= target.order_index, *same_parent)
        .values(order_index=model.order_index + 1)
    )


@event.listens_for(Workspace, "before_insert")
def fix_order_id_workspace(_, connection, target: Workspace):
    if target.is_root:
        return

    if target.order_index is None or target.order_index == -1:
        target.order_index = _next_index(target)
        return

    _make_room(
        connection,
        target,
        Workspace.parent_workspace_id == target.parent_workspace_id,
    )


@event.listens_for(Todo, "before_insert")
def fix_order_id_todo(_, connection, target: Todo):
    if target.order_index is None or target.order_index == -1:
        target.order_index = _next_index(target)
        return

    _make_room(
        connection,
        target,
        Todo.parent_workspace_id == target.parent_workspace_id,
        Todo.parent_todo_id == target.parent_todo_id,
    )
