from flokspy import CanvasNode, FloksContract, FloksRuntime


def test_flokspy_parity():
    assert FloksContract(id="f1", surface="canvas-ui").is_valid() is True
    assert FloksContract(id="f2", surface="unknown").is_valid() is False

    rt = FloksRuntime()
    rt.ui.mount_panel("nav", "Navigation", {"collapsed": False})
    assert rt.ui.render_summary() == ["nav:Navigation"]

    rt.canvas.add_node(CanvasNode(id="n1", x=10, y=20, width=100, height=50))
    rt.canvas.add_node(CanvasNode(id="n2", x=200, y=20))
    rt.canvas.connect("n1", "n2", "next")
    assert rt.canvas.hit_test(50, 40) == "n1"
    assert rt.canvas.move_node("n1", 300, 300) is True
    assert rt.canvas.hit_test(50, 40) is None
    rt.canvas.viewport.pan(15, -5)
    assert (rt.canvas.viewport.pan_x, rt.canvas.viewport.pan_y) == (15, -5)
