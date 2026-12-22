from algokit_subscriber.types.event_emitter import EventEmitter


def test_emit_with_both_on_and_once_listeners() -> None:
    emitter = EventEmitter()
    calls: list[str] = []

    def persistent(_event: object, _name: str) -> None:
        calls.append("on")

    def one_time_a(_event: object, _name: str) -> None:
        calls.append("once_a")

    def one_time_b(_event: object, _name: str) -> None:
        calls.append("once_b")

    emitter.on("tx", persistent)
    emitter.once("tx", one_time_a)
    emitter.once("tx", one_time_b)

    emitter.emit("tx", {"id": 1})
    assert calls == ["on", "once_a", "once_b"]

    emitter.emit("tx", {"id": 2})
    assert calls == ["on", "once_a", "once_b", "on"]

    emitter.remove_listener("tx", persistent)
    emitter.emit("tx", {"id": 3})
    assert calls == ["on", "once_a", "once_b", "on"]
