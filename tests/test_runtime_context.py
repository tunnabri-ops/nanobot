from nanobot.runtime_context import (
    RuntimeContextBlock,
    normalize_runtime_context_blocks,
)


def test_normalize_preserves_first_line_indentation() -> None:
    excerpt = (
        "    @property\n"
        "    def line_total(self) -> int:\n"
        "        return self.quantity * self.unit_price\n"
    )

    blocks = normalize_runtime_context_blocks(
        RuntimeContextBlock(source="selected_code", content=excerpt)
    )

    assert blocks[0].content == excerpt.rstrip("\n")


def test_normalize_drops_surrounding_blank_lines_and_empty_blocks() -> None:
    blocks = normalize_runtime_context_blocks(
        [
            RuntimeContextBlock(source="a", content="\n\n  kept  \n\n"),
            RuntimeContextBlock(source="b", content="  \n  "),
        ]
    )

    assert [(block.source, block.content) for block in blocks] == [("a", "  kept  ")]
