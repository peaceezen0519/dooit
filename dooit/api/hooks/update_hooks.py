from datetime import datetime
from typing import Iterator, List
from sqlalchemy import event, update
from ..todo import Todo


def _descendants(todo: Todo) -> Iterator[Todo]:
    for child in todo.todos:
        yield child
        yield from _descendants(child)


def _set_pending(connection, todos: List[Todo], pending: bool) -> None:
    if todos:
        query = update(Todo).where(Todo.id.in_([i.id for i in todos]))
        connection.execute(query.values(pending=pending))


@event.listens_for(Todo, "before_update")
def update_children_to_pending(_, connection, target: Todo):
    if not target.pending:
        return

    children = list(_descendants(target))
    if any(todo.pending for todo in children):
        return

    _set_pending(connection, children, True)


@event.listens_for(Todo, "before_update")
def update_children_to_completed(_, connection, target: Todo):
    if target.pending:
        return

    _set_pending(connection, list(_descendants(target)), False)


@event.listens_for(Todo, "before_insert")
@event.listens_for(Todo, "before_update")
def update_parents_to_pending(mapper, connection, target: Todo):
    # new todos have no value yet, they are pending by default
    if target.is_completed:
        return

    parents = []
    parent = target.parent_todo
    while parent:
        parents.append(parent)
        parent = parent.parent_todo

    _set_pending(connection, parents, True)


@event.listens_for(Todo, "before_update")
def update_parents_to_completed(mapper, connection, target: Todo):
    if target.pending:
        return

    completed = []
    child, parent = target, target.parent_todo
    while parent and not any(i.pending for i in parent.todos if i is not child):
        completed.append(parent)
        child, parent = parent, parent.parent_todo

    _set_pending(connection, completed, False)


@event.listens_for(Todo, "before_update")
def update_due_for_recurrence(mapper, connection, todo: Todo):
    if todo.recurrence is None:
        return

    if todo.due is None:
        todo.due = datetime.now()

    if todo.pending:
        return

    todo.pending = True
    todo.due += todo.recurrence
